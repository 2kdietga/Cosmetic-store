from django.contrib import admin

from .models import Brand, Category, Product, ProductImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'sort_order')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_active', 'sort_order')


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'is_featured', 'is_active')
    list_filter = ('country', 'is_featured', 'is_active')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_featured', 'is_active')


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'brand',
        'category',
        'price',
        'sale_price',
        'stock_quantity',
        'is_active',
        'is_best_seller',
        'is_new_arrival',
        'is_on_sale',
    )
    list_filter = (
        'category',
        'brand',
        'skin_type',
        'is_active',
        'is_best_seller',
        'is_new_arrival',
        'is_featured',
        'is_on_sale',
    )
    search_fields = ('name', 'sku', 'short_description', 'brand__name')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = (
        'price',
        'sale_price',
        'stock_quantity',
        'is_active',
        'is_best_seller',
        'is_new_arrival',
        'is_on_sale',
    )
    inlines = [ProductImageInline]
    fieldsets = (
        ('Thông tin chính', {
            'fields': ('name', 'slug', 'sku', 'brand', 'category', 'cover_image')
        }),
        ('Giá và tồn kho', {
            'fields': ('price', 'sale_price', 'stock_quantity')
        }),
        ('Nội dung sản phẩm', {
            'fields': (
                'short_description',
                'description',
                'ingredients',
                'usage',
                'skin_type',
                'skin_concerns',
                'volume',
                'origin',
                'expiry_note',
            )
        }),
        ('Trạng thái hiển thị', {
            'fields': (
                'is_active',
                'is_best_seller',
                'is_new_arrival',
                'is_featured',
                'is_on_sale',
            )
        }),
    )


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'alt_text', 'sort_order')
    list_filter = ('product__brand', 'product__category')
    search_fields = ('product__name', 'alt_text')
# Register your models here.
