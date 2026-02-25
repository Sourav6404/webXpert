"""
dataset.py -- Multi-label training data for page suggestion ML model.
Each entry: (prompt_string, [list_of_page_labels])

Page label vocabulary (25 labels):
  home, about, contact, products, cart, checkout, auth, dashboard,
  blog, portfolio, gallery, pricing, faq, team, services, booking,
  profile, admin, search, reviews,
  appointments, payments, reports, calendar, notifications
"""

TRAINING_DATA = [
    # =========================================================================
    # PERSONAL ASSISTANT / MANAGEMENT SYSTEMS  (NEW - the weak area)
    # =========================================================================
    ("I need a personal assistant app that manages my fees and appointments",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "calendar", "notifications"]),
    ("Personal assistant to manage my schedule, fees, and client appointments",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "admin", "profile"]),
    ("Build a personal management system to track appointments and collect fees",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "reports"]),
    ("App to manage patient appointments and billing fees in a clinic",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "reports", "profile"]),
    ("System to handle appointment booking, payment collection, and reminders",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "notifications"]),
    ("Personal scheduler app for managing client meetings and invoice payments",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "reports", "profile"]),
    ("Build a tutor management app with session booking and fee collection",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "calendar", "reports"]),
    ("Freelancer management tool for tracking client appointments and outstanding fees",
     ["home", "auth", "dashboard", "appointments", "payments", "reports", "profile", "calendar"]),
    ("Doctor office management system for appointments and patient billing",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "reports", "profile"]),
    ("Consultant assistant app: manage meeting schedule and charge clients",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "reports"]),
    ("Lawyer practice management: client appointments, billing, case records",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "reports", "profile"]),

    # Fee / Payment management focus
    ("Fee management system for a school — collect tuition, track payments",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "notifications"]),
    ("Online fee collection portal for a coaching institute",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "profile"]),
    ("Payment tracking app for services rendered with invoice generation",
     ["home", "auth", "dashboard", "payments", "reports", "profile"]),
    ("Fee reminder and payment portal for gym membership dues",
     ["home", "auth", "dashboard", "payments", "admin", "notifications", "calendar"]),
    ("Platform to manage student fees, generate receipts, and send due reminders",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "notifications"]),
    ("Accounts receivable tracker: who owes me, how much, payment history",
     ["home", "auth", "dashboard", "payments", "reports", "admin"]),
    ("Billing and fee management system for a dental clinic",
     ["home", "auth", "dashboard", "appointments", "payments", "admin", "reports"]),

    # Appointment management focus
    ("Appointment scheduling system for a beauty salon",
     ["home", "auth", "dashboard", "appointments", "booking", "calendar", "notifications", "admin"]),
    ("Manage my therapy sessions and appointment calendar",
     ["home", "auth", "dashboard", "appointments", "calendar", "notifications", "profile"]),
    ("Online appointment booking with automated reminders for a physiotherapy clinic",
     ["home", "auth", "dashboard", "appointments", "booking", "calendar", "notifications"]),
    ("Appointment management portal for a dental office",
     ["home", "auth", "dashboard", "appointments", "booking", "calendar", "admin", "notifications"]),
    ("Patient appointment system with doctor availability and slot booking",
     ["home", "auth", "dashboard", "appointments", "booking", "calendar", "admin", "team"]),
    ("Online appointment booking with fee payment before confirming slot",
     ["home", "auth", "dashboard", "appointments", "payments", "booking", "calendar"]),
    ("Schedule and appointment tracker for a private tutor",
     ["home", "auth", "dashboard", "appointments", "calendar", "payments", "profile"]),

    # Admin + Reports focus
    ("Admin panel to manage users, view reports, and control content",
     ["home", "auth", "admin", "dashboard", "reports", "profile"]),
    ("Management system with admin dashboard and detailed analytics reports",
     ["home", "auth", "admin", "dashboard", "reports", "notifications"]),
    ("Build an admin portal where I can see all bookings, payments, and user activity",
     ["home", "auth", "admin", "dashboard", "reports", "payments", "appointments", "notifications"]),
    ("School administration panel for managing students, fees, and attendance reports",
     ["home", "auth", "admin", "dashboard", "payments", "reports", "notifications"]),
    ("Hospital admin system: manage doctors, patients, appointments, and billing",
     ["home", "auth", "admin", "dashboard", "appointments", "payments", "reports", "team", "profile"]),
    ("Business management portal with revenue reports and expense tracking",
     ["home", "auth", "admin", "dashboard", "payments", "reports", "notifications"]),

    # Calendar-focused
    ("Calendar app to schedule meetings, set reminders, and track deadlines",
     ["home", "auth", "dashboard", "calendar", "notifications", "profile"]),
    ("Team calendar with event scheduling and notification reminders",
     ["home", "auth", "dashboard", "calendar", "notifications", "team"]),
    ("Shared calendar platform for managing appointments across a medical team",
     ["home", "auth", "dashboard", "calendar", "appointments", "admin", "team"]),
    ("Event calendar with booking, RSVP, and payment processing",
     ["home", "auth", "dashboard", "calendar", "appointments", "payments", "booking"]),

    # Notification-focused
    ("Notification system for appointment reminders, fee dues, and alerts",
     ["home", "auth", "dashboard", "notifications", "appointments", "payments"]),
    ("App with push notifications for upcoming appointments and pending payments",
     ["home", "auth", "dashboard", "notifications", "appointments", "payments", "calendar"]),

    # Reports / Analytics focus
    ("Business reporting tool with charts, income reports, and client summaries",
     ["home", "auth", "dashboard", "reports", "admin", "profile"]),
    ("Generate monthly financial reports and track outstanding payments",
     ["home", "auth", "dashboard", "payments", "reports", "admin"]),
    ("Analytics and reporting dashboard for a service business",
     ["home", "auth", "dashboard", "reports", "admin", "notifications"]),

    # =========================================================================
    # E-COMMERCE
    # =========================================================================
    ("Build an online store to sell clothing and accessories",
     ["home", "products", "cart", "checkout", "payments", "auth", "search", "about", "contact"]),
    ("Create an e-commerce website for electronics with product listings",
     ["home", "products", "cart", "checkout", "payments", "auth", "search", "reviews"]),
    ("I need a shopping website with payment integration and user accounts",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Online marketplace for handmade goods with seller profiles",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "reviews", "search"]),
    ("Fashion e-commerce store with wishlist and reviews",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "reviews", "search"]),
    ("Build a grocery delivery platform with cart and checkout",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Digital downloads store for fonts, templates, and design assets",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile"]),
    ("Online bookstore with reading lists and reviews",
     ["home", "products", "cart", "checkout", "payments", "auth", "reviews", "search", "profile"]),
    ("Furniture e-commerce site with 3D room preview",
     ["home", "products", "cart", "checkout", "payments", "auth", "reviews", "gallery"]),
    ("Pet supplies online shop with subscription boxes",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "reviews"]),
    ("Sneaker resale marketplace with bid and buy features",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search", "reviews"]),
    ("B2B wholesale platform for business customers",
     ["home", "products", "cart", "checkout", "payments", "auth", "dashboard", "pricing", "contact"]),
    ("Subscription box service for monthly product curations",
     ["home", "products", "pricing", "checkout", "payments", "auth", "profile", "about"]),
    ("Online pharmacy with prescription upload and medicine catalog",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Luxury jewelry store with custom order requests",
     ["home", "products", "gallery", "cart", "checkout", "payments", "auth", "contact", "about"]),
    ("Sports equipment e-commerce with team bulk orders",
     ["home", "products", "cart", "checkout", "payments", "auth", "team", "contact"]),
    ("Wine and spirits online shop with age verification",
     ["home", "products", "cart", "checkout", "payments", "auth", "reviews", "blog"]),
    ("Organic food marketplace connecting farmers to consumers",
     ["home", "products", "cart", "checkout", "payments", "auth", "about", "blog", "search"]),
    ("E-commerce store with secure payment gateway and order tracking",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Buy and sell platform with online checkout and payment processing",
     ["home", "products", "cart", "checkout", "payments", "auth", "search", "reviews"]),
    ("Online shop with Stripe/PayPal payment integration",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile"]),

    # =========================================================================
    # PORTFOLIO
    # =========================================================================
    ("Create a personal portfolio website to showcase my work",
     ["home", "portfolio", "about", "contact"]),
    ("Portfolio site for a freelance graphic designer",
     ["home", "portfolio", "gallery", "about", "contact"]),
    ("Photography portfolio with galleries and client booking",
     ["home", "gallery", "portfolio", "booking", "about", "contact"]),
    ("Developer portfolio with projects and GitHub links",
     ["home", "portfolio", "about", "contact", "blog"]),
    ("Artist portfolio to display paintings and digital art",
     ["home", "gallery", "portfolio", "about", "contact"]),
    ("UX designer portfolio with case studies",
     ["home", "portfolio", "about", "contact"]),
    ("Filmmaker portfolio with video reels and project breakdowns",
     ["home", "portfolio", "gallery", "about", "contact"]),
    ("Architect portfolio with project renders and floor plans",
     ["home", "portfolio", "gallery", "about", "contact", "services"]),
    ("Music producer portfolio with track samples and credits",
     ["home", "portfolio", "about", "contact", "services"]),
    ("Interior designer portfolio with before and after gallery",
     ["home", "gallery", "portfolio", "about", "contact", "services"]),

    # =========================================================================
    # BLOG / CONTENT
    # =========================================================================
    ("Create a personal blog for travel stories and tips",
     ["home", "blog", "about", "contact", "gallery"]),
    ("Tech blog with tutorials and news articles",
     ["home", "blog", "about", "contact", "search"]),
    ("Food and recipe blog with cooking tips",
     ["home", "blog", "gallery", "about", "contact", "search"]),
    ("News portal with categories and author profiles",
     ["home", "blog", "about", "search", "profile"]),
    ("Lifestyle blog with fashion, beauty, and wellness content",
     ["home", "blog", "gallery", "about", "contact", "search"]),
    ("Personal finance blog with tips and calculators",
     ["home", "blog", "about", "contact", "faq"]),
    ("Gaming community blog with reviews and tips",
     ["home", "blog", "reviews", "search", "about", "contact"]),
    ("Fitness blog with workout plans and nutrition guides",
     ["home", "blog", "about", "contact", "services"]),
    ("Legal blog for attorneys sharing case insights",
     ["home", "blog", "about", "team", "contact"]),

    # =========================================================================
    # SAAS / DASHBOARD
    # =========================================================================
    ("Build a project management SaaS tool with team collaboration",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "team", "profile"]),
    ("CRM system for managing leads and customer relationships",
     ["home", "dashboard", "auth", "pricing", "contact", "admin", "reports"]),
    ("Analytics platform for tracking website and app metrics",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "faq", "reports"]),
    ("Email marketing platform with campaign builder and analytics",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "faq", "blog", "reports"]),
    ("HR management software for employee tracking and payroll",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "admin", "reports", "payments"]),
    ("Inventory management system for warehouses",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "reports", "admin"]),
    ("Social media scheduling tool with analytics dashboard",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "blog", "reports"]),
    ("Task management app with kanban boards",
     ["home", "dashboard", "auth", "pricing", "about", "contact"]),
    ("Customer support ticketing system",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "faq", "admin", "reports"]),
    ("Subscription billing and invoicing SaaS platform",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "faq", "payments", "reports"]),
    ("File storage and cloud sync service",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "faq"]),
    ("AI writing assistant SaaS with subscription plans",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "blog", "faq"]),

    # =========================================================================
    # BOOKING / SCHEDULING
    # =========================================================================
    ("Doctor appointment booking system for a clinic",
     ["home", "booking", "auth", "services", "team", "about", "contact", "appointments", "calendar"]),
    ("Hotel booking platform with room availability calendar",
     ["home", "booking", "auth", "gallery", "about", "contact", "reviews", "calendar", "payments"]),
    ("Restaurant reservation and table booking system",
     ["home", "booking", "gallery", "about", "contact", "reviews", "calendar"]),
    ("Barbershop booking app with stylist selection",
     ["home", "booking", "auth", "team", "services", "about", "contact", "appointments"]),
    ("Gym and fitness class scheduling platform",
     ["home", "booking", "auth", "services", "pricing", "about", "contact", "calendar", "appointments"]),
    ("Car rental system with pickup and return scheduling",
     ["home", "booking", "auth", "products", "about", "contact", "calendar"]),
    ("Event ticketing and seat booking platform",
     ["home", "booking", "auth", "gallery", "about", "contact", "reviews", "payments"]),
    ("Music lesson scheduling app with instructor profiles",
     ["home", "booking", "auth", "team", "services", "reviews", "about", "contact", "appointments"]),
    ("Yoga studio class booking and membership platform",
     ["home", "booking", "auth", "services", "pricing", "about", "contact", "calendar", "payments"]),
    ("Coworking space desk and meeting room booking system",
     ["home", "booking", "auth", "gallery", "pricing", "about", "contact", "calendar", "payments"]),
    ("Pet grooming salon appointment booking app",
     ["home", "booking", "auth", "services", "team", "about", "contact", "appointments"]),
    ("Cleaning service booking with recurring schedule options",
     ["home", "booking", "auth", "services", "pricing", "about", "contact", "calendar"]),
    ("Photography shoot booking with package selection",
     ["home", "booking", "auth", "gallery", "pricing", "about", "contact", "appointments", "payments"]),
    # Extra booking + payments reinforcement
    ("Book a service and pay online with secure payment",
     ["home", "booking", "auth", "payments", "calendar", "contact"]),
    ("Hotel reservation website with room payment on checkout",
     ["home", "booking", "auth", "gallery", "payments", "reviews", "about", "contact"]),
    ("Car rental with vehicle selection and payment at booking",
     ["home", "booking", "auth", "products", "payments", "about", "contact", "calendar"]),
    ("Car rental system with pickup, return scheduling and payment",
     ["home", "booking", "auth", "products", "payments", "about", "contact"]),

    # =========================================================================
    # HEALTHCARE
    # =========================================================================
    ("Hospital website with department info and appointment booking",
     ["home", "services", "booking", "team", "about", "contact", "faq", "appointments", "admin"]),
    ("Mental health platform with therapist matching",
     ["home", "auth", "booking", "profile", "services", "about", "contact", "blog", "appointments"]),
    ("Nutrition and diet planning app",
     ["home", "auth", "dashboard", "pricing", "blog", "about", "contact", "reports"]),
    ("Telemedicine platform with video consultations",
     ["home", "auth", "booking", "dashboard", "services", "about", "contact", "appointments", "payments"]),
    ("Dental clinic website with services, booking, and billing",
     ["home", "services", "team", "booking", "about", "contact", "gallery", "appointments", "payments"]),
    ("Fitness tracker app with workout logging and diet plans",
     ["home", "auth", "dashboard", "profile", "blog", "about", "contact", "reports"]),
    ("Clinic management system for patients, doctors, and billing",
     ["home", "auth", "admin", "dashboard", "appointments", "payments", "reports", "team", "profile"]),
    ("Patient management portal for recording health history and scheduling",
     ["home", "auth", "admin", "dashboard", "appointments", "reports", "profile"]),
    ("Pharmacy management system for hospital",
     ["home", "auth", "dashboard", "admin", "products", "payments", "reports", "about"]),

    # =========================================================================
    # EDUCATION / SCHOOL MANAGEMENT
    # =========================================================================
    ("School management system with fees, attendance, and student records",
     ["home", "auth", "admin", "dashboard", "payments", "reports", "notifications", "about"]),
    ("Coaching institute portal for student fee collection and batch management",
     ["home", "auth", "admin", "dashboard", "payments", "reports", "appointments", "notifications"]),
    ("University course registration and fee payment system",
     ["home", "dashboard", "auth", "admin", "payments", "reports", "about", "contact", "faq"]),
    ("Online learning platform with courses and quizzes",
     ["home", "dashboard", "auth", "products", "pricing", "about", "blog", "contact"]),
    ("School website with admission forms and notices",
     ["home", "about", "team", "blog", "contact", "faq"]),
    ("Language learning app with lessons and progress tracking",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "reports"]),
    ("Tutoring marketplace connecting students and tutors",
     ["home", "auth", "search", "booking", "profile", "pricing", "about", "contact", "appointments", "payments"]),

    # =========================================================================
    # SERVICES / AGENCY
    # =========================================================================
    ("Digital marketing agency website with services and case studies",
     ["home", "services", "portfolio", "team", "about", "contact", "blog"]),
    ("Law firm website with attorney profiles and practice areas",
     ["home", "services", "team", "about", "contact", "blog"]),
    ("Accounting and tax advisory firm website",
     ["home", "services", "team", "about", "contact", "faq", "blog"]),
    ("Web development agency portfolio and pricing",
     ["home", "services", "portfolio", "pricing", "team", "about", "contact"]),
    ("Consulting firm showcasing case studies and expertise",
     ["home", "services", "portfolio", "team", "about", "contact", "blog"]),
    ("Cleaning company service listings and booking",
     ["home", "services", "booking", "pricing", "about", "contact", "reviews"]),
    ("Moving company with instant quote calculator",
     ["home", "services", "booking", "pricing", "about", "contact", "faq"]),
    ("Event planning agency with gallery and packages",
     ["home", "services", "gallery", "pricing", "about", "contact", "blog"]),
    ("IT support and managed services company",
     ["home", "services", "pricing", "team", "about", "contact", "faq", "blog"]),
    ("Architecture and engineering firm website",
     ["home", "services", "portfolio", "gallery", "team", "about", "contact"]),
    ("Real estate agency with property listings",
     ["home", "products", "search", "booking", "team", "about", "contact", "blog"]),
    ("Recruitment agency with job listings and candidate portal",
     ["home", "auth", "dashboard", "search", "services", "about", "contact"]),

    # =========================================================================
    # FINANCE / PAYMENT
    # =========================================================================
    ("Personal finance dashboard for budgeting and expenses",
     ["home", "dashboard", "auth", "profile", "about", "contact", "reports", "payments"]),
    ("Cryptocurrency trading and portfolio tracker",
     ["home", "dashboard", "auth", "profile", "pricing", "about", "contact", "blog", "reports"]),
    ("Investment portfolio management platform",
     ["home", "dashboard", "auth", "profile", "pricing", "about", "contact", "reports"]),
    ("Insurance comparison and quote platform",
     ["home", "search", "about", "contact", "faq", "blog"]),
    ("Online payment and invoice management for freelancers",
     ["home", "auth", "dashboard", "payments", "reports", "profile", "about"]),
    ("Billing platform for subscription-based businesses",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "pricing", "about"]),
    ("Payment gateway integration and transaction monitoring dashboard",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "notifications"]),

    # =========================================================================
    # RESTAURANT / FOOD
    # =========================================================================
    ("Restaurant website with menu and online ordering",
     ["home", "products", "cart", "checkout", "booking", "about", "contact", "gallery"]),
    ("Food delivery platform connecting restaurants and customers",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search", "reviews"]),
    ("Recipe sharing community with ratings and comments",
     ["home", "auth", "profile", "blog", "gallery", "search", "reviews", "about"]),
    ("Cafe website with menu, story, and location",
     ["home", "about", "gallery", "contact", "blog"]),
    ("Cloud kitchen management system with multiple brands",
     ["home", "products", "cart", "checkout", "payments", "auth", "dashboard", "admin", "reports"]),

    # =========================================================================
    # TRAVEL
    # =========================================================================
    ("Travel booking platform for flights, hotels, and activities",
     ["home", "search", "booking", "auth", "profile", "reviews", "about", "contact", "payments"]),
    ("Travel blog with itineraries and destination guides",
     ["home", "blog", "gallery", "about", "contact", "search"]),
    ("Tour operator website with package listings",
     ["home", "products", "booking", "gallery", "about", "contact", "reviews", "faq"]),
    ("Hostel booking site with availability calendar",
     ["home", "booking", "auth", "gallery", "reviews", "about", "contact", "calendar"]),
    ("Adventure travel and trekking agency",
     ["home", "services", "booking", "gallery", "about", "contact", "blog", "faq"]),

    # =========================================================================
    # REAL ESTATE
    # =========================================================================
    ("Real estate listing platform with search and filters",
     ["home", "search", "auth", "profile", "about", "contact", "blog"]),
    ("Property management system for landlords",
     ["home", "dashboard", "auth", "admin", "about", "contact", "reports", "payments"]),
    ("Vacation rental platform like Airbnb",
     ["home", "search", "auth", "profile", "booking", "reviews", "about", "contact", "payments"]),

    # =========================================================================
    # NON-PROFIT / NGO
    # =========================================================================
    ("Charity website with donation and volunteer sign-up",
     ["home", "about", "services", "blog", "contact", "faq", "auth", "payments"]),
    ("NGO platform with project updates and impact reports",
     ["home", "about", "blog", "gallery", "contact", "team", "reports"]),
    ("Community fundraising platform",
     ["home", "auth", "dashboard", "about", "contact", "blog", "payments"]),

    # =========================================================================
    # ENTERTAINMENT / MEDIA
    # =========================================================================
    ("Music streaming platform with playlists and artist pages",
     ["home", "auth", "dashboard", "profile", "search", "pricing", "about"]),
    ("Podcast website with episode listings and show notes",
     ["home", "blog", "about", "contact", "search"]),
    ("Online magazine with articles, videos, and subscriptions",
     ["home", "blog", "auth", "pricing", "about", "contact", "search"]),
    ("Movie review and rating website",
     ["home", "reviews", "search", "auth", "profile", "about", "contact"]),
    ("Video on demand platform with subscription",
     ["home", "auth", "dashboard", "pricing", "about", "contact", "faq"]),
    ("Gaming platform with leaderboards and tournaments",
     ["home", "auth", "dashboard", "profile", "search", "about", "contact"]),

    # =========================================================================
    # CORPORATE / BUSINESS
    # =========================================================================
    ("Corporate company website with products and investor relations",
     ["home", "about", "services", "team", "blog", "contact"]),
    ("Startup landing page with features, pricing, and sign-up",
     ["home", "about", "pricing", "contact", "blog", "faq", "auth"]),
    ("Business directory for finding local services",
     ["home", "search", "about", "contact", "blog", "auth"]),
    ("Conference and summit event website",
     ["home", "about", "team", "booking", "gallery", "blog", "contact", "faq"]),

    # =========================================================================
    # LOGISTICS / OPERATIONS
    # =========================================================================
    ("Fleet management and vehicle tracking system",
     ["home", "dashboard", "auth", "admin", "about", "contact", "reports"]),
    ("Supply chain management platform",
     ["home", "dashboard", "auth", "admin", "about", "contact", "reports"]),
    ("Courier and package delivery tracking app",
     ["home", "auth", "dashboard", "profile", "about", "contact", "notifications"]),
    ("Warehouse and stock management system",
     ["home", "dashboard", "auth", "admin", "about", "contact", "reports"]),

    # =========================================================================
    # FREELANCE / MARKETPLACE
    # =========================================================================
    ("Freelance marketplace for hiring designers and developers",
     ["home", "search", "auth", "profile", "booking", "reviews", "about", "contact", "payments"]),
    ("Gig economy platform for local task workers",
     ["home", "search", "auth", "profile", "booking", "reviews", "about", "payments"]),
    ("Creative marketplace for selling digital products",
     ["home", "products", "cart", "checkout", "auth", "profile", "search", "reviews"]),
    ("Consulting marketplace connecting experts with businesses",
     ["home", "search", "auth", "profile", "booking", "pricing", "about", "contact", "payments"]),

    # =========================================================================
    # USER-ORIENTED GENERICS
    # =========================================================================
    ("App with user login, profile, and settings",
     ["home", "auth", "profile", "dashboard"]),
    ("Platform requiring admin panel for content management",
     ["home", "auth", "admin", "dashboard", "reports"]),
    ("Website with a pricing page for three subscription tiers",
     ["home", "pricing", "about", "contact", "auth", "faq"]),
    ("Site with team members and company history",
     ["home", "about", "team", "contact"]),
    ("App with a booking and appointment feature",
     ["home", "booking", "auth", "services", "contact", "appointments", "calendar"]),
    ("Multi-vendor platform with seller admin areas",
     ["home", "auth", "dashboard", "admin", "products", "search", "reports"]),
    ("Membership site with exclusive content access",
     ["home", "auth", "dashboard", "pricing", "about", "contact", "profile"]),
    ("Application that tracks records and generates reports for managers",
     ["home", "auth", "admin", "dashboard", "reports", "notifications"]),

    # =========================================================================
    # SOCIAL NETWORK
    # =========================================================================
    ("Social network for connecting professionals in a niche",
     ["home", "auth", "profile", "dashboard", "search", "about", "contact", "notifications"]),
    ("Community forum for tech enthusiasts",
     ["home", "auth", "profile", "search", "about", "contact"]),
    ("Dating app with profile matching and messaging",
     ["home", "auth", "profile", "search", "about", "contact", "faq", "notifications"]),
    ("Alumni network platform for university graduates",
     ["home", "auth", "profile", "about", "contact", "blog", "notifications"]),

    # =========================================================================
    # IOT / TECH
    # =========================================================================
    ("Smart home control dashboard for IoT devices",
     ["home", "dashboard", "auth", "profile", "about", "contact", "notifications"]),
    ("IoT sensor monitoring and alerting platform",
     ["home", "dashboard", "auth", "admin", "about", "contact", "faq", "reports", "notifications"]),
    ("Developer tools platform with API docs",
     ["home", "blog", "auth", "pricing", "about", "contact", "faq"]),

    # =========================================================================
    # GOVERNMENT / PUBLIC
    # =========================================================================
    ("City government portal with public services and news",
     ["home", "services", "blog", "about", "contact", "faq", "search"]),
    ("Public library catalog and digital book lending",
     ["home", "search", "auth", "profile", "about", "contact"]),
    ("Voter registration and civic engagement platform",
     ["home", "auth", "about", "contact", "faq", "blog"]),

    # =========================================================================
    # ADDITIONAL VARIED
    # =========================================================================
    ("I want a simple landing page for my product",
     ["home", "about", "pricing", "contact"]),
    ("Multi-page business website with contact form",
     ["home", "about", "services", "contact", "team"]),
    ("Employee onboarding portal",
     ["home", "auth", "dashboard", "admin", "about", "faq"]),
    ("Job board with company profiles and resume upload",
     ["home", "search", "auth", "profile", "about", "contact"]),
    ("Newsletter subscription and content platform",
     ["home", "auth", "pricing", "about", "contact", "blog"]),
    ("SaaS tool with free trial sign-up",
     ["home", "pricing", "auth", "dashboard", "about", "contact", "faq", "blog"]),
    ("Remote work productivity and time tracking tool",
     ["home", "dashboard", "auth", "pricing", "about", "contact", "blog", "reports"]),
    ("Corporate intranet portal for employees",
     ["home", "auth", "dashboard", "admin", "blog", "profile", "notifications"]),
    ("App to track daily habits and goals",
     ["home", "auth", "dashboard", "profile", "about", "reports", "notifications"]),
    ("Online voting and polling platform",
     ["home", "auth", "dashboard", "about", "contact", "faq", "admin"]),
    ("Crypto portfolio tracker with price alerts",
     ["home", "auth", "dashboard", "profile", "about", "contact", "faq", "reports", "notifications"]),
    ("Spa and wellness center with service menu and booking",
     ["home", "services", "booking", "gallery", "pricing", "about", "contact", "appointments"]),
    ("Library management system for tracking borrowed books",
     ["home", "auth", "dashboard", "admin", "search", "about", "reports"]),
    ("Community garden management and plot booking",
     ["home", "booking", "auth", "about", "contact", "blog", "gallery", "calendar"]),

    # =========================================================================
    # EXTRA MANAGEMENT / PORTAL EXAMPLES (to reinforce core patterns)
    # =========================================================================
    ("Manage appointments and collect service fees for a home repair business",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "admin"]),
    ("Personal trainer app: schedule sessions and track client payments",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "reports", "profile"]),
    ("Build a platform where clients can book me and pay a registration fee",
     ["home", "auth", "appointments", "payments", "booking", "dashboard", "calendar"]),
    ("Application to manage property rents, track dues, and notify tenants",
     ["home", "auth", "dashboard", "payments", "admin", "reports", "notifications"]),
    ("Staff scheduling and payroll management system",
     ["home", "auth", "admin", "dashboard", "calendar", "payments", "reports"]),
    ("Event registration portal with fee collection and attendee management",
     ["home", "auth", "admin", "dashboard", "appointments", "payments", "reports", "calendar"]),
    ("Membership management with subscription billing and renewal reminders",
     ["home", "auth", "dashboard", "payments", "admin", "notifications", "reports", "profile"]),
    ("Front desk management system for a clinic: appointment check-in and billing",
     ["home", "auth", "admin", "dashboard", "appointments", "payments", "reports"]),
    ("Online class registration with fee payment and schedule tracking",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "admin", "reports"]),
    ("Manage customer follow-up appointments and outstanding invoices",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "notifications", "reports"]),
    ("Platform where users register, pay a fee, and schedule a slot",
     ["home", "auth", "dashboard", "appointments", "payments", "booking", "calendar"]),
    ("All-in-one management app: calendar, fee tracker, appointment history",
     ["home", "auth", "dashboard", "appointments", "payments", "calendar", "reports", "admin"]),
    ("Build a CRM that tracks client meetings, contracts, and outstanding payments",
     ["home", "auth", "admin", "dashboard", "appointments", "payments", "reports", "profile"]),
    ("Operations management system for a service company with jobs and invoices",
     ["home", "auth", "admin", "dashboard", "payments", "reports", "calendar", "notifications"]),
    ("Student portal to register for exams, pay fees, and see results",
     ["home", "auth", "dashboard", "payments", "appointments", "reports", "admin", "notifications"]),

    # =========================================================================
    # PAYMENTS REINFORCEMENT — cross-category (ensure label fires broadly)
    # =========================================================================
    ("App where users can pay for services online with a secure payment section",
     ["home", "auth", "payments", "dashboard", "profile"]),
    ("Platform with online payment for bookings and registrations",
     ["home", "auth", "payments", "booking", "dashboard", "calendar"]),
    ("E-commerce website with cart, checkout, and payment page",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile"]),
    ("Online store with PayPal and credit card payment integration",
     ["home", "products", "cart", "checkout", "payments", "auth", "search"]),
    ("Purchase tickets or products and pay securely online",
     ["home", "products", "cart", "checkout", "payments", "auth"]),
    ("Collect payments online from customers for your business",
     ["home", "auth", "payments", "dashboard", "reports", "admin"]),
    ("Food ordering app where customers add items to cart and pay",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Delivery platform with cart and secure online payment gateway",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile"]),
    ("Hire a car and make payment online at time of reservation",
     ["home", "booking", "auth", "products", "payments", "about", "contact"]),
    ("Book a hotel room and pay deposit or full amount online",
     ["home", "booking", "auth", "gallery", "payments", "reviews", "contact"]),
    ("Marketplace to buy and sell with secure payment processing",
     ["home", "products", "cart", "checkout", "payments", "auth", "profile", "search"]),
    ("Members pay subscription fee monthly through online payment",
     ["home", "auth", "pricing", "payments", "dashboard", "profile", "notifications"]),
    ("Clients pay invoices online through a dedicated payment page",
     ["home", "auth", "payments", "dashboard", "reports", "admin", "notifications"]),
]


def get_training_data():
    """Return list of (prompt, pages) tuples."""
    return TRAINING_DATA
