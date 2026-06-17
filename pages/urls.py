from django.urls import path

from . import views

app_name = 'pages'

urlpatterns = [
    path('gioi-thieu/', views.about, name='about'),
    path('lien-he/', views.contact, name='contact'),
    path('chinh-sach/', views.policy, name='policy'),
    path('trang/<slug:slug>/', views.static_page, name='static_page'),
]
