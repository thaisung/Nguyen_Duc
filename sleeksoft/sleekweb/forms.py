from django import forms

from .models import BlogPost, Edit_kqls1, Edit_ttgt1, KqlsPost, Product

IMAGE_ERROR = 'File này không phải ảnh hợp lệ hoặc đã bị hỏng.'
ERROR_MESSAGES = {
    'required': 'Vui lòng không để trống.',
    'unique': 'Giá trị này đã được dùng, vui lòng nhập giá trị khác.',
    'max_length': 'Tối đa %(limit_value)d ký tự (đang có %(show_value)d).',
}
INVALID_MESSAGES = {
    forms.SlugField: 'Chỉ dùng chữ không dấu, số, dấu - và _, không có khoảng trắng. Ví dụ: kem-duong-am',
    forms.URLField: 'Link chưa đúng, phải có dạng https://...',
    forms.ImageField: IMAGE_ERROR,
}


class AdminForm(forms.ModelForm):
    """Form quản trị với thông báo lỗi tiếng Việt."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.error_messages.update(ERROR_MESSAGES)
            if type(field) in INVALID_MESSAGES:
                field.error_messages['invalid'] = INVALID_MESSAGES[type(field)]
            if isinstance(field, forms.ImageField):
                field.error_messages.update({
                    'invalid_image': IMAGE_ERROR,
                    'invalid_extension': IMAGE_ERROR,
                    'empty': 'File ảnh bị rỗng.',
                    'max_length': 'Tên file ảnh quá dài, vui lòng đổi tên ngắn hơn.',
                })


class ProductForm(AdminForm):
    class Meta:
        model = Product
        fields = [
                'Cosbeauty_link',
                'Slug',
                'Seo_Title',
                'Seo_Description',
                'Name',
                'Title',
                'Category',
                'Introduce',
                'Describe',
                'Main_ingredients',
                'How_use',
                'Avatar'
                ]
        labels = {
            'Slug': 'Đường dẫn',
            'Seo_Title': 'Tiêu đề SEO',
            'Seo_Description': 'Mô tả SEO',
            'Cosbeauty_link': 'Đường link Cosbeauty',
            'Name': 'Tên sản phẩm',
            'Title': 'Chi tiết',
            'Category': 'Danh mục sản phẩm',
            'Introduce': 'Giới thiệu sản phẩm',
            'Describe': 'Mô tả sản phẩm',
            'Main_ingredients': 'Thành phần chính',
            'How_use': 'Cách sử dụng',
            'Avatar': 'Ảnh đại diện'
        }

class BlogPostForm(AdminForm):
    class Meta:
        model = BlogPost
        fields = ['Slug','Seo_Title','Seo_Description','Title', 'Content','Avatar']
        labels = {
            'Slug': 'Đường dẫn',
            'Seo_Title': 'Tiêu đề SEO',
            'Seo_Description': 'Mô tả SEO',
            'Title': 'Tiêu đề',
            'Content': 'Nội dung bài viết',
            'Avatar': 'Ảnh đại diện'
        }

class ttgt1Form(AdminForm):
    class Meta:
        model = Edit_ttgt1
        fields = ['Slug','Seo_Title','Seo_Description','Title','Category', 'Content','Photo']
        labels = {
            'Slug': 'Đường dẫn',
            'Seo_Title': 'Tiêu đề SEO',
            'Seo_Description': 'Mô tả SEO',
            'Title': 'Tiêu đề',
            'Category':'Danh mục',
            'Content': 'Nội dung bài viết',
            'Photo': 'Ảnh đại diện'
        }

class Edit_kqls1_Form(AdminForm):
    class Meta:
        model = Edit_kqls1
        fields = ['Content']
        labels = {
            'Content': 'Nội dung bài viết',
        }

class KqlsPostForm(AdminForm):
    class Meta:
        model = KqlsPost
        fields = ['Slug','Seo_Title','Seo_Description','Title', 'Content','Avatar']
        labels = {
            'Slug': 'Đường dẫn',
            'Seo_Title': 'Tiêu đề SEO',
            'Seo_Description': 'Mô tả SEO',
            'Title': 'Tiêu đề',
            'Content': 'Nội dung bài viết',
            'Avatar': 'Ảnh đại diện'
        }
