"""Shared, injectable resource ceilings for untrusted conversion inputs."""
from dataclasses import dataclass
import gzip
import io


class SecurityLimitError(ValueError):
    pass


@dataclass(frozen=True)
class ProcessingLimits:
    zip_entries: int = 10_000
    zip_file_bytes: int = 512 * 1024 * 1024
    zip_total_bytes: int = 2 * 1024 * 1024 * 1024
    zip_ratio: int = 1000
    zip_seconds: float = 120
    emz_input_bytes: int = 64 * 1024 * 1024
    emz_expanded_bytes: int = 128 * 1024 * 1024
    image_input_bytes: int = 256 * 1024 * 1024
    image_frames: int = 100
    image_frame_pixels: int = 100_000_000
    image_total_pixels: int = 200_000_000


DEFAULT_LIMITS = ProcessingLimits()
CHUNK_BYTES = 64 * 1024
IMAGE_FORMATS = ("JPEG", "PNG", "TIFF", "BMP")


@dataclass
class ArchiveBudget:
    limits: ProcessingLimits = DEFAULT_LIMITS
    entries: int = 0
    expanded_bytes: int = 0

    def admit(self, infos):
        if self.entries + len(infos) > self.limits.zip_entries:
            raise SecurityLimitError("ZIP file count exceeds the conversion limit.")
        total = 0
        for info in infos:
            if info.file_size > self.limits.zip_file_bytes:
                raise SecurityLimitError("ZIP member exceeds the size limit.")
            if info.file_size > max(1, info.compress_size) * self.limits.zip_ratio:
                raise SecurityLimitError("ZIP compression ratio exceeds the limit.")
            total += info.file_size
        if self.expanded_bytes + total > self.limits.zip_total_bytes:
            raise SecurityLimitError("ZIP expanded size exceeds the conversion limit.")
        self.entries += len(infos)

    def consume(self, count):
        if self.expanded_bytes + count > self.limits.zip_total_bytes:
            raise SecurityLimitError("ZIP actual output exceeds the conversion limit.")
        self.expanded_bytes += count


def bounded_gzip(payload, limits=DEFAULT_LIMITS):
    if len(payload) > limits.emz_input_bytes:
        raise SecurityLimitError("EMZ input exceeds the size limit.")
    output = bytearray()
    with gzip.GzipFile(fileobj=io.BytesIO(payload)) as source:
        while True:
            chunk = source.read(min(CHUNK_BYTES, limits.emz_expanded_bytes - len(output) + 1))
            if not chunk:
                break
            if len(output) + len(chunk) > limits.emz_expanded_bytes:
                raise SecurityLimitError("EMZ expanded data exceeds the size limit.")
            output.extend(chunk)
    return bytes(output)


def check_image_dimensions(image, limits=DEFAULT_LIMITS, total=0):
    pixels = image.width * image.height
    if pixels <= 0 or pixels > limits.image_frame_pixels or total + pixels > limits.image_total_pixels:
        raise SecurityLimitError("Image pixel count exceeds the conversion limit.")
    return total + pixels
