from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "company", "email", "phone", "service", "origin", "destination", "cargo_details", "target_date", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder":"Your name"}),
            "company": forms.TextInput(attrs={"placeholder":"Company name"}),
            "email": forms.EmailInput(attrs={"placeholder":"Work email"}),
            "phone": forms.TextInput(attrs={"placeholder":"Phone / WhatsApp"}),
            "origin": forms.TextInput(attrs={"placeholder":"Origin"}),
            "destination": forms.TextInput(attrs={"placeholder":"Destination"}),
            "cargo_details": forms.Textarea(attrs={"rows":3,"placeholder":"Cargo type, weight, volume and dimensions"}),
            "target_date": forms.DateInput(attrs={"type":"date"}),
            "message": forms.Textarea(attrs={"rows":4,"placeholder":"Tell us about your requirement"}),
        }
