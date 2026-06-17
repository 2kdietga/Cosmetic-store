from django.urls import path

from . import views

app_name = 'products'

urlpatterns = [
    path('', views.home, name='home'),
    path('san-pham/', views.ProductListView.as_view(), name='product_list'),
    path('best-seller/', views.ProductListView.as_view(), {'status': 'best-seller'}, name='best_seller'),
    path('san-pham-moi/', views.ProductListView.as_view(), {'status': 'new'}, name='new_arrivals'),
    path('khuyen-mai/', views.ProductListView.as_view(), {'status': 'sale'}, name='sale_products'),
    path('danh-muc/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('thuong-hieu/<slug:slug>/', views.BrandDetailView.as_view(), name='brand_detail'),
    path('san-pham/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
]
