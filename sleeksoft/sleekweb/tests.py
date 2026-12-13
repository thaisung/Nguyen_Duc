"""Chạy: python manage.py test"""
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from .models import BlogPost, Edit_ttgt1, KqlsPost, Photo, Product, Size, User, Website


class SiteTests(TestCase):
    def setUp(self):
        Website.objects.create(Count=1)
        for n in range(6):
            product = Product.objects.create(Name=f'SP {n}', Category='BEST SELLERS')
            Size.objects.create(Belong_Product=product, Name='30ml', Price='1000000')
        self.product = product

    def test_chua_dang_nhap_khong_sua_xoa_duoc_gi(self):
        for url, data in (
            ('/admin/product/remove', {'id': self.product.pk}),
            ('/admin/product/size/remove', {'id': self.product.list_size.first().pk}),
            ('/admin/product/size/add', {'id': self.product.pk, 'Name': 'x', 'Price': '1'}),
            ('/admin/change-ttgt1/add', {'Title': 'spam', 'Content': 'spam'}),
        ):
            self.assertRedirects(self.client.post(url, data), '/admin/login')
        self.assertEqual((Product.objects.count(), Size.objects.count(), Edit_ttgt1.objects.count()), (6, 6, 0))

    def test_quan_tri_van_xoa_duoc(self):
        self.client.force_login(User.objects.create_superuser('boss', 'b@b.vn', 'x'))
        self.client.post('/admin/product/remove', {'id': self.product.pk})
        self.assertEqual(Product.objects.count(), 5)

    def test_trang_khach_mo_duoc_bang_get_va_head(self):
        for url in ('/', '/products', '/blog', '/about-us', f'/{self.product.Slug}.html', '/sitemap.xml'):
            self.assertEqual(self.client.get(url).status_code, 200, url)
            self.assertEqual(self.client.head(url).status_code, 200, url)

    def test_so_truy_van_khong_tang_theo_so_san_pham(self):
        with self.assertNumQueries(4):
            self.client.get('/products')

    def test_form_quan_tri_nhap_sai_giu_noi_dung_va_bao_loi(self):
        self.client.force_login(User.objects.create_superuser('boss', 'b@b.vn', 'x'))
        bai = {m: m.objects.create(Title='Cũ') for m in (Edit_ttgt1, BlogPost, KqlsPost)}
        for url, obj, anh in (
            ('/admin/product/add', None, 'Avatar'),
            (f'/admin/product/edit/{self.product.pk}/', self.product, 'Avatar'),
            ('/admin/change-ttgt1/add', None, 'Photo'),
            (f'/admin/change-ttgt1/edit/{bai[Edit_ttgt1].pk}/', bai[Edit_ttgt1], 'Photo'),
            ('/admin/change-blog/add', None, 'Avatar'),
            (f'/admin/change-blog/edit/{bai[BlogPost].pk}/', bai[BlogPost], 'Avatar'),
            ('/admin/change-kqls-post/add', None, 'Avatar'),
            (f'/admin/change-kqls-post/edit/{bai[KqlsPost].pk}/', bai[KqlsPost], 'Avatar'),
        ):
            response = self.client.post(url, {
                'Slug': 'đường dẫn sai', 'Name': 'Vừa gõ', 'Title': 'Vừa gõ', 'Content': 'Bài dài', 'Describe': 'Bài dài',
                anh: SimpleUploadedFile('a.jpg', b'khong phai anh'),
            })
            self.assertContains(response, 'Chưa lưu được', msg_prefix=url)
            self.assertContains(response, 'ảnh cần chọn lại', msg_prefix=url)
            self.assertContains(response, 'Vừa gõ', msg_prefix=url)
            self.assertContains(response, 'Bài dài', msg_prefix=url)
            self.assertEqual(set(response.context['form'].errors), {'Slug', anh}, url)
            if obj:
                before = obj.Title
                obj.refresh_from_db()
                self.assertEqual(obj.Title, before)
        self.assertEqual((Product.objects.count(), BlogPost.objects.count()), (6, 1))

    def test_form_quan_tri_de_trong_noi_dung_van_luu_duoc(self):
        self.client.force_login(User.objects.create_superuser('boss', 'b@b.vn', 'x'))
        Photo.objects.create(Belong_Product=self.product, Avatar='cu.webp')
        for url, data in (
            ('/admin/product/add', {'Name': 'SP mới'}),
            (f'/admin/product/edit/{self.product.pk}/', {'Name': 'SP đổi tên'}),
            ('/admin/change-ttgt1/add', {'Title': 'Tin mới'}),
            ('/admin/change-blog/add', {'Title': 'Blog mới'}),
            ('/admin/change-kqls-post/add', {'Title': 'KQLS mới'}),
            ('/admin/change-kqls1', {'Content': ''}),
        ):
            self.assertEqual(self.client.post(url, data).status_code, 302, url)
        self.product.refresh_from_db()
        self.assertEqual((self.product.Name, self.product.list_photo.count()), ('SP đổi tên', 1))
        self.assertEqual((Product.objects.count(), Edit_ttgt1.objects.count()), (7, 1))
