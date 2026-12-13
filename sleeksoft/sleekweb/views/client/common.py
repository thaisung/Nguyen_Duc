"""Hàm dùng chung cho các trang phía khách."""
from ...models import Seo_Page


def get_single(model, count=1):
    """Bản ghi cấu hình duy nhất theo `Count`; trả {} nếu chưa có (hoặc bị trùng)."""
    try:
        return model.objects.get(Count=count)
    except (model.DoesNotExist, model.MultipleObjectsReturned):
        return {}


def get_seo(name_page):
    return Seo_Page.objects.filter(Name_Page=name_page).first()
