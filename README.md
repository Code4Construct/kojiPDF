# kojiPDF v2.6.4

kojiPDF is a Windows PDF utility for creating structured merged PDFs from folders that contain PDFs, Microsoft Office files, emails, images, text files, and ZIP archives.

It is designed for paperless meeting materials, email-data organization, and construction document inspection workflows. It can create multi-level bookmarks from folder hierarchy, email attachments, and ZIP contents, and it supports page numbers, page resizing, PDF repair, and compression-oriented output.

## Key Features

- Merge PDFs and converted files into one structured PDF.
- Preserve folder hierarchy as multi-level bookmarks.
- Include email bodies and attachments in the output structure.
- Expand ZIP files safely and include their contents.
- Convert Office files, images, text files, `.msg`, and `.eml` files when conversion is enabled.
- Add page numbers to merged PDF pages.
- Resize PDF pages to standard sizes such as A3, A4, A5, B4, and B5.
- Check, repair, and save PDFs with compression-oriented options.
- Switch the PySide6 GUI between Japanese and English.
- Launch from JSON configuration files such as `kojiPDFv2.py config.json` or `kojiPDFv2.exe config.json`.

## Main Changes in v2.6.0

- Added the integrated Viewer as a separate Python package within the same application.
- Added an Open Viewer button to the PDF creator; an existing selected output PDF opens directly in the Viewer.
- Standardized creator and Viewer on PyMuPDF 1.28.2 while preserving their separate tests.

The Viewer button is in the creator header. It opens the selected output PDF when that file already exists; otherwise it opens the Viewer for choosing a PDF. After successfully launching from the selection screen, the creator screen closes automatically and the Viewer becomes operable. Both use the same GUI process, which remains alive until the Viewer closes. Launching during PDF creation leaves the progress screen running. The Viewer isolates PDF rendering, searching, and body indexing in spawned worker processes. The Viewer modules live in `koji_viewer/` and can still be started separately with `python -m koji_viewer.main` during development.

All PDF sizes use the same PyMuPDF viewer, including continuous scrolling, searchable-text selection/copying, and internal/external links. Visible page regions are rendered on demand with a 64 MiB image cache. Enter moves to the next highlighted search segment; Shift+Enter moves back. Mail/document metadata appears first and body indexes complete in the background with visible progress, preserving read state. Until indexing finishes, body-based list filtering is incomplete. Image-only pages require OCR to provide searchable/selectable text; OCR is outside this Viewer change. Range windows and printing also use PyMuPDF. The start screen lists recent and favorite PDFs by filename without opening them to generate thumbnails; full paths appear in tooltips.

### Viewer document review

The toolbar's **書類レビュー** button opens a resizable right panel in bookmark and mail modes. Enter **記入者**, select **＋ コメント**, click a PDF location, enter text and choose a color. Esc cancels placement. Click an icon to edit your comment; overlapping icons show a count and let you choose the comment. Double-clicking the list opens its editor. Existing PDF Text annotations remain visible and are kept unchanged until explicitly edited. Comments are excluded from body search.

New review files for `資料.pdf` are grouped in the sibling `資料_review` folder: draft JSON (`資料_review_draft.json`), SQLite indexes, lock files, and default submission/merged/reset-backup JSON exports. JSON import/restore dialogs also start there. PDF outputs remain beside the PDF; you can choose other export destinations. Only the dedicated review folder is read automatically. Existing adjacent JSON/SQLite files are ignored and left unchanged; there is no automatic migration or cleanup. Named reviews retain author IDs, comment IDs, explicit deletions, submission revisions, judgments and history after PDF saving. The PDF stays unchanged until **コメント付きPDFに保存**, which defaults to a separate output. A tab's **＊** means comments are not yet reflected in the PDF. Failed JSON writes preserve the durable file and offer retry; closing offers retry, discard only unsaved changes, or cancel.

The review panel groups controls under **コメント**, **ファイルの受け渡し**, **絞り込み**, **検索**, and **保存・復元**. Use **コメント記入** and choose a position on the PDF to add a comment.

In the **保存・復元** menu, **レビューを最初からやり直す…** clears the working review, judgments, memos and history while retaining the author name. Its confirmation offers a full-state JSON backup (enabled by default) and asks whether to delete PDF-saved sticky comments (disabled by default). Keeping PDF comments restores them unchanged from the PDF. Deleting schedules all Text sticky comments, including those created in other software, for removal on the next explicit PDF save; highlights and other annotation types remain. Reset itself never writes the PDF or changes earlier exported files. Canceling the backup destination or a write failure aborts reset.

