@echo off
setlocal

pushd "%~dp0" || exit /b 1

if not defined KOJIPDF_BUILD_OUTPUT set "KOJIPDF_BUILD_OUTPUT=."
if not defined NUITKA_CACHE_DIR set "NUITKA_CACHE_DIR=%CD%\build\nuitka-cache"
set "KOJIPDF_COMPILER_OPTION="
if "%KOJIPDF_MINGW64%"=="1" set "KOJIPDF_COMPILER_OPTION=--mingw64"

python -c "import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) and sys.version_info[:3] >= (3, 12, 16) else 1)"
if errorlevel 1 (
  echo Python 3.12.16 or a newer Python 3.12 patch release is required to build kojiPDF.
  popd
  exit /b 1
)

python -m nuitka %KOJIPDF_COMPILER_OPTION% ^
  --update-check=never ^
  --standalone ^
  --remove-output ^
  --assume-yes-for-downloads ^
  --jobs=1 ^
  --low-memory ^
  --enable-plugin=pyside6 ^
  --include-module=win32timezone ^
  --nofollow-import-to=matplotlib,scipy,html5lib,lxml,pandas ^
  --noinclude-custom-mode=pymupdf.mupdf:bytecode ^
  --noinclude-numba-mode=nofollow ^
  --noinclude-IPython-mode=nofollow ^
  --noinclude-pytest-mode=nofollow ^
  --report="%KOJIPDF_BUILD_OUTPUT%\build-report.xml" ^
  --output-dir="%KOJIPDF_BUILD_OUTPUT%" ^
  --windows-console-mode=disable ^
  --windows-icon-from-ico=assets\icons\smallicon_v2.ico ^
  --windows-company-name="Code4Construct" ^
  --windows-product-name="kojiPDF" ^
  --windows-file-version=2.6.4.0 ^
  --windows-product-version=2.6.4.0 ^
  --windows-file-description=kojiPDF_PDF_tool ^
  --include-data-files=assets\icons\smallicon_v2.ico=assets\icons\smallicon_v2.ico ^
  --include-data-files=assets\icons\smallicon_v2.png=assets\icons\smallicon_v2.png ^
  --include-data-files=koji_viewer\assets\icons\kojiPDFviewer.ico=koji_viewer\assets\icons\kojiPDFviewer.ico ^
  --output-filename=kojiPDFv2.exe ^
  kojiPDFv2.py

if errorlevel 1 (
  echo.
  echo Nuitka build failed. Exit code: %errorlevel%
  popd
  exit /b %errorlevel%
)

echo.
echo Nuitka build completed successfully.

popd
endlocal
