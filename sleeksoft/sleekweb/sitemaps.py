from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import BlogPost, KqlsPost, Product

protocol = 'https'

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'weekly'

    def items(self):
        return [
            'tab_best_sellers_client',
            'tab_products_client',
            'tab_regimens_client',
            'nav_blog_client',
            'nav_nghien_cuu_lam_san',
            'nav_products_client',
            'select_kvmb_client',
            'select_kvmn_client',
            'about_ve_chung_toi_client',
            'about_tin_tuc_giai_thuong_client',
            'about_tam_nhin_va_su_menh_client',
            'about_lien_he_client',
            'link_nghien_cuu_khoa_hoc_client',
            'link_ket_qua_lam_san_client',
        ]

    def location(self, item):
        return reverse(item)
    
class detail_product_Sitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9
    protocol = protocol

    def items(self):
        # Lấy tất cả các Category_product từ cơ sở dữ liệu
        return Product.objects.only('id', 'Slug', 'Update_time').order_by('id')

    def lastmod(self, obj):
        return obj.Update_time

    def location(self, item):
        # Dùng slug của mỗi category_product để tạo đường dẫn
        return reverse('slug_router', kwargs={'slug': item.Slug})
    
class detail_BlogPost_Sitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9
    protocol = protocol

    def items(self):
        # Lấy tất cả các Category_product từ cơ sở dữ liệu
        return BlogPost.objects.only('id', 'Slug', 'Update_time').order_by('id')

    def lastmod(self, obj):
        return obj.Update_time

    def location(self, item):
        # Dùng slug của mỗi category_product để tạo đường dẫn
        return reverse('slug_router', kwargs={'slug': item.Slug})
    
class detail_KqlsPost_Sitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9
    protocol = protocol

    def items(self):
        # Lấy tất cả các Category_product từ cơ sở dữ liệu
        return KqlsPost.objects.only('id', 'Slug', 'Update_time').order_by('id')

    def lastmod(self, obj):
        return obj.Update_time

    def location(self, item):
        # Dùng slug của mỗi category_product để tạo đường dẫn
        return reverse('slug_router', kwargs={'slug': item.Slug})
