from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import os
import tempfile

from PIL import Image, ImageOps, ImageSequence
import m53path_display_map as display_names
from security_limits import DEFAULT_LIMITS, IMAGE_FORMATS, SecurityLimitError, check_image_dimensions


SUPPORTED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp"}


@dataclass
class ImageConversionResult:
    success: bool
    source: Path
    output: Path | None = None
    error: str | None = None


def unique_pdf_path(image_path: Path) -> Path:
    candidate = image_path.with_suffix(".pdf")
    if not candidate.exists():
        return candidate

    index = 1
    while True:
        candidate = image_path.with_name(f"{image_path.stem}_{index}.pdf")
        if not candidate.exists():
            return candidate
        index += 1


def image_frame_to_rgb(frame: Image.Image) -> Image.Image:
    image = ImageOps.exif_transpose(frame)
    if image.mode in ("RGB", "L"):
        return image.convert("RGB")

    if image.mode in ("RGBA", "LA") or "transparency" in image.info:
        rgba = image.convert("RGBA")
        background = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        background.alpha_composite(rgba)
        return background.convert("RGB")

    return image.convert("RGB")


def convert_image_to_pdf(image_path: str | Path, delete_source: bool = True, *, limits=DEFAULT_LIMITS) -> ImageConversionResult:
    image_path = Path(image_path)
    output_path = unique_pdf_path(image_path)
    frames = []
    staging = None

    try:
        if image_path.stat().st_size > limits.image_input_bytes:
            raise SecurityLimitError("Image input exceeds the size limit.")
        with Image.open(image_path, formats=IMAGE_FORMATS) as image:
            total_pixels = 0
            for index, frame in enumerate(ImageSequence.Iterator(image)):
                if index >= limits.image_frames:
                    raise SecurityLimitError("Image frame count exceeds the conversion limit.")
                total_pixels = check_image_dimensions(frame, limits, total_pixels)
                with frame.copy() as copied:
                    frames.append(image_frame_to_rgb(copied))

        if not frames:
            raise RuntimeError("画像ファイルにPDF化できるページがありません。")

        first_frame, extra_frames = frames[0], frames[1:]
        with tempfile.NamedTemporaryFile(prefix=".kojiPDF-image-", suffix=".tmp", dir=output_path.parent, delete=False) as temporary:
            staging = Path(temporary.name)
        first_frame.save(staging, "PDF", title=output_path.stem,
                         save_all=bool(extra_frames), append_images=extra_frames)
        os.replace(staging, output_path)

        if delete_source:
            image_path.unlink(missing_ok=True)

        return ImageConversionResult(success=True, source=image_path, output=output_path)
    except Exception as exc:
        return ImageConversionResult(success=False, source=image_path, output=output_path, error=str(exc))
    finally:
        for frame in frames:
            frame.close()
        if staging is not None:
            staging.unlink(missing_ok=True)


def convert_all_images_to_pdf(folder_path: str | Path, issue_report=None) -> list[ImageConversionResult]:
    folder_path = Path(folder_path)
    display_map = display_names.load_display_map(folder_path)
    image_files = sorted(
        path
        for path in folder_path.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_IMAGE_EXTENSIONS
    )

    results = []
    for image_file in image_files:
        print(f"Converting image file: {image_file}")
        result = convert_image_to_pdf(image_file)
        results.append(result)
        if result.success:
            try:
                source_relative = result.source.relative_to(folder_path)
                output_relative = result.output.relative_to(folder_path)
                display_names.map_pdf_sidecar_name(output_relative, source_relative, display_map)
                display_names.save_display_map(folder_path, display_map)
            except ValueError:
                pass
            print(f"Image conversion complete: {result.output}")
            continue

        message = f"画像ファイルのPDF変換に失敗しました: {result.source} -> {result.error}"
        print(message)
        if issue_report is not None:
            issue_report.append(
                {
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "category": "Image conversion error",
                    "message": message,
                }
            )

    return results
