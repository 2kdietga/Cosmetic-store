from django.db import models


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=120, default='Chang Store')
    tagline = models.CharField(max_length=180, default='Mỹ phẩm Hàn Quốc chọn lọc')
    hotline = models.CharField(max_length=30, blank=True)
    zalo_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site setting'
        verbose_name_plural = 'Site settings'

    def __str__(self):
        return self.site_name

# Create your models here.
