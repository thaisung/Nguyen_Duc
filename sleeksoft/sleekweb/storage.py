"""
Storage tự động chuyển ảnh upload sang WebP (giữ độ nét, tốt cho SEO).

Áp dụng cho MỌI file lưu qua default storage:
  - models.ImageField / FileField (Avatar, Photo, Photo1...)
  - ảnh chèn trong nội dung bài viết qua CKEditor (ckeditor_uploader)

Quy tắc:
  - JPG/JPEG/PNG/BMP/TIFF/GIF tĩnh  -> .webp
  - Ảnh đã là WebP thật, GIF/WebP động, SVG, ICO, PDF, file không phải ảnh -> giữ nguyên
  - Nếu chuyển đổi lỗi vì bất kỳ lý do gì -> lưu file gốc (không làm hỏng việc đăng bài)

Cấu hình (tùy chọn) trong settings.py:
  WEBP_QUALITY = 90          # 1-100, càng cao càng nét (mặc định 90)
  WEBP_MAX_DIMENSION = 2560  # cạnh dài tối đa (px), 0 = không resize
"""
from __future__ import annotations

import io
import logging
import os

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from PIL import Image, ImageOps, UnidentifiedImageError

logger = logging.getLogger(__name__)

# Chỉ thử chuyển đổi các đuôi này (tránh mở PDF, video... bằng Pillow)
CONVERTIBLE_EXTENSIONS = {".jpg", ".jpeg", ".jfif", ".png", ".bmp", ".tif", ".tiff", ".gif", ".webp"}
# Định dạng nguồn thường là đồ họa/logo/chữ -> thử nén lossless để giữ nét tuyệt đối
GRAPHIC_FORMATS = {"PNG", "GIF", "BMP", "TIFF"}
# Giới hạn số pixel để thử lossless (lossless chậm với ảnh rất lớn)
LOSSLESS_MAX_PIXELS = 4_000_000


def _setting(name, default):
    return getattr(settings, name, default)


def convert_to_webp(data: bytes) -> bytes | None:
    """Trả về bytes WebP, hoặc None nếu không cần/không thể chuyển."""
    quality = int(_setting("WEBP_QUALITY", 90))
    max_dim = int(_setting("WEBP_MAX_DIMENSION", 2560))

    try:
        img = Image.open(io.BytesIO(data))
    except UnidentifiedImageError:
        return None  # đuôi ảnh nhưng nội dung không phải ảnh -> lưu nguyên

    with img:
        src_format = (img.format or "").upper()

        # Đã là WebP thật -> giữ nguyên
        if src_format == "WEBP":
            return None
        # Ảnh động (GIF động) -> giữ nguyên để không mất animation
        if getattr(img, "is_animated", False):
            return None

        icc_profile = img.info.get("icc_profile")  # giữ đúng màu

        # Xoay ảnh theo EXIF (ảnh chụp điện thoại) rồi bỏ EXIF (GPS, thông tin máy)
        img = ImageOps.exif_transpose(img)

        has_alpha = img.mode in ("RGBA", "LA") or (
            img.mode == "P" and "transparency" in img.info
        )
        img = img.convert("RGBA" if has_alpha else "RGB")

        # Chỉ thu nhỏ ảnh quá lớn, giữ nguyên tỉ lệ, dùng LANCZOS cho nét
        if max_dim > 0 and max(img.size) > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)

        save_kwargs = {"format": "WEBP"}
        if icc_profile:
            save_kwargs["icc_profile"] = icc_profile

        # Lossy chất lượng cao (phù hợp ảnh chụp)
        lossy = io.BytesIO()
        img.save(lossy, quality=quality, method=6, exact=has_alpha, **save_kwargs)
        best = lossy.getvalue()

        # Ảnh đồ họa/logo (PNG...) -> thử lossless, chọn file nhỏ hơn
        if src_format in GRAPHIC_FORMATS and img.width * img.height <= LOSSLESS_MAX_PIXELS:
            lossless = io.BytesIO()
            img.save(lossless, lossless=True, quality=100, method=4, exact=has_alpha, **save_kwargs)
            if lossless.tell() <= len(best):
                best = lossless.getvalue()

        return best


class WebPFileSystemStorage(FileSystemStorage):
    """FileSystemStorage tự động chuyển ảnh sang WebP khi lưu."""

    def save(self, name, content, max_length=None):
        if name is None:
            name = content.name

        root, ext = os.path.splitext(name)
        if ext.lower() in CONVERTIBLE_EXTENSIONS:
            try:
                if hasattr(content, "seek"):
                    content.seek(0)
                data = content.read()
                if hasattr(content, "seek"):
                    content.seek(0)  # để code phía sau (thumbnail CKEditor) đọc lại được

                webp_bytes = convert_to_webp(data)
                if webp_bytes is not None:
                    name = f"{root}.webp"
                    content = ContentFile(webp_bytes, name=os.path.basename(name))
            except Exception:  # không bao giờ chặn việc upload vì lỗi chuyển đổi
                logger.exception("Không chuyển được ảnh sang WebP: %s", name)
                if hasattr(content, "seek"):
                    content.seek(0)

        return super().save(name, content, max_length=max_length)
