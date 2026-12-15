from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import HttpResponse
from django.conf import settings
from django.core.mail import send_mail
from .models import HeroSlide, Service, Location, Certification, GalleryImage, Testimonial
from .forms import EnquiryForm

def home(request):
    return render(request, "website/home.html", {
        "slides": HeroSlide.objects.filter(active=True),
        "services": Service.objects.filter(active=True, featured=True)[:8],
        "locations": Location.objects.filter(active=True),
        "certifications": Certification.objects.filter(active=True),
        "gallery": GalleryImage.objects.filter(active=True)[:6],
        "testimonials": Testimonial.objects.filter(active=True)[:4],
    })

def about(request):
    return render(request, "website/about.html", {"locations": Location.objects.filter(active=True), "certifications": Certification.objects.filter(active=True)})

def services(request):
    return render(request, "website/services.html", {"services": Service.objects.filter(active=True)})

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, active=True)
    return render(request, "website/service_detail.html", {"service": service, "related": Service.objects.filter(active=True).exclude(pk=service.pk)[:3]})

def quality(request):
    return render(request, "website/quality.html", {"certifications": Certification.objects.filter(active=True)})

def locations(request):
    return render(request, "website/locations.html", {"locations": Location.objects.filter(active=True)})

def contact(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        enquiry = form.save()
        try:
            send_mail(
                f"New website enquiry: {enquiry.service}",
                f"Name: {enquiry.name}\nCompany: {enquiry.company}\nEmail: {enquiry.email}\nPhone: {enquiry.phone}\nService: {enquiry.service}\nOrigin: {enquiry.origin}\nDestination: {enquiry.destination}\n\n{enquiry.message}",
                settings.CONTACT_EMAIL, [settings.CONTACT_EMAIL], fail_silently=True
            )
        except Exception:
            pass
        messages.success(request, "Thank you. Your enquiry has been received. Our team will get back to you.")
        return redirect("contact")
    return render(request, "website/contact.html", {"form": form})

def robots_txt(request):
    return HttpResponse(f"User-agent: *\nAllow: /\nSitemap: {settings.SITE_URL}/sitemap.xml\n", content_type="text/plain")
