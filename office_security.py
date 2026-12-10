"""Fail-closed settings for isolated Office conversion instances."""
from pathlib import Path
import struct
import zipfile
import xml.etree.ElementTree as ET


def configure_office_security(application, kind):
    # DisplayAlerts is not macro protection. Verify required settings before Open.
    application.AutomationSecurity = 3  # msoAutomationSecurityForceDisable
    if application.AutomationSecurity != 3:
        raise ValueError("Office macro protection could not be enabled.")
    if kind == "excel":
        application.EnableEvents = False
        application.AskToUpdateLinks = False
        if application.EnableEvents or application.AskToUpdateLinks:
            raise ValueError("Excel events/external-link protection could not be enabled.")
    elif kind == "word":
        application.Options.UpdateLinksAtOpen = False
        if application.Options.UpdateLinksAtOpen:
            raise ValueError("Word external-link protection could not be enabled.")


def check_biff_macro_sheets(stream):
    """Scan BIFF headers without evaluating workbook code or formulas."""
    consumed = 0
    seen_bof = False
    while True:
        header = stream.read(4)
        if not header:
            break
        if len(header) != 4:
            raise ValueError("Cannot safely inspect truncated Excel workbook.")
        kind, size = struct.unpack("<HH", header)
        consumed += size + 4
        if consumed > 64 * 1024 * 1024 or size > 8224:
            raise ValueError("Excel workbook inspection limit exceeded.")
        data = stream.read(size)
        if len(data) != size:
            raise ValueError("Cannot safely inspect truncated Excel record.")
        if kind in (0x0009, 0x0209, 0x0409, 0x0809):
            if size < 4:
                raise ValueError("Invalid Excel workbook header.")
            seen_bof = True
            if struct.unpack_from("<H", data, 2)[0] == 0x0040:
                raise ValueError("Excel 4.0 macro sheets are not supported for conversion.")
        if kind == 0x0085 and size >= 6 and data[5] == 1:
            raise ValueError("Excel 4.0 macro sheets are not supported for conversion.")
        if kind == 0x002F:
            raise ValueError("Cannot safely inspect an encrypted Excel workbook.")
    if not seen_bof:
        raise ValueError("Cannot safely inspect Excel workbook format.")


def preflight_excel(path):
    """Reject XLM before Excel opens: AutomationSecurity does not disable XLM."""
    path = Path(path)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            if len(infos) > 10_000:
                raise ValueError("Excel workbook inspection limit exceeded.")
            names = [info.filename.replace("\\", "/").lower() for info in infos]
            if any("macrosheet" in name or "intlmacrosheet" in name for name in names):
                raise ValueError("Excel 4.0 macro sheets are not supported for conversion.")
            if "xl/workbook.xml" not in names or "[content_types].xml" not in names:
                raise ValueError("Cannot safely inspect Excel workbook format.")
            xml_bytes = 0
            for info in infos:
                if info.filename.lower() == "[content_types].xml" or info.filename.lower().endswith(".rels"):
                    with archive.open(info) as source:
                        types = source.read(1024 * 1024 + 1)
                    if len(types) > 1024 * 1024:
                        raise ValueError("Excel content types exceed the inspection limit.")
                    xml_bytes += len(types)
                    if xml_bytes > 16 * 1024 * 1024:
                        raise ValueError("Excel relationship inspection limit exceeded.")
                    try:
                        metadata = ET.fromstring(types)
                    except ET.ParseError as exc:
                        raise ValueError("Cannot safely inspect Excel package metadata.") from exc
                    if any("macrosheet" in value.lower() for node in metadata.iter() for value in node.attrib.values()):
                        raise ValueError("Excel 4.0 macro sheets are not supported for conversion.")
        return
    try:
        import olefile
        with olefile.OleFileIO(str(path)) as ole:
            name = next((name for name in ("Workbook", "Book") if ole.exists(name)), None)
            if name is None:
                raise ValueError("Cannot safely inspect Excel workbook format.")
            with ole.openstream(name) as stream:
                check_biff_macro_sheets(stream)
    except (OSError, IOError) as exc:
        raise ValueError("Cannot safely inspect Excel workbook format.") from exc


def reject_open_macro_sheets(workbook):
    for sheet in workbook.Sheets:
        if sheet.Type in (3, 4):  # xlExcel4MacroSheet, xlExcel4IntlMacroSheet
            raise ValueError("Excel 4.0 macro sheets are not supported for conversion.")
