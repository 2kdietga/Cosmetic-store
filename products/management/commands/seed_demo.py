from django.core.management.base import BaseCommand

from core.models import SiteSetting
from pages.models import Banner, StaticPage
from products.models import Brand, Category, Product


class Command(BaseCommand):
    help = 'Create demo data for ChangStore phase 1.'

    def handle(self, *args, **options):
        SiteSetting.objects.update_or_create(
            id=1,
            defaults={
                'site_name': 'Chang Store',
                'tagline': 'Mỹ phẩm Hàn Quốc chọn lọc',
                'hotline': '0900 000 000',
                'email': 'hello@changstore.vn',
                'address': 'TP. Hồ Chí Minh, Việt Nam',
            },
        )

        categories = [
            ('lam-sach', 'Làm sạch', 'Sữa rửa mặt, tẩy trang và sản phẩm làm sạch da.'),
            ('toner', 'Toner', 'Cân bằng da và chuẩn bị cho các bước dưỡng tiếp theo.'),
            ('serum', 'Serum', 'Tinh chất chăm sóc chuyên sâu theo nhu cầu da.'),
            ('kem-duong', 'Kem dưỡng', 'Khóa ẩm và phục hồi hàng rào bảo vệ da.'),
            ('chong-nang', 'Chống nắng', 'Bảo vệ da mỗi ngày trước tia UV.'),
            ('mat-na', 'Mặt nạ', 'Chăm sóc nhanh cho từng nhu cầu da.'),
        ]
        category_map = {}
        for index, (slug, name, description) in enumerate(categories):
            category, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={'name': name, 'description': description, 'sort_order': index, 'is_active': True},
            )
            category_map[name] = category

        brands = ['Beauty of Joseon', 'COSRX', 'Anua', 'Round Lab', 'Laneige']
        brand_map = {}
        for name in brands:
            brand, _ = Brand.objects.update_or_create(
                name=name,
                defaults={'country': 'Hàn Quốc', 'is_featured': True},
            )
            brand_map[name] = brand

        products = [
            {
                'name': 'Beauty of Joseon Relief Sun Rice + Probiotics SPF50+',
                'sku': 'CS-BOJ-SUN',
                'brand': 'Beauty of Joseon',
                'category': 'Chống nắng',
                'price': 320000,
                'sale_price': 285000,
                'short_description': 'Kem chống nắng mỏng nhẹ, hợp với routine hằng ngày.',
                'skin_type': 'all',
                'skin_concerns': 'Bảo vệ da, dưỡng ẩm nhẹ, không nặng mặt.',
                'is_best_seller': True,
                'is_on_sale': True,
                'is_featured': True,
            },
            {
                'name': 'COSRX Low pH Good Morning Gel Cleanser',
                'sku': 'CS-COSRX-CLEANSER',
                'brand': 'COSRX',
                'category': 'Làm sạch',
                'price': 210000,
                'short_description': 'Sữa rửa mặt dạng gel có độ pH thấp, làm sạch dịu nhẹ.',
                'skin_type': 'oily',
                'skin_concerns': 'Làm sạch, hỗ trợ da dầu và da dễ nổi mụn.',
                'is_best_seller': True,
            },
            {
                'name': 'Anua Heartleaf 77% Soothing Toner',
                'sku': 'CS-ANUA-TONER',
                'brand': 'Anua',
                'category': 'Toner',
                'price': 390000,
                'short_description': 'Toner rau má làm dịu da, phù hợp da nhạy cảm.',
                'skin_type': 'sensitive',
                'skin_concerns': 'Làm dịu, cấp ẩm nhẹ, hỗ trợ phục hồi.',
                'is_new_arrival': True,
                'is_featured': True,
            },
            {
                'name': 'Round Lab Birch Juice Moisturizing Cream',
                'sku': 'CS-RL-CREAM',
                'brand': 'Round Lab',
                'category': 'Kem dưỡng',
                'price': 450000,
                'sale_price': 415000,
                'short_description': 'Kem dưỡng cấp ẩm với kết cấu êm và dễ tán.',
                'skin_type': 'dry',
                'skin_concerns': 'Dưỡng ẩm, phục hồi, làm mềm da.',
                'is_on_sale': True,
            },
            {
                'name': 'Laneige Water Sleeping Mask',
                'sku': 'CS-LANEIGE-MASK',
                'brand': 'Laneige',
                'category': 'Mặt nạ',
                'price': 520000,
                'short_description': 'Mặt nạ ngủ cấp ẩm cho làn da căng mướt vào buổi sáng.',
                'skin_type': 'all',
                'skin_concerns': 'Cấp ẩm sâu, làm mịn bề mặt da.',
                'is_new_arrival': True,
            },
            {
                'name': 'COSRX Advanced Snail 96 Mucin Power Essence',
                'sku': 'CS-COSRX-SNAIL',
                'brand': 'COSRX',
                'category': 'Serum',
                'price': 390000,
                'short_description': 'Tinh chất ốc sên hỗ trợ phục hồi và cấp ẩm.',
                'skin_type': 'combination',
                'skin_concerns': 'Phục hồi, cấp ẩm, cải thiện bề mặt da.',
                'is_best_seller': True,
                'is_featured': True,
            },
        ]

        for item in products:
            Product.objects.update_or_create(
                sku=item['sku'],
                defaults={
                    'name': item['name'],
                    'brand': brand_map[item['brand']],
                    'category': category_map[item['category']],
                    'price': item['price'],
                    'sale_price': item.get('sale_price'),
                    'stock_quantity': 20,
                    'short_description': item['short_description'],
                    'description': item['short_description'],
                    'ingredients': 'Thông tin thành phần sẽ được cập nhật chi tiết trong Admin.',
                    'usage': 'Dùng theo hướng dẫn trên bao bì sản phẩm hoặc tư vấn của Chang Store.',
                    'skin_type': item['skin_type'],
                    'skin_concerns': item['skin_concerns'],
                    'volume': 'Đang cập nhật',
                    'is_best_seller': item.get('is_best_seller', False),
                    'is_new_arrival': item.get('is_new_arrival', False),
                    'is_featured': item.get('is_featured', False),
                    'is_on_sale': item.get('is_on_sale', False),
                },
            )

        Banner.objects.filter(title='ChangStore skincare picks').update(is_active=False)
        Banner.objects.update_or_create(
            title='Chang Store skincare picks',
            defaults={
                'subtitle': 'Best seller, sản phẩm mới và khuyến mãi được cập nhật từ Admin.',
                'button_label': 'Xem sản phẩm',
                'link_url': '/san-pham/',
                'is_active': True,
            },
        )

        StaticPage.objects.update_or_create(
            slug='gioi-thieu',
            defaults={
                'title': 'Giới thiệu Chang Store',
                'content': 'Chang Store tập trung vào mỹ phẩm Hàn Quốc chọn lọc, thông tin sản phẩm rõ ràng và tư vấn dễ hiểu.',
                'is_active': True,
            },
        )
        StaticPage.objects.update_or_create(
            slug='chinh-sach-mua-hang',
            defaults={
                'title': 'Chính sách mua hàng',
                'content': 'Giai đoạn đầu Chang Store tiếp nhận nhu cầu mua hàng qua form liên hệ, hotline, Zalo hoặc Facebook.',
                'is_active': True,
            },
        )

        self.stdout.write(self.style.SUCCESS('Demo data for Chang Store has been updated.'))
