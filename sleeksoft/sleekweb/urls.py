from django.contrib.sitemaps.views import sitemap
from django.http import Http404
from django.urls import include, path
from django.views.decorators.http import require_safe

from .models import BlogPost, KqlsPost, Product
from .robots import robots_txt
from .sitemaps import StaticViewSitemap, detail_BlogPost_Sitemap, detail_KqlsPost_Sitemap, detail_product_Sitemap
from .views.admin.change_blog_admin import (
    change_blog_add_admin,
    change_blog_admin,
    change_blog_edit_admin,
    change_blog_remove_admin,
)
from .views.admin.change_dsdt_admin import (
    change_dsdt_admin,
    change_dsdt_order_admin,
    change_dsdt_remove_admin,
)
from .views.admin.change_kqls1_admin import change_kqls1_admin
from .views.admin.change_kqls_admin import change_kqls_admin
from .views.admin.change_kqls_post_admin import (
    change_kqls_post_add_admin,
    change_kqls_post_admin,
    change_kqls_post_edit_admin,
    change_kqls_post_remove_admin,
)
from .views.admin.change_lh_admin import change_lh_admin
from .views.admin.change_nckh_admin import (
    change_nckh1_admin,
    change_nckh1_order_admin,
    change_nckh2_admin,
    change_nckh2_order_admin,
    change_nckh_admin,
)
from .views.admin.change_ncls_admin import change_ncls_admin
from .views.admin.change_seo_admin import change_seo_page_admin
from .views.admin.change_tnsm_admin import change_tnsm1_admin, change_tnsm1_order_admin, change_tnsm_admin
from .views.admin.change_ttgt_admin import (
    change_ttgt1_add_admin,
    change_ttgt1_admin,
    change_ttgt1_edit_admin,
    change_ttgt1_order_admin,
    change_ttgt1_remove_admin,
    change_ttgt_admin,
)
from .views.admin.change_vct_admin import change_vct1_admin, change_vct1_order_admin, change_vct_admin
from .views.admin.change_website_admin import change_website_admin
from .views.admin.image_content_admin import image_content_admin
from .views.admin.image_slider_admin import (
    change_home_admin,
    image_slider_admin,
    image_slider_order_admin,
    image_slider_remove_admin,
)
from .views.admin.login_admin import login_admin, logout_admin
from .views.admin.product_admin import (
    product_add_admin,
    product_admin,
    product_edit_admin,
    product_remove_admin,
    size_product_add_admin,
    size_product_remove_admin,
)
from .views.admin.user_admin import user_change_password_admin, user_edit_admin
from .views.client.about_lien_he_client import about_lien_he_client
from .views.client.about_tam_nhin_va_su_menh_client import about_tam_nhin_va_su_menh_client
from .views.client.about_tin_tuc_giai_thuong_client import (
    about_tin_tuc_giai_thuong_client,
    about_tin_tuc_giai_thuong_detail_client,
)
from .views.client.about_ve_chung_toi_client import about_ve_chung_toi_client
from .views.client.api_client import search_client
from .views.client.detail_product_client import detail_product_client
from .views.client.home_tabs_client import tab_best_sellers_client, tab_products_client, tab_regimens_client
from .views.client.link_ket_qua_lam_san_client import kqls_post_detail_client, link_ket_qua_lam_san_client
from .views.client.link_nghien_cuu_khoa_hoc_client import link_nghien_cuu_khoa_hoc_client
from .views.client.login_client import login_client
from .views.client.nav_blog_client import nav_blog_client, nav_blog_detail_client
from .views.client.nav_nghien_cuu_lam_san import nav_nghien_cuu_lam_san
from .views.client.nav_products_client import nav_products_client
from .views.client.select_partner_client import select_kvmb_client, select_kvmn_client
from .views.client.signup_email_client import signup_email_client

sitemaps_dict = {
    'static': StaticViewSitemap,
    'product': detail_product_Sitemap,
    'blog': detail_BlogPost_Sitemap,
    'kqls': detail_KqlsPost_Sitemap,
}

# /<slug>.html dùng chung cho sản phẩm, blog và kết quả lâm sàng (slug không trùng nhau - xem models.save)
SLUG_VIEWS = (
    (Product, detail_product_client),
    (BlogPost, nav_blog_detail_client),
    (KqlsPost, kqls_post_detail_client),
)


@require_safe
def slug_router(request, slug):
    for model, view in SLUG_VIEWS:
        obj = model.objects.filter(Slug=slug).first()
        if obj:
            return view(request, obj)
    raise Http404()


