
from django.contrib import admin
from django.apps import apps
from django.db import models


# ---------------------------------------------------------
# DST LOGIPACK - AUTOMATIC WEBSITE ADMIN CONFIGURATION
# ---------------------------------------------------------

admin.site.site_header = "DST LogiPack Administration"
admin.site.site_title = "DST LogiPack Admin"
admin.site.index_title = "Website Management Dashboard"


def get_admin_list_display(model):
    """
    Automatically detect safe fields for Django Admin.
    No assumptions about model field names.
    """
    display_fields = ["__str__"]

    allowed_types = (
        models.CharField,
        models.TextField,
        models.BooleanField,
        models.IntegerField,
        models.PositiveIntegerField,
        models.DecimalField,
        models.DateField,
        models.DateTimeField,
        models.EmailField,
        models.URLField,
    )

    for field in model._meta.get_fields():

        if not getattr(field, "concrete", False):
            continue

        if field.primary_key:
            continue

        if isinstance(field, allowed_types):
            display_fields.append(field.name)

    return tuple(display_fields[:7])


def get_admin_search_fields(model):
    """
    Automatically detect searchable text fields.
    """
    search_fields = []

    for field in model._meta.get_fields():

        if not getattr(field, "concrete", False):
            continue

        if isinstance(field, (models.CharField, models.TextField)):
            search_fields.append(field.name)

    return tuple(search_fields)


def get_admin_list_filter(model):
    """
    Automatically detect useful filter fields.
    """
    filter_fields = []

    for field in model._meta.get_fields():

        if not getattr(field, "concrete", False):
            continue

        if isinstance(
            field,
            (
                models.BooleanField,
                models.DateField,
                models.DateTimeField,
            ),
        ):
            filter_fields.append(field.name)

        elif getattr(field, "choices", None):
            filter_fields.append(field.name)

    return tuple(filter_fields[:5])


class DynamicWebsiteAdmin(admin.ModelAdmin):

    list_per_page = 25
    save_on_top = True
    list_display_links = ("__str__",)

    def get_list_display(self, request):
        return get_admin_list_display(self.model)

    def get_search_fields(self, request):
        return get_admin_search_fields(self.model)

    def get_list_filter(self, request):
        return get_admin_list_filter(self.model)


# ---------------------------------------------------------
# AUTOMATICALLY REGISTER ALL WEBSITE MODELS
# ---------------------------------------------------------

website_app = apps.get_app_config("website")

for model in website_app.get_models():

    try:
        admin.site.register(model, DynamicWebsiteAdmin)

    except admin.sites.AlreadyRegistered:
        pass
