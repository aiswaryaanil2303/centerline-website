import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from website.models import (
    Certificate,
    Client,
    ProjectGalleryItem,
    Service,
    SiteSettings,
)


class Command(BaseCommand):
    help = "Seed initial Centerline Technical Services content into the database."

    def handle(self, *args, **options):
        site, _ = SiteSettings.objects.get_or_create(
            pk=1,
            defaults={
                "company_name": "Centerline Technical Services Co. LLC",
                "short_name": "Centerline",
                "established_year": "2024",
                "certified_scope": (
                    "Air-conditioning ventilation & air filtration systems installation and maintenance; "
                    "medical equipment sales & maintenance; medical engineering sales & services; "
                    "electromechanical, electrical transmission & control equipment, electrical fittings, "
                    "plumbing & sanitary, false ceiling & light partitions, carpentry, painting, and plaster works."
                ),
            },
        )
        self.stdout.write(f"SiteSettings ready: {site.company_name}")

        services_data = [
            {
                "slug": "hvac",
                "order": 1,
                "title": "Healthcare HVAC Systems",
                "short_description": (
                    "Clean airflow, HEPA filtration, and room pressure control engineered "
                    "to protect patients, staff, visitors, and clinical areas."
                ),
                "hero_eyebrow": "OUR SERVICES / 01",
                "hero_description": (
                    "Clean, controlled airflow engineered for hospitals, clinics, operating rooms, "
                    "and isolation areas—supporting patient safety and continuous clinical care."
                ),
                "overview_title": "Airflow built around patient safety and clinical care.",
                "overview_paragraphs": [
                    "The need for specialized Healthcare HVAC (Heating, Ventilation, and Air Conditioning) is critical and non-negotiable in modern medical facilities. It goes far beyond simple comfort cooling and heating; it is a first-line defence mechanism for infection control, patient safety, and the success of medical procedures.",
                    "Healthcare HVAC is a sophisticated engineering discipline that integrates mechanical systems with medical science and infection control protocols. Investing in a properly designed, installed, and maintained system is a direct investment in positive patient outcomes, clinical efficacy, and operational integrity—handled end-to-end by Centerline.",
                ],
                "featured_static_path": "images/projects/hvac-rooftop-ahu.jpg",
                "featured_caption": "Rooftop Hospital Air Handling Unit (AHU) & Ductwork",
                "solutions_summary": "Controlled air-handling and pressure strategies designed to protect patients, staff, visitors, and surrounding spaces.",
                "solutions_tags": ["Positive pressure", "Negative pressure", "HEPA filtration", "Laminar flow", "Differential pressure monitoring", "UV exhaust"],
            },
            {
                "slug": "modular-construction",
                "order": 2,
                "title": "Healthcare Modular Construction",
                "short_description": (
                    "Organized modular buildouts for patient towers, ER/urgent care, imaging suites, "
                    "BSL-2 labs, pharmacies, surgical suites, clinics, and temporary spaces."
                ),
                "hero_eyebrow": "OUR SERVICES / 02",
                "hero_description": (
                    "Flexible, organized modular clinical spaces built for fast deployment, "
                    "clean finishes, and practical everyday medical workflows."
                ),
                "overview_title": "Faster, cleaner, and scalable healthcare spaces.",
                "overview_paragraphs": [
                    "The need for healthcare modular construction is more pressing than ever. The healthcare sector faces immense pressure from aging populations, rising costs, rapidly evolving technology, and public health crises such as pandemics.",
                    "Modular construction emerges as a vital solution, offering the speed, precision, cost certainty, and scalability that modern healthcare requires—and Centerline coordinates design, modular buildout, utility integration, and turnkey handover.",
                ],
                "featured_static_path": "images/projects/modular-operating-theater.jpg",
                "featured_caption": "Completed Modular Operating Theater & Laminar Ceiling",
                "solutions_summary": "Organized modular buildouts for patient towers, emergency and urgent care, imaging suites, BSL-2 labs, pharmacies, surgical suites, clinics, and temporary spaces.",
                "solutions_tags": ["Patient towers", "ED & urgent care", "Imaging suites", "BSL-2 labs", "Pharmacies", "Surgical suites", "Clinical & admin", "Temporary facilities"],
            },
            {
                "slug": "infection-control",
                "order": 3,
                "title": "Infection Control Systems",
                "short_description": (
                    "JCI-aligned room layouts, negative pressure (AIIR) and protective (PE) rooms, "
                    "hands-free hygiene sinks, and hygienic surfaces."
                ),
                "hero_eyebrow": "OUR SERVICES / 03",
                "hero_description": (
                    "Room design, clean surfaces, and controlled airflow built to prevent "
                    "cross-contamination and protect patients and clinical staff."
                ),
                "overview_title": "Multi-layered protection to break the chain of infection.",
                "overview_paragraphs": [
                    "Infection control infrastructure is not a single entity, but a complex, multi-layered system integrating physical design, engineering, equipment, protocols, and human resources.",
                    "Centerline delivers JCI-aligned patient room designs, isolation and protective suites, hygienic seamless surfaces, water safety, UV disinfection, and smart monitoring technologies.",
                ],
                "featured_static_path": "images/projects/infection-pressure-monitor.jpg",
                "featured_caption": "Differential Room Pressure Monitor (Positive / Negative Control)",
                "solutions_summary": "Multi-layered controls spanning JCI-aligned room design, isolation and protective rooms, airflow direction, and easy-to-clean surfaces.",
                "solutions_tags": ["AIIR (≥12 ACH)", "Protective (PE) rooms", "Hand hygiene sinks", "Uni-directional airflow", "Non-porous surfaces", "Copper-alloy fixtures"],
            },
            {
                "slug": "medical-gas",
                "order": 4,
                "title": "Medical Gas Supply Units (BHU & Pendants)",
                "short_description": (
                    "Bed head units and ceiling pendants delivering medical gases "
                    "(O₂, vacuum, medical air, N₂, N₂O, AGSS, CO₂), power, data, and lighting at the point of care."
                ),
                "hero_eyebrow": "OUR SERVICES / 04",
                "hero_description": (
                    "Wall-mounted bed head units and ceiling pendants that keep medical gases, "
                    "power, data, and lighting organized right at the patient bed or procedure table."
                ),
                "overview_title": "Clean, accessible medical gas, power, and data at the point of care.",
                "overview_paragraphs": [
                    "Hospital bed head units and pendants are critical components of patient room design, delivering essential medical gases, power, and data to the point of care.",
                    "Their primary purpose is to remove clutter and trip hazards from the floor, improve patient and staff safety, and provide reliable access to critical utilities—planned, supplied, installed, tested, and maintained by Centerline.",
                ],
                "featured_static_path": "images/projects/medical-gas-pendants-or.jpg",
                "featured_caption": "Articulated Ceiling Medical Gas Pendants",
                "solutions_summary": "Wall-mounted bed head units and ceiling pendants that clear floor space while bringing gases, power, data, and lighting to the bed or operating table.",
                "solutions_tags": ["O₂", "Vacuum", "Medical Air", "N₂", "N₂O", "AGSS & CO₂", "AC Power, Data & Lighting"],
            },
            {
                "slug": "hospital-electrical",
                "order": 5,
                "title": "Hospital Electrical System",
                "short_description": (
                    "Reliable power distribution, automatic transfer switches (ATS), generators, "
                    "and UPS backup for continuous clinical operations."
                ),
                "hero_eyebrow": "OUR SERVICES / 05",
                "hero_description": (
                    "Dependable hospital power distribution and backup electrical systems built "
                    "to keep life-saving equipment and clinical departments running without interruption."
                ),
                "overview_title": "A critical life-support system engineered never to fail.",
                "overview_paragraphs": [
                    "Unlike a standard commercial building, a hospital's electrical system is a critical life-support system designed around redundancy and reliability.",
                    "The design philosophy is not if a component fails, but when it fails, the next layer of backup is already in place to take over.",
                ],
                "featured_static_path": "images/projects/electrical-main-switchgear.jpg",
                "featured_caption": "Hospital Main Distribution Switchgear & Breakers",
                "solutions_summary": "Layered backup power built for continuous clinical operation and rapid automatic transfer during grid interruptions.",
                "solutions_tags": ["Normal power source", "ATS (≤10s transfer)", "Generators", "UPS"],
            },
        ]

        service_map = {}
        for item in services_data:
            svc, _ = Service.objects.update_or_create(slug=item["slug"], defaults=item)
            service_map[svc.slug] = svc
        self.stdout.write(f"Services seeded: {len(service_map)}")

        clients_data = [
            (1, "Emirates Health Services", "Ministry of Health, UAE", "images/clients/emirates-health-services.jpg"),
            (2, "Burjeel", "Burjeel Holdings", "images/clients/burjeel.jpg"),
            (3, "ART", "Healthcare organization", "images/clients/art.jpg"),
            (4, "Sheikh Khalifa Hospital", "Mubadarat – Fujairah", "images/clients/mubadarat-sheikh-khalifa-hospital.jpg"),
            (5, "Elyzee Hospital", "Healthcare institution", "images/clients/elyzee-hospital.jpg"),
            (6, "Mediclinic", "Healthcare provider", "images/clients/mediclinic.jpg"),
            (7, "Ministry of Health", "Oman", "images/clients/ministry-of-health-oman.jpg"),
            (8, "Royal Hospital", "Healthcare institution", "images/clients/royal-hospital.jpg"),
            (9, "Al Qassimi Hospital", "Ministry of Health, UAE", "images/clients/al-qassimi-hospital.jpg"),
        ]
        for order, name, subtitle, logo_path in clients_data:
            Client.objects.update_or_create(
                name=name,
                subtitle=subtitle,
                defaults={
                    "order": order,
                    "logo_static_path": logo_path,
                    "is_featured_on_home": True,
                    "is_active": True,
                },
            )
        self.stdout.write(f"Clients seeded: {len(clients_data)}")

        certs_data = [
            {
                "order": 1,
                "standard_code": "ISO 9001:2015",
                "category_badge": "Quality Management",
                "title": "Quality Management System",
                "certificate_number": "AE.07.100.9001.4777.0089",
                "issued_date": "April 22, 2026",
                "expiry_date": "April 21, 2029",
                "accent_class": "iso-9001",
                "logo_static_path": "images/certificates/iso-9001-2015-logo.jpg",
                "certificate_static_path": "images/certificates/iso-9001-2015-certificate.png",
            },
            {
                "order": 2,
                "standard_code": "ISO 14001:2015",
                "category_badge": "Environmental Management",
                "title": "Environmental Management System",
                "certificate_number": "AE.30.200.14001.4778.0089",
                "issued_date": "April 22, 2026",
                "expiry_date": "April 21, 2029",
                "accent_class": "iso-14001",
                "logo_static_path": "images/certificates/iso-14001-2015-logo.jpg",
                "certificate_static_path": "images/certificates/iso-14001-2015-certificate.png",
            },
            {
                "order": 3,
                "standard_code": "ISO 45001:2018",
                "category_badge": "Health & Safety",
                "title": "Occupational Health & Safety Management",
                "certificate_number": "AE.16.300.45001.4779.0089",
                "issued_date": "April 22, 2026",
                "expiry_date": "April 21, 2029",
                "accent_class": "iso-45001",
                "logo_static_path": "images/certificates/iso-45001-2018-logo.jpg",
                "certificate_static_path": "images/certificates/iso-45001-2018-certificate.png",
            },
        ]
        for cert in certs_data:
            Certificate.objects.update_or_create(
                standard_code=cert["standard_code"],
                defaults=cert,
            )
        self.stdout.write(f"Certificates seeded: {len(certs_data)}")

        gallery_data = [
            # About showcase (6 items)
            (1, "hvac", "Healthcare HVAC", "Rooftop Air Handling Unit & Ductwork", "images/projects/hvac-rooftop-ahu.jpg", True),
            (2, "modular-construction", "Modular Construction", "Modular Surgical Suite & Wall Systems", "images/projects/modular-surgical-suite.jpg", True),
            (3, "infection-control", "Infection Control", "Room Pressure Monitoring & Isolation", "images/projects/infection-pressure-monitor.jpg", True),
            (4, "medical-gas", "Medical Gas Units", "Articulated Ceiling Pendants & BHUs", "images/projects/medical-gas-pendants-or.jpg", True),
            (5, "hospital-electrical", "Hospital Electrical", "Main Switchgear & Critical Distribution", "images/projects/electrical-main-switchgear.jpg", True),
            (6, "modular-construction", "Critical Care", "NICU & Multi-Bay Clinical Spaces", "images/projects/modular-nicu-ward.jpg", True),
            # HVAC gallery
            (7, "hvac", "Healthcare HVAC", "Insulated Supply & Return Air Ductwork", "images/projects/hvac-insulated-ductwork.jpg", False),
            (8, "hvac", "Healthcare HVAC", "Operating Room Laminar Airflow Ceiling Plenum", "images/projects/hvac-laminar-plenum.jpg", False),
            (9, "hvac", "Healthcare HVAC", "External Weatherproof Ductwork & Exhaust Units", "images/projects/hvac-rooftop-duct-network.jpg", False),
            (10, "hvac", "Healthcare HVAC", "Insulated Chilled Water Piping & Isolation Valves", "images/projects/hvac-chilled-water-piping.jpg", False),
            # Modular gallery
            (11, "modular-construction", "Modular Construction", "Modular Cleanroom Theater & Pendant Fit-Out", "images/projects/modular-or-cleanroom.jpg", False),
            (12, "modular-construction", "Modular Construction", "Modular Patient & Maternity Care Room", "images/projects/modular-patient-suite.jpg", False),
            (13, "modular-construction", "Modular Construction", "Modular Partition & Ceiling Grid Framing", "images/projects/modular-wall-framing.jpg", False),
            # Infection control gallery
            (14, "infection-control", "Infection Control", "Ceiling-Mounted HEPA Filtration Module", "images/projects/infection-hepa-module.jpg", False),
            (15, "infection-control", "Infection Control", "Dedicated Isolation Exhaust Air Units", "images/projects/infection-exhaust-units.jpg", False),
            # Medical gas gallery
            (16, "medical-gas", "Medical Gas Units", "Overhead Bed Head Unit (BHU) & Patient Bay", "images/projects/medical-gas-bhu-bed.jpg", False),
            (17, "medical-gas", "Medical Gas Units", "Dual Ceiling Pendants & Point-of-Care Booms", "images/projects/medical-gas-surgical-pendants.jpg", False),
            (18, "medical-gas", "Medical Gas Units", "Wall-Mounted Headwall BHU & Clinical Outlets", "images/projects/medical-gas-headwall-room.jpg", False),
            (19, "medical-gas", "Medical Gas Units", "Multi-Bay Ceiling Gas Columns (NICU)", "images/projects/medical-gas-nicu-columns.jpg", False),
            # Electrical gallery
            (20, "hospital-electrical", "Hospital Electrical", "Isolated Power Supply (IPS) Cabinets", "images/projects/electrical-ips-cabinets.jpg", False),
            (21, "hospital-electrical", "Hospital Electrical", "Variable Frequency Drive (VFD) & Control Panel", "images/projects/electrical-vfd-drives.jpg", False),
            (22, "hospital-electrical", "Hospital Electrical", "Sub-Distribution & Isolator Panels", "images/projects/electrical-sub-panels.jpg", False),
            (23, "hospital-electrical", "Hospital Electrical", "Structured Power & Control Cabling", "images/projects/electrical-cable-termination.jpg", False),
        ]
        for order, svc_slug, cat, title, static_path, show_about in gallery_data:
            ProjectGalleryItem.objects.update_or_create(
                static_path=static_path,
                defaults={
                    "service": service_map.get(svc_slug),
                    "category_label": cat,
                    "title": title,
                    "alt_text": title,
                    "show_on_about": show_about,
                    "order": order,
                    "is_active": True,
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Gallery items seeded: {len(gallery_data)}"))

        admin_password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        if admin_password:
            User = get_user_model()
            admin_username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
            admin_email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "")
            if not User.objects.filter(username=admin_username).exists():
                User.objects.create_superuser(
                    username=admin_username,
                    email=admin_email,
                    password=admin_password,
                )
                self.stdout.write(self.style.SUCCESS(f"Superuser created: {admin_username}"))
