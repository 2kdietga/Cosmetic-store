from .models import SiteSetting
from products.models import Category


def site_settings(request):
    settings = SiteSetting.objects.first()
    categories = Category.objects.filter(is_active=True)
    return {
        'site_settings': settings,
        'nav_categories': categories,
    }
