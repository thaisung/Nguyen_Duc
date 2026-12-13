import re

from django import template
from django.utils.safestring import mark_safe

register = template.Library()

IMG_RE = re.compile(r'<img\b(?![^>]*\bloading=)', re.I)


@register.filter
def lazy_images(html):
    """Nội dung CKEditor: ảnh từ thứ 2 trở đi chỉ tải khi người đọc cuộn tới."""
    count = 0

    def add_lazy(match):
        nonlocal count
        count += 1
        return match.group(0) if count == 1 else match.group(0) + ' loading="lazy"'

    return mark_safe(IMG_RE.sub(add_lazy, html or ''))
