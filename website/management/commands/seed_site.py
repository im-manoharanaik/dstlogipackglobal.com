from django.core.management.base import BaseCommand
from website.models import SiteSettings, HeroSlide, Service, Location, Certification

class Command(BaseCommand):
    help = "Load starter DST LogiPack website content based on Company Profile 2026"
    def handle(self, *args, **kwargs):
        SiteSettings.objects.get_or_create(pk=1)
        HeroSlide.objects.get_or_create(title="Integrated freight, packaging & NVOCC solutions.", defaults={
            "eyebrow":"COMPANY PROFILE & SERVICE GUIDE · 2026",
            "highlight":"NVOCC",
            "description":"One accountable partner for freight forwarding, NVOCC consolidation, 3PL warehousing, wooden packaging, EPAL pallets, fumigation and UAE company setup.",
            "image_url":"https://images.unsplash.com/photo-1494412519320-aa613dfb7738?auto=format&fit=crop&w=1600&q=85",
            "sort_order":1})
        data = [
            ("Freight forwarding","Sea, air and road freight across India, UAE and GCC.","We book the space, prepare the documents, coordinate customs with licensed partners and keep you informed at every milestone.","FCL and LCL\nAir freight\nRoad and multimodal\nImport and export\nDoor-to-door coordination","https://images.unsplash.com/photo-1578575437130-527eed3abbec?auto=format&fit=crop&w=1200&q=85"),
            ("NVOCC services","Consolidation, House Bill of Lading and multi-carrier booking for LCL and FCL cargo.","As an NVOCC, DST LogiPack consolidates cargo from many shippers, books space with shipping lines and issues its own House Bill of Lading, subject to applicable registrations.","LCL consolidation\nFCL space booking\nHouse Bill of Lading\nContainer tracking\nDocumentation and proof of delivery","https://images.unsplash.com/photo-1494412574643-35d324698f9b?auto=format&fit=crop&w=1200&q=85"),
            ("3PL & warehousing","Dry storage, inventory control, pick-pack and dispatch for distributors and importers.","Secure dry storage, accurate inventory and reliable dispatch, connected directly to our freight and packaging services.","Dry storage\nStock counts and batch tracking\nPick, pack and dispatch\nShort-term and long-term contracts","https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&w=1200&q=85"),
            ("Packaging solutions","Wooden boxes, crates, cable drums and custom packaging built to load and export standards.","Pallets, boxes, crates and drums engineered around your product, weight and route, heat-treated where export rules require it.","Wooden pallets\nBoxes and crates\nCable drums\nSecuring materials\nCustom export packaging","https://images.unsplash.com/photo-1605600659873-d808a13e4d9a?auto=format&fit=crop&w=1200&q=85"),
            ("Pallets & EPAL","Wooden pallets and EPAL-licensed EUR pallets, heat-treated for export when required.","DST LogiPack holds an EPAL pallet manufacturing licence. EUR pallets follow the European Pallet Association standard and support interchangeable supply chains.","EUR / EPAL pallet 1200 × 800 mm\nIndustrial pallets\nISPM-15 treatment available\nBulk supply","https://images.unsplash.com/photo-1601584115197-04ecc0da31d7?auto=format&fit=crop&w=1200&q=85"),
            ("Fumigation & container care","ISPM-15 heat treatment, fumigation, container lashing and chocking, ODC cargo securing.","Export compliance support from wood packaging treatment to cargo securing, aligned with destination market requirements.","ISPM-15 heat treatment\nFumigation\nLashing and chocking\nODC and flat rack securing","https://images.unsplash.com/photo-1566576912321-d58ddd7a6088?auto=format&fit=crop&w=1200&q=85"),
            ("UAE company setup","End-to-end registration in Ajman and Dubai, from name reservation to trade licence.","We advise mainland or free zone options for your activity, then support setup in the emirate that suits your business.","Activity and jurisdiction consultation\nTrade name reservation\nLicence application\nEstablishment card and MoA\nPost-setup support","https://images.unsplash.com/photo-1512453979798-5ea266f8880c?auto=format&fit=crop&w=1200&q=85"),
            ("Consultation","Describe your cargo or setup and we recommend the right combination of services.","Talk to our team about your cargo, route, packaging or UAE business setup requirements. We will recommend a practical service combination.","Cargo assessment\nRoute planning\nPackaging recommendations\nService coordination","https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=1200&q=85"),
        ]
        for i, (title, short, desc, feats, img) in enumerate(data, 1):
            Service.objects.get_or_create(title=title, defaults={"short_description":short,"description":desc,"features":feats,"image_url":img,"order":i})
        locs = [("Mumbai","India","Headquarters · HQ","Malad West, Mumbai, Maharashtra",True),("Gandhidham","India","Operations hub","",False),("Alwar","India","Operations hub","",False),("South Bangalore","India","Operations hub","",False),("Chennai","India","Operations hub","",False),("Jajpur Road","India","Operations hub","",False),("Taloja","India","Operations hub","",False),("Surat","India","Operations hub","",False),("Ajman","UAE","UAE office · 2026","[Full office address], Ajman, UAE",False)]
        for i, (name,country,role,address,hq) in enumerate(locs, 1):
            Location.objects.get_or_create(name=name,country=country,defaults={"role":role,"address":address,"is_headquarters":hq,"order":i})
        certs = [
            ("ISO 9001:2015","Quality management","Quality management across operations."),
            ("EPAL pallet licence","Licensed EUR pallet manufacturing","Licensed EUR pallet manufacturing, subject to EPAL rules and marking requirements."),
            ("ISPM-15","Heat treatment","Heat treatment and marking of wood packaging for export."),
            ("NVOCC (2026)","Consolidation services","NVOCC launch referenced in the 2026 profile; insert registration details and confirm approvals before publication."),
        ]
        for i,(name,sub,desc) in enumerate(certs,1):
            Certification.objects.get_or_create(name=name,defaults={"subtitle":sub,"description":desc,"order":i})
        self.stdout.write(self.style.SUCCESS("DST LogiPack starter content loaded. Review placeholders before launch."))
