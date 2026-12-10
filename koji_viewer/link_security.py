"""Pure local-path policy: no stat/exists calls before user consent."""
import ntpath

DOCUMENT_SUFFIXES = frozenset({
    ".pdf", ".txt", ".csv", ".log", ".rtf", ".doc", ".docx", ".xls", ".xlsx",
    ".ppt", ".pptx", ".odt", ".ods", ".odp", ".jpg", ".jpeg", ".png", ".bmp",
    ".tif", ".tiff", ".msg", ".eml",
})


def permitted_document_path(path):
    value = path.replace("/", "\\")
    if value.startswith(("\\\\?\\", "\\\\.\\")) or any(ord(c) < 32 for c in value):
        return False
    drive, tail = ntpath.splitdrive(value)
    if ":" in tail:
        return False
    parts = [part for part in tail.split("\\") if part]
    if any(part.endswith((".", " ")) or part in (".", "..") for part in parts):
        return False
    for part in parts:
        if part.split(".", 1)[0].upper() in {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}:
            return False
    suffix = ntpath.splitext(value.rstrip("\\"))[1].lower()
    return not suffix or suffix in DOCUMENT_SUFFIXES
