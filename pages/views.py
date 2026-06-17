from django.shortcuts import get_object_or_404, render

from .models import StaticPage


def about(request):
    page = StaticPage.objects.filter(slug='gioi-thieu', is_active=True).first()
    return render(request, 'pages/about.html', {'page': page})


def contact(request):
    return render(request, 'pages/contact.html')


def policy(request):
    page = StaticPage.objects.filter(slug='chinh-sach-mua-hang', is_active=True).first()
    return render(request, 'pages/policy.html', {'page': page})


def static_page(request, slug):
    page = get_object_or_404(StaticPage, slug=slug, is_active=True)
    return render(request, 'pages/static_page.html', {'page': page})

# Create your views here.
