from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import DetailView, ListView

from contacts.forms import ContactRequestForm
from pages.models import Banner

from .models import Brand, Category, Product


def product_queryset():
    return Product.objects.filter(
        is_active=True,
        category__is_active=True,
        brand__is_active=True,
    ).select_related('brand', 'category')


def active_categories():
    return Category.objects.filter(is_active=True).annotate(
        active_product_count=Count('products', filter=Q(products__is_active=True))
    )


def home(request):
    banners = Banner.objects.filter(is_active=True)[:3]
    categories = active_categories()
    brands = Brand.objects.filter(is_active=True, is_featured=True)[:8]
    best_sellers = product_queryset().filter(is_best_seller=True)[:8]
    new_arrivals = product_queryset().filter(is_new_arrival=True)[:8]
    sale_products = product_queryset().filter(Q(is_on_sale=True) | Q(sale_price__isnull=False))[:8]
    featured_products = product_queryset().filter(is_featured=True)[:8]
    return render(request, 'products/home.html', {
        'banners': banners,
        'categories': categories,
        'brands': brands,
        'best_sellers': best_sellers,
        'new_arrivals': new_arrivals,
        'sale_products': sale_products,
        'featured_products': featured_products,
    })


class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        qs = product_queryset()
        query = self.request.GET.get('q', '').strip()
        category = self.request.GET.get('category', '').strip()
        brand = self.request.GET.get('brand', '').strip()
        status = self.kwargs.get('status') or self.request.GET.get('status', '').strip()
        skin_type = self.request.GET.get('skin_type', '').strip()
        sort = self.request.GET.get('sort', '-created_at')

        if query:
            qs = qs.filter(
                Q(name__icontains=query)
                | Q(sku__icontains=query)
                | Q(short_description__icontains=query)
                | Q(brand__name__icontains=query)
            )
        if category:
            qs = qs.filter(category__slug=category)
        if brand:
            qs = qs.filter(brand__slug=brand)
        if skin_type:
            qs = qs.filter(skin_type=skin_type)
        if status == 'best-seller':
            qs = qs.filter(is_best_seller=True)
        elif status == 'new':
            qs = qs.filter(is_new_arrival=True)
        elif status == 'sale':
            qs = qs.filter(Q(is_on_sale=True) | Q(sale_price__isnull=False))

        sort_map = {
            'price': 'price',
            '-price': '-price',
            'name': 'name',
            '-created_at': '-created_at',
        }
        return qs.order_by(sort_map.get(sort, '-created_at'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = active_categories()
        context['brands'] = Brand.objects.filter(is_active=True)
        context['skin_types'] = Product.SKIN_TYPES
        context['filters'] = self.request.GET
        title_map = {
            'best-seller': 'Best seller',
            'new': 'Sản phẩm mới',
            'sale': 'Khuyến mãi',
        }
        status = self.kwargs.get('status') or self.request.GET.get('status', '').strip()
        context['page_title'] = title_map.get(status, 'Tất cả sản phẩm')
        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'

    def get_queryset(self):
        return product_queryset().prefetch_related('images')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.object
        context['form'] = ContactRequestForm()
        context['related_products'] = product_queryset().filter(category=product.category).exclude(id=product.id)[:4]
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = ContactRequestForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.product = self.object
            contact.save()
            return redirect(f'{reverse("products:product_detail", kwargs={"slug": self.object.slug})}?sent=1')
        context = self.get_context_data()
        context['form'] = form
        return self.render_to_response(context)


class CategoryDetailView(ProductListView):
    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'], is_active=True)
        return super().get_queryset().filter(category=self.category)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = self.category.name
        context['current_category'] = self.category
        return context


class BrandDetailView(ProductListView):
    def get_queryset(self):
        self.brand = get_object_or_404(Brand, slug=self.kwargs['slug'], is_active=True)
        return super().get_queryset().filter(brand=self.brand)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = self.brand.name
        context['current_brand'] = self.brand
        return context