urlpatterns = [

    path('api/search', search_client, name='search_client'),

    path('sitemap.xml', sitemap, {'sitemaps': sitemaps_dict}, name='sitemap'),
    path("robots.txt", robots_txt),

    path('account/login', login_client,name='login_client'),

    path('', tab_best_sellers_client,name='tab_best_sellers_client'),
    path('products-home', tab_products_client,name='tab_products_client'),
    path('regimens-home', tab_regimens_client,name='tab_regimens_client'),

    path('blog', nav_blog_client,name='nav_blog_client'),
    path('mineral-research', nav_nghien_cuu_lam_san,name='nav_nghien_cuu_lam_san'),
    path('products', nav_products_client,name='nav_products_client'),

    path('north-partner', select_kvmb_client,name='select_kvmb_client'),
    path('southern-partner', select_kvmn_client,name='select_kvmn_client'),

    path('about-us', about_ve_chung_toi_client,name='about_ve_chung_toi_client'),
    path('news-awards', about_tin_tuc_giai_thuong_client,name='about_tin_tuc_giai_thuong_client'),
    path('news-awards/<str:slug>/',about_tin_tuc_giai_thuong_detail_client,name='about_tin_tuc_giai_thuong_detail_client'),
    path('vision-mission', about_tam_nhin_va_su_menh_client,name='about_tam_nhin_va_su_menh_client'),
    path('contact', about_lien_he_client,name='about_lien_he_client'),

    path('scientific-research', link_nghien_cuu_khoa_hoc_client,name='link_nghien_cuu_khoa_hoc_client'),
    path('clinical-results', link_ket_qua_lam_san_client,name='link_ket_qua_lam_san_client'),

    path('<slug:slug>.html', slug_router,name='slug_router'),

    path('admin/login', login_admin,name='login_admin'),
    path('admin/logout', logout_admin,name='logout_admin'),
    path('admin/product', product_admin,name='product_admin'),
    path('admin/product/add', product_add_admin,name='product_add_admin'),
    path('admin/product/edit/<int:pk>/', product_edit_admin,name='product_edit_admin'),
    path('admin/product/remove', product_remove_admin,name='product_remove_admin'),

    path('admin/product/size/add', size_product_add_admin,name='size_product_add_admin'),
    path('admin/product/size/remove',size_product_remove_admin,name='size_product_remove_admin'),

    path('admin/image-content',image_content_admin,name='image_content_admin'),
    path('admin/image-slider',image_slider_admin,name='image_slider_admin'),
    path('admin/image-slider-remove',image_slider_remove_admin,name='image_slider_remove_admin'),
    path('admin/image-slider-order',image_slider_order_admin,name='image_slider_order_admin'),

    path('admin/change-website',change_website_admin,name='change_website_admin'),
    path('admin/change-home',change_home_admin,name='change_home_admin'),
    path('admin/change-ncls',change_ncls_admin,name='change_ncls_admin'),
    path('admin/change-vct',change_vct_admin,name='change_vct_admin'),
    path('admin/change-vct1',change_vct1_admin,name='change_vct1_admin'),
    path('admin/order-change-vct1',change_vct1_order_admin,name='change_vct1_order_admin'),
    path('admin/change-tnsm',change_tnsm_admin,name='change_tnsm_admin'),
    path('admin/change-tnsm1',change_tnsm1_admin,name='change_tnsm1_admin'),
    path('admin/order-change-tnsm1',change_tnsm1_order_admin,name='change_tnsm1_order_admin'),
    path('admin/change-ttgt',change_ttgt_admin,name='change_ttgt_admin'),
    path('admin/change-ttgt1',change_ttgt1_admin,name='change_ttgt1_admin'),

    path('admin/change-ttgt1/add', change_ttgt1_add_admin, name='change_ttgt1_add_admin'),
    path('admin/change-ttgt1/edit/<int:pk>/', change_ttgt1_edit_admin, name='change_ttgt1_edit_admin'),
    path('admin/change-ttgt1/remove/<int:pk>/', change_ttgt1_remove_admin, name='change_ttgt1_remove_admin'),

    path('admin/order-change-ttgt1',change_ttgt1_order_admin,name='change_ttgt1_order_admin'),
    path('admin/change-lh',change_lh_admin,name='change_lh_admin'),
    path('admin/change-nckh',change_nckh_admin,name='change_nckh_admin'),
    path('admin/change-nckh1',change_nckh1_admin,name='change_nckh1_admin'),
    path('admin/order-change-nckh1',change_nckh1_order_admin,name='change_nckh1_order_admin'),
    path('admin/change-nckh2',change_nckh2_admin,name='change_nckh2_admin'),
    path('admin/order-change-nckh2',change_nckh2_order_admin,name='change_nckh2_order_admin'),
    path('admin/change-kqls',change_kqls_admin,name='change_kqls_admin'),
    path('admin/change-kqls1',change_kqls1_admin,name='change_kqls1_admin'),
    path('admin/change-dsdt',change_dsdt_admin,name='change_dsdt_admin'),
    path('admin/change-dsdt-remove',change_dsdt_remove_admin,name='change_dsdt_remove_admin'),
    path('admin/change-dsdt-order',change_dsdt_order_admin,name='change_dsdt_order_admin'),

    path('ckeditor/', include('ckeditor_uploader.urls')),

    path('admin/change-blog', change_blog_admin, name='change_blog_admin'),
    path('admin/change-blog/add', change_blog_add_admin, name='change_blog_add_admin'),
    path('admin/change-blog/edit/<int:pk>/', change_blog_edit_admin, name='change_blog_edit_admin'),
    path('admin/change-blog/remove/<int:pk>/', change_blog_remove_admin, name='change_blog_remove_admin'),

    path('admin/change-kqls-post', change_kqls_post_admin, name='change_kqls_post_admin'),
    path('admin/change-kqls-post/add', change_kqls_post_add_admin, name='change_kqls_post_add_admin'),
    path('admin/change-kqls-post/edit/<int:pk>/', change_kqls_post_edit_admin, name='change_kqls_post_edit_admin'),
    path('admin/change-kqls-post/remove/<int:pk>/', change_kqls_post_remove_admin, name='change_kqls_post_remove_admin'),

    path('admin/user/edit/<int:pk>/', user_edit_admin,name='user_edit_admin'),
    path('admin/user/change-password/', user_change_password_admin,name='user_change_password_admin'),

    path('signup-email',signup_email_client,name='signup_email_client'),

    path('admin/change-seo-page', change_seo_page_admin, name='change_seo_page_admin'),

]
