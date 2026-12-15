from django.db import models
from django.utils.text import slugify

class SiteSettings(models.Model):
    company_name = models.CharField(max_length=180, default="DST LogiPack Solutions India Pvt. Ltd.")
    tagline = models.CharField(max_length=250, default="Integrated freight, packaging & NVOCC solutions.")
    email = models.EmailField(default="info@dstlogipack.com")
    website = models.URLField(default="https://www.dstlogipack.com")
    india_phone = models.CharField(max_length=60, blank=True)
    uae_phone = models.CharField(max_length=60, default="+971 [XX] [XXX XXXX]")
    india_address = models.TextField(default="Malad West, Mumbai, Maharashtra, India")
    uae_address = models.TextField(default="[Full office address], Ajman, UAE")
    working_hours = models.CharField(max_length=120, default="Mon – Sat, 9:00 – 18:00 (UAE time)")
    footer_note = models.CharField(max_length=250, default="India · UAE · GCC")
    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"
    def __str__(self): return self.company_name

class HeroSlide(models.Model):
    eyebrow = models.CharField(max_length=120, default="COMPANY PROFILE & SERVICE GUIDE · 2026")
    title = models.CharField(max_length=220)
    highlight = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    image_url = models.URLField(blank=True, help_text="Use an image URL, or upload a replacement in your media workflow.")
    primary_label = models.CharField(max_length=60, default="Explore services")
    primary_url = models.CharField(max_length=200, default="/services/")
    secondary_label = models.CharField(max_length=60, default="Request a quote")
    secondary_url = models.CharField(max_length=200, default="/contact/")
    active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["sort_order", "id"]
    def __str__(self): return self.title

class Service(models.Model):
    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.CharField(max_length=260)
    description = models.TextField()
    icon = models.CharField(max_length=40, default="◆", help_text="Short text or symbol used as the service icon.")
    image_url = models.URLField(blank=True)
    features = models.TextField(blank=True, help_text="One feature per line.")
    order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=True)
    active = models.BooleanField(default=True)
    meta_title = models.CharField(max_length=160, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)
    class Meta: ordering = ["order", "title"]
    def save(self, *args, **kwargs):
        if not self.slug: self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    def feature_list(self): return [x.strip() for x in self.features.splitlines() if x.strip()]
    def __str__(self): return self.title

class Location(models.Model):
    name = models.CharField(max_length=120)
    country = models.CharField(max_length=80, default="India")
    role = models.CharField(max_length=120, blank=True)
    address = models.TextField(blank=True)
    map_url = models.URLField(blank=True)
    is_headquarters = models.BooleanField(default=False)
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "name"]
    def __str__(self): return f"{self.name}, {self.country}"

class Certification(models.Model):
    name = models.CharField(max_length=140)
    subtitle = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    logo_url = models.URLField(blank=True)
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "name"]
    def __str__(self): return self.name

class GalleryImage(models.Model):
    title = models.CharField(max_length=140)
    category = models.CharField(max_length=80, blank=True)
    image_url = models.URLField(blank=True)
    caption = models.CharField(max_length=250, blank=True)
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.title

class Testimonial(models.Model):
    customer_name = models.CharField(max_length=120)
    company = models.CharField(max_length=140, blank=True)
    quote = models.TextField()
    active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    class Meta: ordering = ["order", "id"]
    def __str__(self): return self.customer_name

class Enquiry(models.Model):
    SERVICE_CHOICES = [(x, x) for x in ["Freight forwarding", "NVOCC", "3PL & warehousing", "Packaging solutions", "EPAL pallets", "Fumigation & container care", "UAE company setup", "Consultation", "Other"]]
    name = models.CharField(max_length=140)
    company = models.CharField(max_length=160, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=60, blank=True)
    service = models.CharField(max_length=80, choices=SERVICE_CHOICES)
    origin = models.CharField(max_length=180, blank=True)
    destination = models.CharField(max_length=180, blank=True)
    cargo_details = models.TextField(blank=True)
    target_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[("new","New"),("contacted","Contacted"),("quoted","Quoted"),("closed","Closed")], default="new")
    def __str__(self): return f"{self.name} — {self.service}"
