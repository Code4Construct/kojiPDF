# Changelog

This repository now consolidates the separate kojiPDF version repositories into the main `Code4Construct/kojiPDF` repository.

## v2.6.5

- Apply mail HTML Word macro and external-link security settings before opening the document; abort conversion if required settings fail.
- Add regression tests for pre-open protection, refused security settings and Word cleanup.
- Update application displays, executable metadata and installer version definitions to v2.6.5.
- Release build and final packaged validation remain pending; earlier VirusTotal results apply to v2.6.4 artifacts only.

## v2.6.4

- Update application displays, executable metadata and installer version definitions to v2.6.4 (security update candidate; Actions build and packaged validation remain pending).
- Validate Python 3.12.16 and pin updated runtime/build dependencies with a Windows dependency lock (SDD feature 024).
- Disable Office macros before conversion, reject Excel 4.0 macro sheets, suppress supported link/event updates and isolate Excel sheet exports.
- Confirm document/folder links before filesystem access; refuse executable, script, shortcut and unsupported file targets.
- Bound ZIP and EMZ expansion and image-to-PDF formats, input size, frame count and pixels; retain source files on refusal.
- Verify 199 automated tests on the patched runtime before the version-only update; record dependency lookup results separately from unperformed live Office/network/malware checks.

## v2.6.3

- Make Viewer external storage optional and off by default; keep browsing and search available using temporary indexes.
- Disable mail read tracking and document review when external storage is off, and show the current storage state.
- Replace the icon-only file control with a labeled File menu and add a separate Settings control.
- Read review drafts and persistent indexes only from the dedicated `_review` folder; stop looking up or migrating legacy adjacent files, leaving those files unchanged.
- Enable keeping `.pdf` in bookmark names when applying the construction inspection preset.
- Update application displays, executable metadata and installer version definitions to v2.6.3. Rebuilt binaries and installed-app verification remain pending.

## v2.6.2

- Sort ordinary folders and files together by their original names while keeping expanded mail after ordinary items.
- Show recent and favorite PDFs as filename lists without opening PDFs to generate startup thumbnails.
- Clarify and group review actions; add review restart with optional PDF-comment deletion and a pre-reset backup.
- Store newly created review JSON, SQLite indexes and lock files in a per-PDF `_review` folder; retain existing adjacent files in place.
- Open PDF arguments directly in the Viewer and register kojiPDFviewer as an optional PDF application in the MSI.
- Update GUI, executable and installer version metadata to v2.6.2. Compiled MSI and installed-app acceptance are pending.

## v2.6.1

- Improved display scaling and responsive settings layout for laptop screens.
- Improved Viewer bookmark and mail sidebar sizing and clipping, and consolidated file actions.
- Updated application UI and build/installer version labels to v2.6.1.

## Unreleased

- Added a Viewer toolbar button to launch kojiPDF and close the Viewer after successful launch.
- Shortened the Japanese Viewer launch button label to kojiPDFviewer起動.
- Increased PDF mouse-wheel scrolling to 12 times the previous amount and added Ctrl+wheel zoom.
- Added Space+left-drag panning and a hand-icon toolbar toggle while preserving text selection.
- Included PDF rendering, sticky-note, and review modules in the publish source tree.
- Improved large PDF loading in the Viewer: display pages before indexing, avoid full-page text extraction above 2,000 pages, and speed up bookmark range calculation.
- Use on-demand PyMuPDF page rendering for PDFs over 2,000 pages when Qt PDF cannot load the full document.
- Keep PDF pages and built-in bookmarks visible when a sidecar index cannot be written, with a status message explaining the indexing failure.
- Restore external links and add responsive PDF body search in the large-document renderer.

## v2.6.0

- Integrated kojiPDFViewer as a separate Python package in the kojiPDF source application.
- Added a bilingual Viewer launch button and optional existing-PDF handoff.
- Pinned the shared PyMuPDF runtime to 1.28.2.
- Verified the Python source workflow with 73 tests and an end-to-end PDF-to-Viewer smoke check; Nuitka/MSI packaging remains deferred.

## v2.5.0

- Migrated the standalone kojiPDF interface from Tkinter/ttkbootstrap to PySide6.
- Preserved the PDF engine, JSON launch configuration, saved presets, and worker progress/confirmation flows.
- Updated the Nuitka build configuration for PySide6; the current source revision has not yet been packaged or installer-tested.
- Recreated the bilingual compact layout and kept the existing PDF generation and bookmark destinations.

## v2.4.5

- Fixed collisions between shortened nested Office attachment paths so each source produces a distinct PDF.
- Added rendering support for CID-linked EMZ images, VML fallbacks, and positioned image overlays in mail bodies.
- Added bounded retries and clearer diagnostics for transient Word, Excel, and PowerPoint automation failures.
- Updated build, installer, GUI, and documentation version labels to v2.4.5.
- Clarified third-party dependency license notices, including extract-msg GPL usage.
- Stabilized signed/protected `.msg` mail conversion by extracting normal body and attachments while ignoring signature payloads.
- Improved Word mail-body conversion cleanup to avoid save prompts and residual converted-body false positives.
- Preserved final PDF candidate files when output replacement fails because the destination PDF is locked.

## v2.4.3

- Updated build, installer, GUI, and documentation version labels to v2.4.3.
- Removed the final bookmark-tree rebuild used only for `.pdf` suffix cleanup, avoiding MuPDF save warnings from stale outline xrefs.
- Kept `.pdf` suffix cleanup behavior by applying it before bookmark creation.

## v2.4.0

- Added JSON launch configuration support with `kojiPDFv2.py config.json` and `kojiPDFv2.exe config.json`.
- Added support for launching kojiPDF from external scripts such as PowerShell by generating and passing a JSON config.
- Updated build, installer, GUI, and documentation version labels to v2.4.0.

## v2.3.1 integrated release

- Integrated the v1.5.0 changes from `Code4Construct/kojiPDFv150`.
- Integrated the v2.0.0 changes from `Code4Construct/kojiPDFv200`.
- Integrated the v2.3.1 changes from `Code4Construct/kojiPDFv210`.
- Updated project links so the integrated project points back to `Code4Construct/kojiPDF`.
- Updated the usage command to run `kojiPDFv2.py`, matching the v2.3.1 application entry point.

## v2.3.1

- Added the v2 application entry point as `kojiPDFv2.py`.
- Expanded the Windows build workflow and installer configuration.
- Added WiX installer files and release license text.
- Moved application icons under `assets/icons/`.
- Improved PDF preflight, invalid PDF handling, resizing, page numbering, bookmarks, and save warning behavior.
- Updated UI and README messaging for paperless meeting materials, email data cleanup, and construction document inspections with ASP support.
- Clarified support for organizing folder hierarchy, email attachments, and ZIP contents as multi-level bookmarks.
- Updated dependency documentation for Office, Outlook, Edge/Chrome, PyMuPDF, Pillow, pywin32, ttkbootstrap, and Nuitka.

## v2.0.0

- Added bilingual GUI resources and updated the main GUI flow.
- Added Windows build and installer support.
- Added code-signing policy documentation.
- Added PDF resize and page-numbering modules.
- Added bookmark cleanup and ASP-oriented bookmark formatting.
- Updated dependencies and project documentation.

## v1.5.0

- Updated README content.
- Added image listing helper script.
- Improved folder selection behavior.
- Updated bookmark handling and the main application script.
- Removed the old PyInstaller spec file.

## v1.4.2 and earlier

- Original main repository history before the split version repositories were integrated.
