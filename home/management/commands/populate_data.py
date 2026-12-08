from django.core.management.base import BaseCommand
from wagtail.models import Page, Site
from home.models import (
    HomePage, HomeFeatureItem, HomeFacilityItem, HomeBenefitItem,
    HomeTestimonialItem, HomeFAQItem
)
from features.models import FeaturePage, FeatureDetailPage, FeatureFlowStep, FeatureBenefitItem
from about.models import AboutPage, AboutFacilityItem, AboutBenefitItem, AboutTestimonialItem
from contact.models import ContactPage
from faqs.models import FAQPage, FAQItem
from partner.models import PartnerPage, PartnerItem
from blog.models import BlogIndexPage, BlogPage
from datetime import date


class Command(BaseCommand):
    help = 'Populate the database with complete Resident E-Services content from the old website including full feature detail pages'

    def handle(self, *args, **options):
        self.stdout.write('Starting comprehensive data population with illustrations...')

        # Get the root page
        root_page = Page.objects.get(depth=1)

        # Clean up existing pages under root
        for child in root_page.get_children():
            child.delete()
            self.stdout.write(f'Cleaned up existing page: {child.title}')

        # ========================================
        # 1. CREATE HOME PAGE
        # ========================================
        home_page = HomePage(
            title="Home",
            slug="home",
            hero_subtitle="Resident E-Services",
            hero_title="We create real solutions to real problems.",
            hero_description="Resident eServices represents a paradigm shift in community management, leveraging technology to enhance efficiency, convenience, and security.",
            hero_cta_text="More Features",
            hero_cta_link="/features/",
            hero_cta2_text="Contact Us",
            hero_cta2_link="/contact/",
            hero_tagline="Empowering Communities with Smart Technology",
            about_subtitle="Empowering Communities",
            about_title="Smart Technology for Smart Societies",
            about_description="At Resident Eservices, we believe that technology should work for you. Our all-in-one solution brings efficiency, transparency, and convenience to community management.",
            about_customer_percentage=70,
            about_customer_label="happy customer",
            about_item1_title="Complaint Management",
            about_item1_desc="Simplify tracking and managing repair requests with our easy-to-use online system.",
            about_item2_title="E-Payments Integration",
            about_item2_desc="Process payments and manage budgets securely and effortlessly.",
            features_subtitle="Our Features",
            features_title="Comprehensive Society Management",
            features_description="Reduce administrative tasks, automate processes, and focus on improving community engagement while driving growth and enhancing overall operational efficiency effectively.",
            benefits_subtitle="Benefits",
            benefits_title="Why Choose Resident eServices",
            benefits_description="By embracing this innovative platform, societies and building owners can elevate service standards, foster community engagement, and establish themselves as leaders.",
            counter1_value=98, counter1_suffix="%", counter1_label="successful client",
            counter2_value=1500, counter2_suffix="+", counter2_label="solutions delivered",
            counter3_value=12, counter3_suffix="+", counter3_label="years of experience",
            testimonials_subtitle="client testimonials",
            testimonials_title="Client testimonials your satisfaction matters",
            testimonials_description="We strive for excellence in every project. Our clients share their satisfaction and experiences, showcasing our commitment to quality and service.",
            faq_subtitle="frequently asked questions",
            faq_title="Answers to your most asked questions",
            video_url="https://www.youtube.com/watch?v=Y-x0efG1seA",
            footer_cta_title="Empowering Communities with Smart Technology",
            footer_ticker_text="Schedule a Free Consultation for Society Management Solutions",
            topbar_email="info@residenteservices.com",
            topbar_address="Islamabad, Pakistan",
            footer_tagline="Transforming Your Lifestyle with Seamless Convenience",
            facebook_url="https://www.facebook.com/residenteservices",
            linkedin_url="https://www.linkedin.com/pulse/resident-eservices-resident-eservices-3vylf/",
        )
        root_page.add_child(instance=home_page)
        self.stdout.write(self.style.SUCCESS('✓ Home page created'))

        # Home Feature Items
        features_data = [
            ("Complaint Management", "Residents can easily lodge and track complaints for quick resolutions."),
            ("E-Payments Integration", "Process payments and manage budgets securely and effortlessly."),
            ("Medical Services", "Access emergency medical assistance easily through our integrated platform."),
            ("SOS Emergency (Panic Button)", "Ensure quick response mechanisms with an SOS panic button module."),
            ("Digital Communication Hub", "Stay connected with residents through real-time messaging and alerts."),
            ("Visitor Management", "Digital tracking of entry and exit times to keep your society safe."),
        ]
        for i, (title, desc) in enumerate(features_data):
            HomeFeatureItem.objects.create(page=home_page, sort_order=i, title=title, description=desc)

        # Home Facility Items
        facility_data = [
            ("Complaint Management", "icon-about-facility-1.svg"),
            ("E-Payments Integration", "icon-about-facility-2.svg"),
            ("Medical Services", "icon-about-facility-3.svg"),
            ("SOS Emergency", "icon-about-facility-4.svg"),
            ("Tenant Management", "icon-about-facility-5.svg"),
            ("Community Center", "icon-about-facility-6.svg"),
        ]
        for i, (title, icon) in enumerate(facility_data):
            HomeFacilityItem.objects.create(page=home_page, sort_order=i, title=title, icon_svg=icon)

        # Home Benefit Items
        benefits = ["Enhanced Efficiency", "Improved Transparency", "User-Friendly Interface", "Customizable Solutions"]
        for i, title in enumerate(benefits):
            HomeBenefitItem.objects.create(page=home_page, sort_order=i, title=title)

        # Home Testimonials
        testimonials = [
            ("Arlene McCoy", "Exceptional quality and outstanding service! Resident eServices has transformed how our society operates. The complaint management and payment systems are seamless.", 5),
            ("David Lee", "The platform is incredibly user-friendly. Managing visitor entries and tenant records has never been easier. Highly recommend to any housing society.", 5),
            ("Tom Marsh", "We've been using Resident eServices for over a year now, and the efficiency improvements are remarkable. The SOS feature gives our residents peace of mind.", 5),
            ("Sarah Johnson", "The digital communication hub keeps everyone informed. No more missed announcements. This platform truly brings our community together.", 5),
        ]
        for i, (name, content, rating) in enumerate(testimonials):
            HomeTestimonialItem.objects.create(page=home_page, sort_order=i, author_name=name, content=content, rating=rating)

        # Home FAQ Items
        faq_data = [
            ("What is Resident eServices?", "Resident eServices is an all-in-one society management platform that simplifies community operations including complaint management, e-payments, visitor tracking, medical services, and more."),
            ("How can my society benefit from Resident eServices?", "Our platform streamlines administrative tasks, improves communication between residents and management, enables digital payments, and provides data-driven insights for better decision-making."),
            ("Is the platform secure for payments?", "Absolutely. We use industry-standard encryption and secure payment gateways to ensure all financial transactions are protected."),
            ("Can Resident eServices be customized for our society?", "Yes, our platform is highly customizable. We tailor solutions to meet the specific needs of each society, ensuring a perfect fit for your community."),
            ("How do we get started with Resident eServices?", "Simply contact us through our website or reach out via email at info@residenteservices.com. Our team will guide you through the onboarding process."),
        ]
        for i, (question, answer) in enumerate(faq_data):
            HomeFAQItem.objects.create(page=home_page, sort_order=i, question=question, answer=answer)

        # ========================================
        # 2. CREATE FEATURES LISTING & DETAIL PAGES
        # ========================================
        features_index = FeaturePage(
            title="Features",
            slug="features",
            subtitle="Our Features",
            heading="Comprehensive Society Management Solutions",
            description="Manage operations like payment tracking, complaint resolution, visitor management, and more with Resident eServices. Streamline your community!",
            cta_title="Have Questions? Contact Us Today",
            cta_description="Ready to transform your community management? Reach out to our team and discover how Resident eServices can streamline your society operations.",
        )
        home_page.add_child(instance=features_index)

        # List of detailed features with complete flow steps, illustrations, and benefits
        detailed_features_catalog = [
            {
                "title": "Complaint Management",
                "slug": "complaint-management",
                "tagline": "Instant Ticketing & Fast Resolution",
                "short_description": "Get your complaints resolved lightning fast! All you need to do is raise a complaint here. The committee members will be notified instantly, and you can track your complaint status at any time.",
                "illustration_image": "65fad240ab771355454434.jpg",
                "icon_svg": "icon-service-item-1.svg",
                "flow_heading": "Step-by-Step Complaint Resolution Flow",
                "flow_subheading": "Follow the seamless process from reporting an issue to final resident sign-off.",
                "body": "<p>Resident eServices Complaint Management system eliminates paper complaint registers, lost requests, and unmonitored delays. Every issue raised by a resident is timestamped, categorized, assigned to the qualified technician, and tracked with real-time SLA metrics.</p>",
                "steps": [
                    ("01", "Homepage", "Log in to the mobile or web app and land on the main resident dashboard.", "step_default.png"),
                    ("02", "Initiate Complaint Registration", "Navigate to the designated section for complaint registration within the app.", "step_default.png"),
                    ("03", "Select Complaint Category", "The system prompts you to select the category of your complaint from predefined categories (Electrical, Plumbing, Security, Cleaning, Maintenance).", "step_default.png"),
                    ("04", "Provide Detailed Description", "Provide a detailed description of the issue, specifying relevant information to aid technicians in rapid resolution.", "step_default.png"),
                    ("05", "Upload Attachments (Optional)", "Attach photos or short video clips directly from your camera or gallery to provide clear visual context.", "step_default.png"),
                    ("06", "Select Complaint Department", "Specify the related department so management can dispatch the correct resource with appropriate equipment.", "step_default.png"),
                    ("07", "Ticket Generation & Real-time Tracking", "The system generates a unique tracking number, enabling users to track live progress with instant push notifications.", "step_default.png"),
                    ("08", "Automatic Forwarding & Dispatch", "The complaint is automatically dispatched to the relevant on-duty field technician based on priority and urgency.", "step_default.png"),
                    ("09", "Resolution & Confirmation", "The technician completes the job, the resident receives a completion notice, confirms resolution, and submits a quality rating.", "step_default.png"),
                ],
                "benefits": [
                    ("Rapid Turnaround", "Automated ticket routing ensures zero delays in assigning technicians to urgent repairs.", "fa-solid fa-bolt"),
                    ("Real-time Tracking", "Residents and committee members have 24/7 visibility into ticket status and history.", "fa-solid fa-clock-rotate-left"),
                    ("Photo & Media Uploads", "Provide clear visual context to prevent repeated inspection visits.", "fa-solid fa-camera"),
                    ("Satisfaction Ratings", "Quality control feedback loops keep maintenance staff accountable and motivated.", "fa-solid fa-star"),
                ]
            },
            {
                "title": "E-Payments Integration",
                "slug": "e-payments",
                "tagline": "Secure, Instant & Automated Billing",
                "short_description": "Make and track payments all in one place including Property Installments, Rental Payments, and Maintenance Bills. Integrate reliable and secure payment gateways with automated recurring billing.",
                "illustration_image": "65fad21f43cf5604045480.jpg",
                "icon_svg": "icon-service-item-2.svg",
                "flow_heading": "Unified E-Payment Workflow",
                "flow_subheading": "Experience hassle-free, secure financial management for all society dues.",
                "body": "<p>E-Payments integration transforms financial administration for modern communities. Eliminate cash handling risks, bounce checks, and manual ledger reconciliation with automatic receipting, real-time banking integrations, and instant transaction logs.</p>",
                "steps": [
                    ("01", "Access E-Payment Module", "Log in to the app, navigate to the E-Payment section, and view all outstanding dues, due dates, and billing history.", "step_default.png"),
                    ("02", "Select Payment Category", "Choose the billing category to pay: Property Installments, Monthly Maintenance Dues, Utility Bills, or Rental Payments.", "step_default.png"),
                    ("03", "Choose Secure Payment Gateway", "Select from supported gateways: Visa, Mastercard, Direct Online Banking (1Link), or Mobile Wallets (EasyPaisa, JazzCash).", "step_default.png"),
                    ("04", "Complete Encrypted Transaction", "Authorize payment through bank-grade 3D Secure verification with instant status response.", "step_default.png"),
                    ("05", "Instant Receipt & History", "Download official digital PDF receipts immediately. The society accounting ledger updates in real time with zero manual intervention.", "step_default.png"),
                ],
                "benefits": [
                    ("Bank-Grade Security", "256-bit encryption safeguards all financial transactions and payment card details.", "fa-solid fa-shield-halved"),
                    ("Automated Bookkeeping", "Zero manual ledger entry required; payments automatically reconcile in accounting books.", "fa-solid fa-calculator"),
                    ("Multiple Gateways", "Supports credit/debit cards, online bank transfers, and mobile microfinance wallets.", "fa-solid fa-credit-card"),
                    ("Payment Reminders", "Automated push and SMS reminders help residents avoid late payment penalties.", "fa-solid fa-bell"),
                ]
            },
            {
                "title": "Medical Services",
                "slug": "emergency-medical-services",
                "tagline": "24/7 Emergency Medical Response",
                "short_description": "Access emergency medical assistance easily through our integrated platform, connecting residents with on-site first responders, doctors, and ambulance dispatchers.",
                "illustration_image": "65fad1ef4946d923481306.jpg",
                "icon_svg": "icon-service-item-3.svg",
                "flow_heading": "Emergency Medical Dispatch Flow",
                "flow_subheading": "Rapid incident reporting and emergency ambulance dispatch within seconds.",
                "body": "<p>In medical emergencies, every second counts. The Medical Services module connects residents directly to society control rooms, on-call doctors, and local hospital emergency response networks.</p>",
                "steps": [
                    ("01", "Homepage Access", "Log in to the mobile application and locate the prominent Medical Emergency icon.", "step_default.png"),
                    ("02", "Select Incident Type", "Choose the nature of the emergency: First Aid Request, Doctor on Call, Ambulance Dispatch, or General Medical Alert.", "step_default.png"),
                    ("03", "Control Room Alert Dispatched", "The system immediately alerts the 24/7 society control room with resident unit details and emergency contact numbers.", "step_default.png"),
                    ("04", "First Responder Dispatched", "The focal emergency coordinator coordinates and dispatches the ambulance and on-site paramedics directly to the residence.", "step_default.png"),
                ],
                "benefits": [
                    ("Under 5-Second Alerting", "One-touch triggering ensures instant response with zero dial delays.", "fa-solid fa-heart-pulse"),
                    ("Precise Location Mapping", "Responders receive unit numbers, floor levels, and fastest gate entry instructions.", "fa-solid fa-map-location-dot"),
                    ("Family Notifications", "Registered emergency contacts are automatically notified during incidents.", "fa-solid fa-users"),
                ]
            },
            {
                "title": "SOS Emergency (Panic Button)",
                "slug": "sos-emergency",
                "tagline": "One-Touch Neighborhood Panic Button",
                "short_description": "Ensure quick response mechanisms with an SOS panic button module that notifies on-duty security guards, command center, and family members in under 5 seconds.",
                "illustration_image": "65c4e18d0e066800487556.gif",
                "icon_svg": "icon-service-item-4.svg",
                "flow_heading": "SOS Panic Alert Sequence",
                "flow_subheading": "Instant security deployment when you need urgent help.",
                "body": "<p>The SOS Emergency feature is an indispensable safety net for families, senior citizens, and children. When triggered, it broadcasts high-priority alarms to the entire security apparatus.</p>",
                "steps": [
                    ("01", "Locate SOS Button", "Open the app to find the prominent 'SOS Emergency Alert' button available on the main navigation.", "step_default.png"),
                    ("02", "Select Emergency Category", "Tap to choose between Security Intrusion, Fire Alert, Medical Incident, or Physical Threat.", "step_default.png"),
                    ("03", "Instant 5-Second Broadcast", "The system transmits high-priority sound and push alerts to gate security, mobile patrol units, and central control room.", "step_default.png"),
                    ("04", "Immediate Security Response", "On-duty security guards immediately arrive at the resident's premises to provide assistance and neutralize threats.", "step_default.png"),
                ],
                "benefits": [
                    ("Simultaneous Alerting", "Alerts gate security, mobile guards, and family members simultaneously.", "fa-solid fa-triangle-exclamation"),
                    ("Accidental Trigger Prevention", "3-second cancellation countdown prevents false alarms.", "fa-solid fa-hand-holding-hand"),
                    ("24/7 Command Center Link", "Direct connection to the society security monitoring center.", "fa-solid fa-walkie-talkie"),
                ]
            },
            {
                "title": "Tenant Management",
                "slug": "tenant-management",
                "tagline": "End-to-End Tenant & Lease Administration",
                "short_description": "Members can register and update details about their tenants or employees, manage digital lease agreements, handle online rent payments, and conduct smart property inspections.",
                "illustration_image": "65fad1c21ee2e517817483.jpg",
                "icon_svg": "icon-service-item-5.svg",
                "flow_heading": "Tenant Lifecycle Management Flow",
                "flow_subheading": "Streamlined onboarding, contract storage, and rent collection.",
                "body": "<p>Tenant Management provides property owners and society administrations with total transparency over residential occupancy, legal agreements, and rental disbursements.</p>",
                "steps": [
                    ("01", "Register Tenant Profile", "Navigate to the Tenant section and register new tenants with CNIC details, contact numbers, and family info.", "step_default.png"),
                    ("02", "Upload Digital Lease Agreements", "Store signed lease contracts in an encrypted, centralized repository accessible anytime.", "step_default.png"),
                    ("03", "Online Rental Invoicing", "Tenants receive automated notifications and reminders for rental dues with integrated payment links.", "step_default.png"),
                    ("04", "Smart Move-In / Move-Out Inspection", "Conduct property inspections with photo evidence and digital checklists before lease handover.", "step_default.png"),
                    ("05", "Occupancy Insights & Reports", "Admins and landlords access comprehensive occupancy analytics, payment history, and lease renewals.", "step_default.png"),
                ],
                "benefits": [
                    ("100% Digital Records", "Eliminates lost paperwork with cloud-stored lease agreements and ID documents.", "fa-solid fa-file-contract"),
                    ("Automated Rent Reminders", "Improves on-time rental payments with scheduled notifications.", "fa-solid fa-money-bill-wave"),
                    ("Smart Inspections", "Document property condition before move-in to avoid security deposit disputes.", "fa-solid fa-list-check"),
                ]
            },
            {
                "title": "Resource Management",
                "slug": "resource-task-worker-management",
                "tagline": "Field Worker Coordination & Task Allocation",
                "short_description": "Handy tool for field workers and supervisors, making task execution organized with digital attendance, GPS location tracking, task assignments, and performance monitoring.",
                "illustration_image": "65fad1df7e0f3612819476.jpg",
                "icon_svg": "icon-service-item-6.svg",
                "flow_heading": "Field Worker Operations Flow",
                "flow_subheading": "Organize, assign, and track maintenance operations in real-time.",
                "body": "<p>The Resource App is an innovative companion tool for Complaint Management that tracks field workers, attendance, task execution times, and resident satisfaction ratings.</p>",
                "steps": [
                    ("01", "Worker Digital Attendance", "Field technicians log in and mark daily check-in / check-out with GPS-verified location tags.", "step_default.png"),
                    ("02", "Task Allocation", "Supervisors allocate repair and maintenance tasks directly to available technicians with priority tags.", "step_default.png"),
                    ("03", "Task Execution & Photo Proof", "Workers view job locations, navigate, complete work, and upload before/after photos.", "step_default.png"),
                    ("04", "Team Supervision & Notifications", "Supervisors track live task status, work completion times, and overall workforce productivity.", "step_default.png"),
                ],
                "benefits": [
                    ("Geo-Fenced Attendance", "Verify that staff are on-site during their scheduled duty hours.", "fa-solid fa-location-crosshairs"),
                    ("Automated Job Routing", "Assign tasks to the nearest available technician for quick response.", "fa-solid fa-diagram-project"),
                    ("Photo Proof of Work", "Ensure work quality with mandatory before and after completion photos.", "fa-solid fa-image"),
                ]
            },
            {
                "title": "Servant Management",
                "slug": "servant-management",
                "tagline": "Domestic Staff Verification & Gate Alerts",
                "short_description": "Get notified the moment your staff enter or leave the society premises. Seamless registration, police verification checks, and digital ID badges for all domestic helpers.",
                "illustration_image": "65fad206df901224138623.jpg",
                "icon_svg": "icon-service-item-1.svg",
                "flow_heading": "Staff Registration & Gate Entry Flow",
                "flow_subheading": "Protecting families with verified domestic staff monitoring.",
                "body": "<p>Servant Management ensures that maids, cooks, drivers, and gardeners working inside the society are thoroughly verified and trackable across community gates.</p>",
                "steps": [
                    ("01", "Register Staff Profile", "Homeowners enter domestic staff details, photograph, CNIC/ID, and assigned home unit.", "step_default.png"),
                    ("02", "Specify Job Duties", "Specify nature of work (e.g. Housekeeping, Driver, Cook, Gardener) and working hours.", "step_default.png"),
                    ("03", "Administration Verification", "Society security team verifies documents and issues an official digital society verification pass.", "step_default.png"),
                    ("04", "Gate Entry Scan & Instant Alert", "Staff scan their badge at the gate, and the resident receives an instant push notification of their arrival.", "step_default.png"),
                ],
                "benefits": [
                    ("Verified Domestic Staff", "Background checks and digital badges ensure only authorized personnel enter.", "fa-solid fa-id-badge"),
                    ("Instant Entry/Exit Alerts", "Know exactly when your staff arrives and departs in real time.", "fa-solid fa-door-open"),
                    ("Society-wide Blacklisting", "Discharged or suspicious staff cannot enter other units undetected.", "fa-solid fa-ban"),
                ]
            },
            {
                "title": "Visitor Management",
                "slug": "visitor-management",
                "tagline": "Digital Gate Pass & Guest Tracking",
                "short_description": "Digital tracking of entry and exit times to keep your society safe. Pre-approve visitors, generate QR passes, and eliminate paper register books at security gates.",
                "illustration_image": "65fad22a13d50833181221.jpg",
                "icon_svg": "icon-service-item-2.svg",
                "flow_heading": "Smart Visitor Entry Workflow",
                "flow_subheading": "Fast, touchless visitor verification for enhanced security.",
                "body": "<p>Visitor Management modernizes gate security by replacing slow, messy manual logbooks with instant digital passes, vehicle number logging, and pre-authorized visitor approvals.</p>",
                "steps": [
                    ("01", "Pre-Register Guest", "Residents generate an invite with guest name, vehicle number, and single-use QR pass via the app.", "step_default.png"),
                    ("02", "Gate Scan & Verification", "Security guards scan the visitor's QR code or input CNIC at the tablet checkpoint.", "step_default.png"),
                    ("03", "Resident Arrival Notification", "Resident receives an instant push notification with visitor entry timestamp and photo.", "step_default.png"),
                    ("04", "Exit Logging & Overstay Tracking", "System logs departure time and flags vehicles that remain parked beyond permitted durations.", "step_default.png"),
                ],
                "benefits": [
                    ("Zero Gate Congestion", "Pre-approved QR passes reduce gate check-in time to under 10 seconds.", "fa-solid fa-qrcode"),
                    ("Complete Digital Log", "Searchable digital records of all visitors, delivery riders, and cab entries.", "fa-solid fa-book-open"),
                    ("Delivery Rider Verification", "Specific short-term access codes for courier and food delivery services.", "fa-solid fa-motorcycle"),
                ]
            },
            {
                "title": "Pet Registration",
                "slug": "pet-registration",
                "tagline": "Community Pet Health & Licensing",
                "short_description": "User-friendly feature allows effortless registration, pet licensing, rabies vaccination tracking, and centralized health records for a safe, pet-friendly community.",
                "illustration_image": "65fad1e773458115149714.jpg",
                "icon_svg": "icon-service-item-3.svg",
                "flow_heading": "Pet Registration & Licensing Flow",
                "flow_subheading": "Promoting responsible pet ownership and community safety.",
                "body": "<p>The Pet Registration module helps housing communities maintain up-to-date health records, vaccination compliance, and rapid identification for lost pets.</p>",
                "steps": [
                    ("01", "Enter Pet Profile", "Upload pet photograph, breed, name, age, and microchip or collar identification details.", "step_default.png"),
                    ("02", "Upload Vaccination Records", "Attach rabies and vaccination certificates signed by certified veterinary doctors.", "step_default.png"),
                    ("03", "Administration Review", "Society team reviews health records and approves the registration.", "step_default.png"),
                    ("04", "Digital Pet License & Tag", "System issues a digital pet license and official society identification tag.", "step_default.png"),
                ],
                "benefits": [
                    ("Vaccination Compliance", "Automatic reminders for annual rabies and immunization renewals.", "fa-solid fa-syringe"),
                    ("Lost Pet Recovery", "Community-wide alerts and microchip records assist in fast lost pet recovery.", "fa-solid fa-paw"),
                    ("Transparent Community Rules", "Clear pet guidelines maintain harmony among pet owners and neighbors.", "fa-solid fa-shield-cat"),
                ]
            },
            {
                "title": "News & Announcements",
                "slug": "news-announcements",
                "tagline": "Centralized Community Broadcasting Hub",
                "short_description": "Your own digital community wall to get important society notifications, water/power supply updates, election results, and event announcements instantly.",
                "illustration_image": "65fad1d70ed38942698714.jpg",
                "icon_svg": "icon-service-item-4.svg",
                "flow_heading": "Broadcast & Notification Sequence",
                "flow_subheading": "Direct communication channel between management and residents.",
                "body": "<p>News & Announcements replaces paper noticeboards with rich digital circulars, multi-channel push notifications, and interactive event calendars.</p>",
                "steps": [
                    ("01", "Admin Publishes Announcement", "Management creates categorized notices with attachments, dates, and target resident groups.", "step_default.png"),
                    ("02", "Instant Push & SMS Broadcast", "High-priority alerts delivered to all residents' smartphones in seconds.", "step_default.png"),
                    ("03", "View on Community Wall", "Residents view full flyers, documents, and updates in their personal app feed.", "step_default.png"),
                    ("04", "Event RSVP & Calendar Integration", "Residents RSVP for community events and sync them with their personal calendars.", "step_default.png"),
                ],
                "benefits": [
                    ("100% Message Delivery", "Multi-channel notifications guarantee critical circulars reach every resident.", "fa-solid fa-bullhorn"),
                    ("Categorized Circulars", "Filter between emergency notices, maintenance schedules, and social events.", "fa-solid fa-tags"),
                    ("Eco-Friendly & Cost Effective", "Save thousands on paper circulars and manual door-to-door distribution.", "fa-solid fa-leaf"),
                ]
            },
            {
                "title": "Community Center",
                "slug": "community-center",
                "tagline": "Mosque Timings, Halls & Facility Bookings",
                "short_description": "Facilitate the management of various community aspects like daily mosque prayer schedules, Eid timings, clubhouse booking, sports facilities, and event venues.",
                "illustration_image": "65fad1cd2018b836425182.jpg",
                "icon_svg": "icon-service-item-5.svg",
                "flow_heading": "Amenity Booking & Schedule Flow",
                "flow_subheading": "Easy scheduling for shared community spaces and prayer times.",
                "body": "<p>The Community Center module coordinates shared society resources, banquet halls, recreational facilities, and accurate daily prayer schedules.</p>",
                "steps": [
                    ("01", "Mosque Prayer Timings", "Access updated daily Namaz timings, Jummah schedules, and Eid venues configured by the society.", "step_default.png"),
                    ("02", "Browse Available Amenities", "Check live calendar availability for event halls, tennis courts, barbecue areas, and guest rooms.", "step_default.png"),
                    ("03", "Reserve & Pay Deposit Online", "Submit booking requests and pay reservation fees seamlessly through the e-payment module.", "step_default.png"),
                    ("04", "Approval & Gate Access", "Receive official booking confirmation and automated guest gate entry passes for private functions.", "step_default.png"),
                ],
                "benefits": [
                    ("Real-Time Prayer Schedules", "Accurate, society-verified prayer and religious event timings at your fingertips.", "fa-solid fa-mosque"),
                    ("Conflict-Free Booking", "Live availability calendar eliminates double-booking of shared spaces.", "fa-solid fa-calendar-check"),
                    ("Online Security Deposits", "Automated deposit collection and refund handling.", "fa-solid fa-receipt"),
                ]
            },
            {
                "title": "Data-Driven Insights",
                "slug": "data-driven-insights",
                "tagline": "Intelligent Analytics & Executive Dashboards",
                "short_description": "Access comprehensive analytics to make informed decisions. Track complaint turnaround SLAs, revenue collection ratios, security incidents, and operational bottlenecks.",
                "illustration_image": "service-img.png",
                "icon_svg": "icon-service-item-6.svg",
                "flow_heading": "Analytics & Intelligence Flow",
                "flow_subheading": "Actionable business intelligence for managing committees.",
                "body": "<p>Data-Driven Insights empowers society executive boards with real-time KPI dashboards, financial health metrics, and workforce productivity reports.</p>",
                "steps": [
                    ("01", "Executive KPI Dashboard", "View top-level metrics on collection percentages, open vs resolved tickets, and gate traffic.", "step_default.png"),
                    ("02", "Financial & Dues Analytics", "Analyze revenue streams, defaulter trends, and automated cash flow projections.", "step_default.png"),
                    ("03", "Maintenance SLA Tracking", "Evaluate technician response times, repeat complaints, and department performance.", "step_default.png"),
                    ("04", "Export Board Reports", "Generate beautiful PDF and Excel reports for Annual General Meetings and audits.", "step_default.png"),
                ],
                "benefits": [
                    ("Real-Time Dashboards", "Monitor key operational parameters from any device 24/7.", "fa-solid fa-chart-line"),
                    ("SLA Accountability", "Identify and resolve maintenance bottlenecks with precise data.", "fa-solid fa-chart-pie"),
                    ("Transparent Auditing", "Provide verified financial and operational reports to residents and auditors.", "fa-solid fa-file-excel"),
                ]
            },
        ]

        for feat_data in detailed_features_catalog:
            detail_page = FeatureDetailPage(
                title=feat_data["title"],
                slug=feat_data["slug"],
                tagline=feat_data["tagline"],
                short_description=feat_data["short_description"],
                illustration_image=feat_data["illustration_image"],
                icon_svg=feat_data["icon_svg"],
                flow_heading=feat_data["flow_heading"],
                flow_subheading=feat_data["flow_subheading"],
                body=feat_data["body"],
                cta_title=f"Interested in {feat_data['title']}?",
                cta_description="Contact our team to schedule a custom demonstration for your society committee.",
            )
            features_index.add_child(instance=detail_page)

            # Add flow steps
            for step_num, step_title, step_desc, step_img in feat_data["steps"]:
                FeatureFlowStep.objects.create(
                    page=detail_page,
                    step_number=step_num,
                    title=step_title,
                    description=step_desc,
                    step_image=step_img,
                )

            # Add benefits
            for ben_title, ben_desc, icon_cls in feat_data["benefits"]:
                FeatureBenefitItem.objects.create(
                    page=detail_page,
                    title=ben_title,
                    description=ben_desc,
                    icon_class=icon_cls,
                )

            self.stdout.write(f'  ✓ Created Feature Detail: {feat_data["title"]} with {len(feat_data["steps"])} steps')

        self.stdout.write(self.style.SUCCESS('✓ All 12 Features & Flow steps created'))

        # ========================================
        # 3. CREATE ABOUT PAGE
        # ========================================
        about_page = AboutPage(
            title="About Us",
            slug="about",
            about_subtitle="About Resident E-Services",
            about_title="Your #1 Premier Partner for Society Management.",
            about_description="Established in 2016, our property management system, Resident Eservices, embodies years of expertise in the dynamic landscape of real estate. Evolving with the industry, our comprehensive solution integrates complaint management, resource coordination, digital bill processing, and safety management.",
            about_customer_percentage=70,
            mission_title="Our Mission",
            mission_description="Resident eServices stands out as the ultimate solution, offering societies and building owners a tailored platform to meet their diverse needs.",
            vision_title="Our Vision",
            vision_description="Embrace advanced technology, optimize your operations, and stand out in the digital era with Resident eServices.",
            why_subtitle="why work with us",
            why_title="Why Choose Resident eServices for Your Community",
            why_description="Partner with a company dedicated to excellence in community management, ensuring each project is handled with precision and care.",
            counter1_value=98, counter1_suffix="%", counter1_label="successful client",
            counter2_value=1500, counter2_suffix="+", counter2_label="solutions delivered",
            counter3_value=12, counter3_suffix="+", counter3_label="years of experience",
        )
        home_page.add_child(instance=about_page)

        about_facilities = [
            ("Improve Communication", "icon-about-facility-1.svg"),
            ("Digital Payments", "icon-about-facility-2.svg"),
            ("Safety Management", "icon-about-facility-3.svg"),
            ("Community Engagement", "icon-about-facility-4.svg"),
            ("Tenant Management", "icon-about-facility-5.svg"),
            ("Resource Coordination", "icon-about-facility-6.svg"),
        ]
        for i, (title, icon) in enumerate(about_facilities):
            AboutFacilityItem.objects.create(page=about_page, sort_order=i, title=title, icon_svg=icon)

        about_benefits = ["Enhanced Efficiency", "Improved Transparency", "User-Friendly Interface", "Customizable Solutions"]
        for i, title in enumerate(about_benefits):
            AboutBenefitItem.objects.create(page=about_page, sort_order=i, title=title)

        for i, (name, content, rating) in enumerate(testimonials):
            AboutTestimonialItem.objects.create(page=about_page, sort_order=i, author_name=name, content=content, rating=rating)

        self.stdout.write(self.style.SUCCESS('✓ About page created'))

        # ========================================
        # 4. CREATE CONTACT PAGE
        # ========================================
        contact_page = ContactPage(
            title="Contact Us",
            slug="contact",
            section_subtitle="contact details",
            section_title="Happy to answer all your questions",
            location_title="our location:",
            location_address="Islamabad, Pakistan",
            email_title="emails:",
            email_primary="info@residenteservices.com",
            phone_title="phones:",
            form_subtitle="Contact now",
            form_title="Get in touch with us",
        )
        home_page.add_child(instance=contact_page)
        self.stdout.write(self.style.SUCCESS('✓ Contact page created'))

        # ========================================
        # 5. CREATE FAQ PAGE
        # ========================================
        faq_page = FAQPage(
            title="FAQs",
            slug="faqs",
            subtitle="Frequently Asked Questions",
            sidebar_address="Islamabad, Pakistan",
            sidebar_email="info@residenteservices.com",
        )
        home_page.add_child(instance=faq_page)

        faq_items = [
            ("General Information", "general-information", "What is Resident eServices?", "Resident eServices is an all-in-one SaaS platform designed to streamline society and building management operations. It integrates complaint management, e-payments, visitor tracking, medical services, and more into a single digital solution."),
            ("General Information", "general-information", "Who can use Resident eServices?", "Our platform is designed for housing societies, building management companies, property administrators, and community associations of all sizes."),
            ("General Information", "general-information", "How do I get a quote for my society?", "Simply visit our Contact page or email us at info@residenteservices.com. Our team will assess your needs and provide a tailored quote."),
            ("General Information", "general-information", "Is Resident eServices available in my city?", "Yes, Resident eServices is a cloud-based platform accessible from anywhere. We currently serve communities across Pakistan and internationally."),
            ("General Information", "general-information", "What makes Resident eServices different from other platforms?", "We offer a comprehensive, customizable solution with 12+ features, backed by 12+ years of industry experience and dedicated 24/7 support."),
            ("Platform Setup", "platform-setup", "How long does the setup process take?", "Our typical onboarding takes 1-2 weeks depending on the size of your society and the features you need. Our team handles the complete setup process."),
            ("Platform Setup", "platform-setup", "Do we need special hardware or software?", "No special hardware is required. Resident eServices is fully cloud-based and works on any device with an internet connection through a web browser or our mobile app."),
            ("Platform Setup", "platform-setup", "Can we import existing resident data?", "Yes, we support bulk data import from Excel sheets and other formats. Our team will assist you with data migration during the onboarding process."),
            ("Platform Setup", "platform-setup", "Is training provided for administrators?", "Absolutely! We provide comprehensive training for all administrators and key staff members, along with detailed documentation and video tutorials."),
            ("Platform Setup", "platform-setup", "Can the platform be customized for our specific needs?", "Yes, our platform is highly customizable. We tailor modules, workflows, and interfaces to match your society's unique requirements."),
            ("Account & Billing", "account-billing", "What are the pricing plans?", "We offer flexible pricing plans based on the number of units and features needed. Contact us for a detailed pricing breakdown tailored to your community."),
            ("Account & Billing", "account-billing", "Is there a free trial available?", "Yes, we offer a demo and trial period so you can experience the platform before committing. Contact us to schedule your demo."),
            ("Account & Billing", "account-billing", "How secure are the payment processes?", "All transactions are processed through bank-grade encrypted payment gateways, ensuring complete security for all financial operations."),
            ("Account & Billing", "account-billing", "Can residents pay their dues online?", "Yes, residents can make all payments including maintenance fees, utility bills, and other charges directly through the platform using multiple payment methods."),
            ("Account & Billing", "account-billing", "Are there any setup fees?", "Setup fees vary based on the package and customization requirements. Contact our sales team for detailed pricing information."),
            ("Features & Services", "features-services", "What features are included in the platform?", "Our platform includes Complaint Management, E-Payments, Medical Services, SOS Emergency, Tenant Management, Visitor Management, Servant Management, Pet Registration, News & Announcements, Community Center, Resource Management, and Data-Driven Insights."),
            ("Features & Services", "features-services", "How does the complaint management system work?", "Residents can easily lodge complaints through the app or web portal. Each complaint is tracked with a unique ticket number and routed to the appropriate department for resolution."),
            ("Features & Services", "features-services", "What is the SOS Emergency feature?", "The SOS Emergency feature provides a panic button that residents can use in emergencies. It instantly alerts security and management, ensuring rapid response to critical situations."),
            ("Features & Services", "features-services", "Can we track visitors digitally?", "Yes, our Visitor Management module provides digital check-in/out, pre-approval for expected visitors, and real-time notifications to residents when their guests arrive."),
            ("Features & Services", "features-services", "Does the platform support community communication?", "Absolutely! Our News & Announcements and Digital Communication Hub features enable management to broadcast important notices, updates, and events to all residents instantly."),
            ("Technical Support", "technical-support", "What kind of support is available?", "We offer 24/7 technical support via email, phone, and live chat. Our dedicated support team is always ready to assist you with any issues."),
            ("Technical Support", "technical-support", "Is the platform available on mobile devices?", "Yes, Resident eServices has a dedicated mobile app available for both iOS and Android devices, providing full functionality on the go."),
            ("Technical Support", "technical-support", "How often is the platform updated?", "We regularly release updates with new features, improvements, and security patches. All updates are automatically applied with zero downtime."),
            ("Technical Support", "technical-support", "Is my data safe and secure?", "We employ industry-leading security measures including SSL encryption, regular backups, and secure cloud hosting to protect all your data."),
            ("Technical Support", "technical-support", "What if we encounter issues after setup?", "Our support team is available 24/7 to resolve any issues. We also provide a comprehensive knowledge base and video tutorials for self-help."),
        ]
        for i, (cat, cat_slug, question, answer) in enumerate(faq_items):
            FAQItem.objects.create(
                page=faq_page, sort_order=i,
                category=cat, category_slug=cat_slug,
                question=question, answer=answer
            )
        self.stdout.write(self.style.SUCCESS('✓ FAQ page created with 25 items'))

        # ========================================
        # 6. CREATE PARTNER PAGE
        # ========================================
        partner_page = PartnerPage(
            title="Partners",
            slug="partner",
            hero_title="Our Partners & Collaborations",
            hero_subtitle="Building stronger communities through strategic partnerships and innovative collaborations.",
            stat1_value="50+", stat1_label="Active Partners",
            stat2_value="100+", stat2_label="Projects Completed",
            stat3_value="25+", stat3_label="Cities Covered",
            stat4_value="99%", stat4_label="Satisfaction Rate",
            section_title="Our Trusted Partners",
            section_description="We collaborate with industry leaders to deliver comprehensive community management solutions.",
            cta_title="Become a Partner",
            cta_description="Join our growing network of partners and help transform community management together.",
        )
        home_page.add_child(instance=partner_page)

        partners = [
            ("Full Stack Zone (Pvt) Ltd", "Technology Partner", "Full Stack Zone is a leading software development company specializing in web and mobile applications. As the parent company of Resident eServices, they provide the technological backbone for all our solutions.", "Islamabad, Pakistan", "2016", "https://fullstackzone.com"),
            ("Smart Security Solutions", "Security Partner", "Providing cutting-edge security systems and integration services for residential communities. Their expertise enhances our visitor management and SOS emergency features.", "Lahore, Pakistan", "2018", ""),
            ("DigiPay Systems", "Payment Gateway Partner", "A leading fintech company providing secure and reliable digital payment solutions. They power our e-payment integration, enabling seamless financial transactions for societies.", "Karachi, Pakistan", "2019", ""),
        ]
        for i, (name, category, desc, location, established, url) in enumerate(partners):
            PartnerItem.objects.create(
                page=partner_page, sort_order=i,
                name=name, category=category, description=desc,
                location=location, established=established, website_url=url
            )
        self.stdout.write(self.style.SUCCESS('✓ Partner page created'))

        # ========================================
        # 7. CREATE BLOG INDEX & POSTS
        # ========================================
        blog_index = BlogIndexPage(
            title="Blog",
            slug="blog",
            intro="Stay informed with professional advice, design trends, and practical solutions for enhancing community living.",
        )
        home_page.add_child(instance=blog_index)

        blog_posts = [
            ("The Future of Smart Community Management", "2026-01-15", "Discover how technology is transforming the way communities are managed and how smart solutions are enhancing resident experiences.", "The landscape of community management is rapidly evolving with technological advancements. From AI-powered complaint resolution to IoT-based security systems, smart communities are becoming the norm rather than the exception. Resident eServices is at the forefront of this transformation, offering comprehensive digital solutions that streamline every aspect of community living."),
            ("5 Benefits of Digital Payment Integration in Housing Societies", "2026-02-20", "Learn how digital payment solutions are revolutionizing financial management in housing societies.", "Digital payment integration has become essential for modern housing societies. Here are five key benefits: 1) Convenience - Residents can pay from anywhere, 2) Transparency - Every transaction is recorded and trackable, 3) Speed - Instant payment processing, 4) Security - Bank-grade encryption protects all transactions, 5) Analytics - Management can track payment patterns and improve cash flow management."),
            ("How Visitor Management Systems Enhance Community Safety", "2026-03-10", "Explore the critical role of digital visitor management in maintaining residential community security.", "Safety is a top priority for any residential community. Digital visitor management systems provide a comprehensive solution by tracking entry and exit times, requiring pre-approval for visitors, sending real-time notifications to residents, and maintaining complete audit trails. These systems have been shown to reduce unauthorized entry incidents by up to 90%."),
        ]
        for title, date_str, intro, body in blog_posts:
            year, month, day = map(int, date_str.split('-'))
            post = BlogPage(
                title=title,
                slug=title.lower().replace(' ', '-')[:50],
                date=date(year, month, day),
                intro=intro,
                body=f"<p>{body}</p>",
                author="Resident eServices Team",
            )
            blog_index.add_child(instance=post)
        self.stdout.write(self.style.SUCCESS('✓ Blog page created with 3 posts'))

        # ========================================
        # 8. UPDATE SITE CONFIGURATION
        # ========================================
        site = Site.objects.filter(is_default_site=True).first()
        if not site:
            site = Site.objects.create(
                hostname="localhost",
                port=8000,
                root_page=home_page,
                is_default_site=True,
                site_name="Resident E-Services"
            )
        else:
            site.root_page = home_page
            site.site_name = "Resident E-Services"
            site.save()
        self.stdout.write(self.style.SUCCESS('✓ Site configuration updated'))

        self.stdout.write(self.style.SUCCESS('\n🎉 Comprehensive Data population complete! All 12 feature detail pages and illustrations created.'))