Use **現在の記入者のコメントを書き出す** to submit only the current author's comments, including updates/deletions regardless of display filters, as `資料_review_山田_v001.json`; subsequent exports increment the revision. **他の記入者のコメントを取り込む** previews multiple submissions, checks the original PDF's content identity, prevents duplicate/old imports and compares conflicting updates. Other authors' original text is read-only; you can set **未確認 / 確認済み / 対応不要**, add a **取りまとめメモ**, or exclude and restore a comment. Updated original text returns to 未確認 while keeping your memo. Filter by author, state, exclusion and text. The adjacent menu includes **レビュー全体を保存 / レビュー全体を復元** (`資料_review_merged.json`) and **レビュー履歴**. Full restore replaces the current work with the saved state, including all authors' comments, judgments, memos, exclusions, author identity and history; it does not merge with current work.

PDF outputs use `資料_review_山田_v001.pdf` or `資料_review_merged.pdf`; author, original text, status and coordinator memo are included in standard PDF notes. Continue editing the output PDF together with its retained draft JSON, or open a matching exported merged JSON. Keep JSON records for further imports: PDF alone does not retain submission/deletion history. The worker process verifies a staging PDF before atomic replacement, preserving pages, bookmarks, links and unrelated annotations. A source draft is removed only after the output draft is durable; interrupted saves recover through the recorded output hash. OS locks and file tokens prevent concurrent overwrites. `.json.lock` file presence alone does not mean a lock is active. Extracted page-range windows do not edit comments.

See [the review specification](specs/012-document-review/spec.md) and [validation guide](specs/012-document-review/quickstart.md). Source tests cover review and legacy sticky-note behavior; no compiled release is produced by this change.

## Main Changes in v2.5.0

- Replaced the standalone Tkinter/ttkbootstrap interface with PySide6 while preserving PDF creation settings, presets, and JSON launch configuration.
- Moved progress and confirmation dialogs into the Qt UI so worker requests remain responsive.
- Recreated the Japanese and English layouts, including the compact settings panels and scrollable display on smaller screens.

## Changes in v2.4.5

- Stabilized signed/protected `.msg` mail conversion.
- Added direct signed `.msg` parsing with `extract-msg` for cases where Outlook keeps signed mail files locked.
- Signature-only payloads are ignored while normal mail body and regular attachments are extracted.
- Improved Word mail-body conversion cleanup to avoid save prompts.
- Avoided false `Unconverted file list` entries for converted mail body HTML files.
- Preserved the final PDF candidate when replacing the output PDF fails because the destination PDF is locked.
- Fixed collisions between shortened nested Office attachment paths so each source produces a distinct PDF.
- Added rendering support for CID-linked EMZ images, VML fallbacks, and positioned image overlays in mail bodies.
- Added bounded retries and clearer diagnostics for transient Word, Excel, and PowerPoint automation failures.
- Updated build, installer, GUI, and documentation version labels to v2.4.5.

## Requirements

- Windows
- Python 3.12.16 or a newer Python 3.12 patch release for builds (not required to run the installed app)
- Microsoft Office
  - Required for Word / Excel / PowerPoint to PDF conversion.
- Microsoft Outlook
  - Used for ordinary `.msg` fallback conversion.
- Microsoft Word
  - Required for email HTML-body to PDF conversion.

## Dependencies

See `requirements.txt` for exact versions.

The security update candidate pins PyMuPDF 2.2, Pillow 13.0.0, PySide6 6.12.1,
pywin32 312, extract-msg 0.58.3, olefile 0.47 and Nuitka 4.4.2.
`requirements-lock.txt` records the Windows/Python 3.12 dependency resolution.
Install with `python -m pip install -r requirements.txt -c requirements-lock.txt`.
This is a version lock, not a package hash verification file.

### Security behavior of the update candidate

Office conversion disables macros before opening documents, suppresses Word
link updates and Excel events/link updates, and refuses Excel 4.0 macro sheets
or workbooks that cannot be inspected safely. This does not guarantee that
Office cannot fetch any external content. Excel sheet exports use separate
temporary directories for each conversion.

PDF file links are restricted to supported document types and folders. A
confirmation with the target path is shown before checking or opening a local
or shared path. Executables, scripts, shortcuts and unknown file types are
refused. HTTP/HTTPS/mailto links retain their existing behavior.

