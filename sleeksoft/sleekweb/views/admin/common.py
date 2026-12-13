"""Hàm dùng chung cho các trang quản trị."""
import re


def clean_html(content):
    """Đổi &nbsp; thành dấu cách thường, trừ &nbsp; đứng một mình trong thẻ (dòng trống)."""
    content = re.sub(r'>(\s*&nbsp;\s*)<', r'>__NBSP_PLACEHOLDER__<', content or '')
    content = content.replace('&nbsp;', ' ')
    return content.replace('__NBSP_PLACEHOLDER__', '&nbsp;')
