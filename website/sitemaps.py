from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Service
class StaticViewSitemap(Sitemap):
    priority = 0.7
    changefreq = "monthly"
    def items(self): return ["home", "about", "services", "quality", "locations", "contact"]
    def location(self, item): return reverse(item)
class ServiceSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8
    def items(self): return Service.objects.filter(active=True)
    def location(self, item): return reverse("service_detail", args=[item.slug])