ZIP processing has a conversion-wide budget of 10,000 entries and 2 GiB of
expanded data, a 512 MiB member limit, a 1000:1 ratio limit and a 120-second
per-archive deadline checked between processing steps. These checks are not
an OS-enforced CPU or memory sandbox. EMZ processing allows up to 64 MiB input
and 128 MiB expanded data. Image-to-PDF conversion accepts JPEG/PNG/TIFF/BMP
decoders only, up to 256 MiB input, 100 frames, 100 million pixels per frame
and 200 million pixels total. Rejected inputs are kept; normal output names
and PDF ordering remain unchanged.

The candidate requires regression and release validation; a clean dependency
lookup or a VirusTotal result alone is not proof of absence of vulnerabilities.

- PyMuPDF
- Pillow
- pywin32
- PySide6
- extract-msg
- Nuitka

### Development setup

Use Python 3.12 for source runs, tests, and Nuitka builds:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -c requirements-lock.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe kojiPDFv2.py
```

Build with the Python 3.12 virtual environment:

```powershell
$env:PATH = "$PWD\.venv\Scripts;$env:PATH"
.\build_nuitka.bat
```

The build script checks that `python` resolves to Python 3.12.16 or a newer
Python 3.12 patch release. CI pins Python 3.12.16 for this candidate.

### Opening PDFs after MSI installation

The updated MSI registers **kojiPDFviewer** as an optional PDF application without
changing your current default. To open PDFs by double-click, right-click a PDF,
open **Properties**, choose **Change** for the opening application, and select
**kojiPDFviewer**. You can also choose it from **Open with** or Windows Default
Apps. If browsing for an executable, select the installed `kojiPDFv2.exe`.
Both executable and MSI must be rebuilt to deploy this change.

Launching `kojiPDFv2.exe "C:\Documents\sample.pdf"` opens the Viewer directly.
Launching the application without arguments still opens the creator; existing
JSON connector launch arguments retain their behavior.

In VS Code, choose `.venv\Scripts\python.exe` with **Python: Select Interpreter**. The system Python 3.12 installation does not automatically contain this project's packages.

## License Notice

kojiPDF itself is provided under AGPL-3.0. The application also uses third-party dependencies, and each dependency has its own license terms.

Commercial use is allowed. However, if the application is modified, redistributed, packaged for distribution, or provided over a network, you must comply with AGPL-3.0 and the license terms of the included dependencies.

PyMuPDF / MuPDF is available under GNU AGPL v3.0 or an Artifex commercial license. If your use or distribution model cannot comply with AGPL-3.0 for PyMuPDF / MuPDF, consider an Artifex commercial license.

extract-msg is published under GPL according to its package metadata. It is used by kojiPDF to directly parse signed/protected `.msg` files when Outlook-based conversion is not appropriate. If you distribute a build that includes or depends on extract-msg, review the GPL requirements for that distribution model.

This notice is a project documentation summary, not legal advice. For exact obligations, refer to each project's official license text and consult an appropriate professional when necessary.

## Copyright & Reference Links

### kojiPDF

- License: GNU AGPL v3.0
- Repository: https://github.com/Code4Construct/kojiPDF

### PyMuPDF / MuPDF

- License: GNU AGPL v3.0 or Artifex Commercial License
- https://pymupdf.readthedocs.io/
- https://pymupdf.io/

### Pillow

- License in the selected 13.0.0 package: MIT-CMU
- https://python-pillow.org/

### pywin32

- License: Python Software Foundation License
- https://github.com/mhammond/pywin32

### PySide6 / Qt for Python

- License: LGPLv3/GPLv3 (Community Edition) or Qt commercial license
- https://doc.qt.io/qtforpython-6/

### extract-msg

- License: GPL
- Package import name: `extract_msg`
- Used for direct parsing of signed/protected `.msg` files.
- https://github.com/TeamMsgExtractor/msg-extractor

### Nuitka

- License in the selected 4.4.2 package: AGPL-3.0, with a Runtime Library Exception for covered runtime files
- https://nuitka.net/

## Notes

- Office file conversion requires Microsoft Office.
- Ordinary `.msg` fallback conversion uses Microsoft Outlook.
- Signed/protected `.msg` files may be parsed directly with extract-msg so signature payloads can be ignored without changing the original mail.
- Email HTML-body conversion requires Microsoft Word.
- PDF page resizing and rotation results may depend on the source PDF structure.
- Always check the official license documentation for each dependency before redistribution.
