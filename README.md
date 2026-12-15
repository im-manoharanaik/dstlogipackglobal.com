# DST LogiPack Dynamic Website

A new Django website based on the 12-page DST LogiPack Company Profile & Service Guide 2026.

## Included
- Responsive corporate website with Home, About, Services, service detail pages, Quality & Compliance, Locations and Contact.
- Database-managed hero slides, services, locations, certifications, gallery images and testimonials.
- Enquiry form stored in the database and visible in Django Admin.
- SEO fields for pages and services, sitemap and robots.txt.
- Django Admin with organised content management.
- SQLite for quick local setup; optional MySQL configuration through `.env`.

## Local setup (Windows)
```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations website
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_site
python manage.py runserver
```
Open `http://127.0.0.1:8000` and `/admin/`.

## MySQL
Set `DB_ENGINE=mysql` and update DB_NAME, DB_USER, DB_PASSWORD, DB_HOST and DB_PORT in `.env`. Create the database first, then run migrations.

## cPanel / Passenger deployment
1. Upload and extract the project.
2. Create a Python application in cPanel and install `requirements.txt`.
3. Configure environment variables from `.env.example` in the hosting environment.
4. Set `DB_ENGINE=mysql` and enter your MySQL credentials.
5. Run `python manage.py migrate`, `python manage.py collectstatic --noinput`, and `python manage.py createsuperuser`.
6. Point the application document root / Passenger startup configuration to this project. Set `DJANGO_SETTINGS_MODULE=config.settings` in the WSGI entry point.
7. Restart the Python application.

## Important content verification before launch
The PDF contains placeholders for the UAE telephone number, Ajman office address and NVOCC registration numbers. These are intentionally not fabricated. Update them in Site Settings / relevant admin records before publishing. Confirm regulatory claims, licences and office details before launch.

## Images
The starter site uses remote Unsplash image URLs as illustrative placeholders. Replace them with DST-owned, licensed, authentic facility, shipment, packaging and team photographs through the admin gallery and hero slide records.
