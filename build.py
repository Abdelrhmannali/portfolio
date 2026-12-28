#!/usr/bin/env python3
"""Build the bilingual portfolio pages (EN + AR) from one content source."""

import os, json, base64

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://abdelrhmanali.vercel.app"

ICON = {
    "arrow": '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "arrow_ur": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>',
    "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 19c-4 1.5-4-2.5-6-3m12 6v-3.9a3.4 3.4 0 0 0-.9-2.6c3-.3 6-1.5 6-6.6a5 5 0 0 0-1.4-3.5 4.6 4.6 0 0 0-.1-3.5s-1.1-.3-3.6 1.4a12.3 12.3 0 0 0-6.4 0C6.1 1.6 5 1.9 5 1.9a4.6 4.6 0 0 0-.1 3.5A5 5 0 0 0 3.5 9c0 5 3 6.3 6 6.6a3.4 3.4 0 0 0-.9 2.6V22"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v11M4 5.5v.01M10 20v-6a3 3 0 0 1 6 0v6M10 20V9"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2Z"/></svg>',
    "sun": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M19 5l-1.5 1.5M6.5 17.5 5 19"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 13a9 9 0 1 1-10-10 7 7 0 0 0 10 10Z"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18 15 15 0 0 1 0-18Z"/></svg>',
}

CONTENT = {}

CONTENT["en"] = {
    "lang": "en", "dir": "ltr",
    "title": "Abdelrhman Ali — Full Stack Developer (Laravel, React, Vue)",
    "desc": "Full stack developer: Laravel and PHP on the back end, React and Vue on the front. REST APIs, data models, Docker and CI. Based in Jeddah, open to roles across Saudi Arabia and Egypt.",
    "og_title": "Abdelrhman Ali — Full Stack Developer",
    "brand": "Abdelrhman Ali", "brand_sub": "Full Stack Developer",
    "skip": "Skip to content",
    "nav": [("work", "Work"), ("experience", "Experience"), ("testimonials", "Testimonials"), ("skills", "Skills"), ("contact", "Contact")],
    "lang_switch": "العربية", "lang_switch_label": "Switch to Arabic",
    "theme_light": "Switch to light mode", "theme_dark": "Switch to dark mode",
    "kicker": "Abdelrhman Ali Abohassan",
    "h1": "Full stack developer: Laravel on the server, React and Vue on the client.",
    "lede": "Two years building web applications end to end: the API and the schema behind it, and the interface on top. PHP and Laravel on the back end, React and Vue on the front, Docker and GitHub Actions for the parts that ship.",
    "available": "Open to full stack roles",
    "place": "Jeddah, Saudi Arabia",
    "relocate": "Open to relocating, including Egypt",
    "cta1": "See the work", "cta2": "Get in touch",
    "req": "GET /api/applications?status=interview",
    "ok": "200 OK", "ms": "34 ms",
    "pipeline_label": "application status pipeline",
    "stats": [("2 yrs", "building and shipping"), ("29", "public repositories"), ("4", "projects live right now")],
    "work_eyebrow": "01 — Selected work",
    "work_h2": "Six projects, in the order I would show them.",
    "work_intro": "Every project here has a link you can open, and most of them have code you can read. Start with Together if you only have five minutes.",
    "problem": "The problem", "built": "What I built", "notes": "Engineering notes",
    "code": "Code", "live": "Live demo",
    "p1": {
        "title": "Together — goals, tasks and friends",
        "stack": "Laravel · React · MySQL · Android app · Railway",
        "sub": "A goals app that runs as a website and as an Android app.",
        "problem": "A goal like “organise my study time” stays a sentence until it becomes small tasks with dates, and most people lose it between a notes app and a chat with a friend.",
        "built": "Together breaks a goal into tasks, tracks what is done, and lets each person choose which parts to share with friends. The same product ships as a responsive web app and as an Android app, in English, Arabic (RTL) and German.",
        "bullets": [
            "Goal to task breakdown with per-task dates and status.",
            "Friends and sharing that the user controls per goal, not a public feed.",
            "Three languages with full RTL, and an installable Android build from the same API.",
            "Deployed on Railway with the web app and the API on one origin.",
        ],
        "img": "/assets/shots/together.webp",
        "live": "https://together-production-d4811d9c.up.railway.app/",
        "note": "Free hosting: the first request can take a few seconds to wake.",
    },
    "p2": {
        "title": "HR Management System",
        "stack": "Laravel 12 · React · MySQL · Sanctum",
        "sub": "Attendance, payroll and permissions for a small company.",
        "problem": "Attendance and payroll were reconciled by hand, with weekends, public holidays and a different base salary per department.",
        "bullets": [
            "Payroll calculated from attendance, with weekends and holidays excluded and a monthly summary.",
            "Role-based access for admin, HR and employee, with every route behind authentication.",
            "Attendance filtered by date, employee and status, exported as CSV or PDF.",
        ],
        "live": "https://hr-management-ui-hx0p.onrender.com",
        "note": "A five-person team project; the repository holds both the Laravel API and the React client. The sign-in page lists a demo account you can use: hr@demo.local / demo1234. Free hosting: the first load can take about 30 seconds while the server wakes.",
    },
    "p3": {
        "title": "Chess E-Commerce Store",
        "stack": "Laravel 13 · React · Vite · MySQL · Docker",
        "sub": "A storefront and an admin panel on one API.",
        "problem": "A store needs a catalogue to browse, a cart that survives a refresh, and an admin who can manage orders without opening the database.",
        "bullets": [
            "REST endpoints for products, categories, cart and orders, with authenticated checkout.",
            "An admin area for products, orders, users and totals, built on the same API.",
            "Containerised with Docker and deployed on Render, with an Arabic-first storefront and RTL layout.",
        ],
        "img": "/assets/shots/chess.webp",
        "live": "https://chess-store-deploy.onrender.com",
        "note": "Free hosting: the first request can take about 30 seconds while the server wakes.",
    },
    "p4": {
        "title": "Support Tickets System",
        "stack": "Laravel 10 · Nuxt 3 · MySQL · Sanctum",
        "sub": "Support requests that belong to someone, in Arabic.",
        "problem": "Requests arrive by email and chat, nobody owns them, and the client never learns what happened to theirs.",
        "bullets": [
            "Tickets grouped under projects, with replies and attachments.",
            "Two roles: a client who sees only their own tickets, and support who sees the queue.",
            "Status-change notifications, on a Nuxt 3 interface built in Arabic with RTL support.",
        ],
    },
    "p5": {
        "title": "Crowdfunding Platform",
        "stack": "React · Django · PostgreSQL",
        "sub": "Campaigns, accounts, and a total that moves.",
        "problem": "A funding page needs accounts, campaigns, and a total that updates as money comes in.",
        "bullets": [
            "User authentication, campaign and profile management.",
            "Payments, plus role-based access control.",
            "Real-time funding progress on a React front end over a Django API.",
        ],
    },
    "p6": {
        "title": "Cafatria — Cafeteria ordering",
        "stack": "PHP · MySQL · JavaScript · Bootstrap",
        "sub": "A campus cafeteria that takes orders instead of paper slips.",
        "problem": "A campus cafeteria taking orders on paper has no record of what was sold, what to restock, or which order belongs to which room.",
        "built": "A plain PHP application with separate student and admin sides: the student builds an order and follows it, the admin manages the menu and watches what moves.",
        "bullets": [
            "Session-based authentication with two dashboards, student and administrator.",
            "Products, categories, cart and order records with sales totals.",
            "No framework on purpose: queries, sessions and validation written by hand.",
        ],
        "img": "/assets/shots/cafatria.webp",
        "live": "https://cafatria.onrender.com",
        "note": "Demo accounts are shown on the sign-in page.",
    },
    "also": "Also on GitHub",
    "also_items": [
        ("Job Application Tracker", "Laravel API", "https://github.com/Abdelrhmannali/job-application-tracker"),
        ("CRM", "Laravel + Vue", "https://github.com/Abdelrhmannali/crm"),
        ("Cafatria", "PHP + MySQL", "https://github.com/Abdelrhmannali/cafatria"),
        ("E-commerce backend", "Laravel", "https://github.com/Abdelrhmannali/ecommerce-backend"),
        ("E-commerce API", "Node + MongoDB", "https://github.com/Abdelrhmannali/ecommerce-node-js"),
        ("Vue Bookstore", "Vue 3", "https://github.com/Abdelrhmannali/vue-bookstore"),
    ],
    "exp_eyebrow": "02 — Experience",
    "exp_h2": "Where the two years went.",
    "exp_work": "Work", "exp_edu": "Education",
    "jobs": [
        ("09/2026 – Present", "External Lecturer, remote", "Emaar Higher Institute",
         "Lectures in the software diploma: databases and programming fundamentals."),
        ("02/2026 – 06/2026", "Back-End Developer", "Camel Case · Jeddah, Saudi Arabia",
         "Laravel back end for a product team: REST endpoints, database work, and the integrations the front end depends on."),
        ("06/2025 – 12/2025", "Full-Stack Developer", "Soft Dream",
         "Laravel on the server, Vue.js on the client: features built from the migration to the last screen."),
        ("07/2025", "External Instructor", "Information Technology Institute (ITI)",
         "Summer training in JavaScript and HTML: designed the sessions and taught them."),
    ],
    "edu": [
        ("2024 – 2025", "9-month postgraduate diploma", "Information Technology Institute (ITI)",
         "Open-source track, back-end profile: PHP and Laravel, with full-stack alongside it."),
        ("2020 – 2024", "BSc Computer and Information", "Kafr El Sheikh University",
         "Computer science department. Graduation project: a website for finding craftsmen, graded excellent."),
    ],
    "skills_eyebrow": "04 — Skills",
    "skills_h2": "What I work with.",
    "skills_intro": "No percentages and no progress bars. The projects above are the evidence.",
    "skills": [
        ("Backend", ["PHP", "Laravel", "REST APIs", "Sanctum", "Node.js", "Django"]),
        ("Databases", ["MySQL", "PostgreSQL", "MongoDB", "Schema design", "Migrations"]),
        ("Frontend", ["React", "Vue.js", "Nuxt", "TypeScript", "JavaScript", "Vite"]),
        ("Tools", ["Git & GitHub", "GitHub Actions", "Docker", "Postman", "AI-assisted development"]),
    ],
    "contact_eyebrow": "05 — Contact",
    "contact_h2": "Let's talk.",
    "contact_p": "Hiring for a full stack role, or have a Laravel codebase that needs someone who reads the whole file before changing a line? Email is the fastest way to reach me.",
    "phone_eg": "Egypt", "phone_sa": "Saudi Arabia",
    "now_label": "Currently",
    "now_p": "Jeddah, Saudi Arabia · open to full stack roles across Saudi Arabia and Egypt, and to relocating. Notice period: immediate.",
    "now_langs": ["Arabic — native", "English — intermediate"],
    "foot_left": "© 2026 Abdelrhman Ali",
    "foot_right": "Built by hand, no template.",
    "top": "Back to top",
}

CONTENT["ar"] = {
    "lang": "ar", "dir": "rtl",
    "title": "عبدالرحمن علي — مطوّر فول ستاك (Laravel وReact وVue)",
    "desc": "مطوّر فول ستاك: Laravel وPHP في الباك إند، وReact وVue في الواجهة. واجهات REST، وتصميم قواعد بيانات، وDocker وCI. مقيم في جدة، ومنفتح على فرص في السعودية ومصر.",
    "og_title": "عبدالرحمن علي — مطوّر فول ستاك",
    "brand": "عبدالرحمن علي", "brand_sub": "مطوّر فول ستاك",
    "skip": "تخطَّ إلى المحتوى",
    "nav": [("work", "الأعمال"), ("experience", "الخبرة"), ("testimonials", "الآراء"), ("skills", "المهارات"), ("contact", "تواصل")],
    "lang_switch": "English", "lang_switch_label": "التبديل إلى الإنجليزية",
    "theme_light": "التبديل إلى الوضع الفاتح", "theme_dark": "التبديل إلى الوضع الداكن",
    "kicker": "عبدالرحمن علي أبوحسن",
    "h1": "مطوّر فول ستاك: Laravel في الخلف، وReact وVue في الواجهة.",
    "lede": "سنتان في بناء تطبيقات ويب من الطرفين: الـAPI وقاعدة البيانات وراءها، والواجهة فوقها. PHP وLaravel في الباك إند، وReact وVue في الفرونت، وDocker وGitHub Actions لما يوصل الشغل للإنتاج.",
    "available": "منفتح على وظائف فول ستاك",
    "place": "جدة، السعودية",
    "relocate": "منفتح على الانتقال، بما في ذلك مصر",
    "cta1": "استعرض الأعمال", "cta2": "تواصل معي",
    "req": "GET /api/applications?status=interview",
    "ok": "200 OK", "ms": "34 ms",
    "pipeline_label": "مسار حالة الطلب",
    "stats": [("سنتان", "في البناء والتسليم"), ("29", "مستودعًا عامًا"), ("4", "مشاريع منشورة الآن")],
    "work_eyebrow": "٠١ — أعمال مختارة",
    "work_h2": "ستة مشاريع، بالترتيب الذي أعرضها به.",
    "work_intro": "كل مشروع هنا له رابط تفتحه، ومعظم المشاريع كودها متاح للقراءة. ابدأ بـTogether لو عندك خمس دقائق فقط.",
    "problem": "المشكلة", "built": "ما بنيته", "notes": "ملاحظات هندسية",
    "code": "الكود", "live": "نسخة حية",
    "p1": {
        "title": "Together — أهداف ومهام وأصدقاء",
        "stack": "Laravel · React · MySQL · تطبيق أندرويد · Railway",
        "sub": "تطبيق أهداف يعمل كموقع ويب وكتطبيق أندرويد.",
        "problem": "الهدف مثل «نظّم وقت المذاكرة» يبقى جملة حتى يتحول إلى مهام صغيرة لها تواريخ، وأغلب الناس يفقدونه بين مفكرة ودردشة مع صديق.",
        "built": "Together يفكّك الهدف إلى مهام، ويتابع ما أُنجز، ويترك لكل شخص أن يختار ما يشاركه مع أصدقائه. نفس المنتج يُقدّم كتطبيق ويب متجاوب وكتطبيق أندرويد، بالإنجليزية والعربية (RTL) والألمانية.",
        "bullets": [
            "تفكيك الهدف إلى مهام، ولكل مهمة تاريخ وحالة.",
            "أصدقاء ومشاركة يتحكم فيها المستخدم لكل هدف، لا خلاصة عامة.",
            "ثلاث لغات مع دعم RTL كامل، ونسخة أندرويد قابلة للتثبيت من نفس الـAPI.",
            "منشور على Railway مع الواجهة والـAPI على أصل واحد.",
        ],
        "img": "/assets/shots/together.webp",
        "live": "https://together-production-d4811d9c.up.railway.app/",
        "note": "استضافة مجانية: أول طلب قد يستغرق ثوانٍ حتى يستيقظ السيرفر.",
    },
    "p2": {
        "title": "نظام إدارة الموارد البشرية",
        "stack": "Laravel 12 · React · MySQL · Sanctum",
        "sub": "حضور ورواتب وصلاحيات لشركة صغيرة.",
        "problem": "الحضور والرواتب كانا يُسوّيان يدويًا، مع نهايات الأسبوع والأعياد وراتب أساس مختلف لكل قسم.",
        "bullets": [
            "الراتب يُحسب من الحضور بعد استبعاد نهايات الأسبوع والأعياد، مع ملخص شهري.",
            "صلاحيات حسب الدور: مدير، وموارد بشرية، وموظف، وكل المسارات خلف تسجيل الدخول.",
            "الحضور يُفلتر بالتاريخ والموظف والحالة، ويُصدَّر CSV أو PDF.",
        ],
        "live": "https://hr-management-ui-hx0p.onrender.com",
        "note": "مشروع فريق من خمسة؛ المستودع يضم Laravel API وعميل React. صفحة الدخول تعرض حسابًا تجريبيًا: hr@demo.local / demo1234. استضافة مجانية: أول تحميل قد يستغرق نحو 30 ثانية حتى يستيقظ السيرفر.",
    },
    "p3": {
        "title": "متجر شطرنج إلكتروني",
        "stack": "Laravel 13 · React · Vite · MySQL · Docker",
        "sub": "واجهة متجر ولوحة تحكم على API واحدة.",
        "problem": "المتجر يحتاج كتالوجًا يمكن تصفّحه، وسلة تبقى بعد تحديث الصفحة، ولوحة يدير منها المسؤول الطلبات دون فتح قاعدة البيانات.",
        "bullets": [
            "واجهات REST للمنتجات والأقسام والسلة والطلبات، مع إتمام شراء بعد تسجيل الدخول.",
            "لوحة إدارة للمنتجات والطلبات والمستخدمين والإجماليات على نفس الـAPI.",
            "Docker والنشر على Render، وواجهة عربية أولًا بتخطيط RTL.",
        ],
        "img": "/assets/shots/chess.webp",
        "live": "https://chess-store-deploy.onrender.com",
        "note": "استضافة مجانية: أول طلب قد يستغرق نحو 30 ثانية حتى يستيقظ السيرفر.",
    },
    "p4": {
        "title": "نظام تذاكر الدعم",
        "stack": "Laravel 10 · Nuxt 3 · MySQL · Sanctum",
        "sub": "تذاكر دعم لها مسؤول واضح، بواجهة عربية.",
        "problem": "الطلبات تصل على الإيميل والدردشة، ولا أحد يملكها، والعميل لا يعرف ما حدث لتذكرته.",
        "bullets": [
            "تذاكر مجمّعة تحت مشاريع، مع ردود ومرفقات.",
            "دوران: العميل يرى تذاكره فقط، وفريق الدعم يرى الطابور كاملًا.",
            "إشعارات عند تغيّر الحالة، على واجهة Nuxt 3 بالعربية ودعم RTL.",
        ],
    },
    "p5": {
        "title": "منصة تمويل جماعي",
        "stack": "React · Django · PostgreSQL",
        "sub": "حملات وحسابات ومبلغ يتحدّث مع كل مساهمة.",
        "problem": "صفحة تمويل تحتاج حسابات وحملات ومبلغًا يتحدّث مع دخول المال.",
        "bullets": [
            "مصادقة المستخدمين وإدارة الحملات والملفات الشخصية.",
            "مدفوعات، وصلاحيات حسب الدور.",
            "تتبع مباشر لنسبة التمويل على واجهة React فوق Django API.",
        ],
    },
    "p6": {
        "title": "Cafatria — طلبات الكافتيريا",
        "stack": "PHP · MySQL · JavaScript · Bootstrap",
        "sub": "كافتيريا الحرم الجامعي تستقبل طلبات بدل أوراق مكتوبة.",
        "problem": "كافتيريا تستقبل الطلبات على ورق لا تعرف ما بيع، ولا ما يجب إعادة شرائه، ولا أي طلب يخص أي غرفة.",
        "built": "تطبيق PHP مكتوب يدويًا بجانبين منفصلين: الطالب يبني طلبه ويتابعه، والمسؤول يدير القائمة ويراقب حركة البيع.",
        "bullets": [
            "مصادقة بالجلسات مع لوحتين: طالب ومسؤول.",
            "المنتجات والأقسام والسلة وسجلات الطلبات مع إجماليات البيع.",
            "بلا إطار عمل بقصد: الاستعلامات والجلسات والتحقق مكتوبة يدويًا.",
        ],
        "img": "/assets/shots/cafatria.webp",
        "live": "https://cafatria.onrender.com",
        "note": "حسابات تجريبية معروضة على صفحة الدخول.",
    },
    "also": "مشاريع أخرى على GitHub",
    "also_items": [
        ("Job Application Tracker", "Laravel API", "https://github.com/Abdelrhmannali/job-application-tracker"),
        ("CRM", "Laravel + Vue", "https://github.com/Abdelrhmannali/crm"),
        ("Cafatria", "PHP + MySQL", "https://github.com/Abdelrhmannali/cafatria"),
        ("E-commerce backend", "Laravel", "https://github.com/Abdelrhmannali/ecommerce-backend"),
        ("E-commerce API", "Node + MongoDB", "https://github.com/Abdelrhmannali/ecommerce-node-js"),
        ("Vue Bookstore", "Vue 3", "https://github.com/Abdelrhmannali/vue-bookstore"),
    ],
    "exp_eyebrow": "٠٢ — الخبرة",
    "exp_h2": "أين ذهبت السنتان.",
    "exp_work": "العمل", "exp_edu": "التعليم",
    "jobs": [
        ("09/2026 – الآن", "محاضر خارجي، عن بُعد", "معهد إعمار العالي",
         "محاضرات في دبلومة البرمجيات: قواعد البيانات وأساسيات البرمجة."),
        ("02/2026 – 06/2026", "مطوّر باك إند", "Camel Case · جدة، السعودية",
         "باك إند Laravel لفريق منتج: واجهات REST، وأعمال قاعدة البيانات، والتكاملات التي تعتمد عليها الواجهة."),
        ("06/2025 – 12/2025", "مطوّر فول ستاك", "Soft Dream",
         "Laravel في الخلف وVue.js في الواجهة: ميزات من أول migration حتى آخر شاشة."),
        ("07/2025", "مدرب خارجي", "معهد تكنولوجيا المعلومات (ITI)",
         "تدريب صيفي في JavaScript وHTML: صمّمت الجلسات وقدّمتها."),
    ],
    "edu": [
        ("2024 – 2025", "دبلوم مهني 9 أشهر", "معهد تكنولوجيا المعلومات (ITI)",
         "مسار المصادر المفتوحة، تخصص باك إند: PHP وLaravel، ومعه الفول ستاك."),
        ("2020 – 2024", "بكالوريوس حاسبات ومعلومات", "جامعة كفر الشيخ",
         "قسم علوم الحاسب. مشروع التخرج: موقع للعثور على الحرفيين، بتقدير ممتاز."),
    ],
    "skills_eyebrow": "٠٤ — المهارات",
    "skills_h2": "ما أعمل به.",
    "skills_intro": "بلا نسب مئوية وبلا أشرطة تقدم. المشاريع أعلاه هي الدليل.",
    "skills": [
        ("الباك إند", ["PHP", "Laravel", "REST APIs", "Sanctum", "Node.js", "Django"]),
        ("قواعد البيانات", ["MySQL", "PostgreSQL", "MongoDB", "تصميم الجداول", "Migrations"]),
        ("الواجهة", ["React", "Vue.js", "Nuxt", "TypeScript", "JavaScript", "Vite"]),
        ("الأدوات", ["Git & GitHub", "GitHub Actions", "Docker", "Postman", "التطوير بمساعدة AI"]),
    ],
    "contact_eyebrow": "٠٥ — تواصل",
    "contact_h2": "لنتحدث.",
    "contact_p": "تبحث عن مطوّر فول ستاك، أو عندك كود Laravel يحتاج من يقرأ الملف كاملًا قبل أن يغيّر سطرًا؟ الإيميل أسرع طريق.",
    "phone_eg": "مصر", "phone_sa": "السعودية",
    "now_label": "الوضع الحالي",
    "now_p": "جدة، السعودية · منفتح على وظائف فول ستاك في السعودية ومصر، وعلى الانتقال. فترة الإشعار: فورية.",
    "now_langs": ["العربية — لغة أم", "الإنجليزية — متوسطة"],
    "foot_left": "© 2026 عبدالرحمن علي",
    "foot_right": "مبني يدويًا، بلا قالب جاهز.",
    "top": "إلى الأعلى",
}

JSON_SAMPLE = """{
  <span class="k">"data"</span>: [
    {
      <span class="k">"id"</span>: <span class="n">12</span>,
      <span class="k">"role"</span>: <span class="s">"Full Stack Developer"</span>,
      <span class="k">"stage"</span>: <span class="s">"interview"</span>,
      <span class="k">"stack"</span>: [<span class="s">"Laravel"</span>, <span class="s">"React"</span>]
    }
  ],
  <span class="k">"meta"</span>: { <span class="k">"page"</span>: <span class="n">1</span>, <span class="k">"total"</span>: <span class="n">7</span> }
}"""

REPOS = {
    "p1": None,  # the together repo is no longer public, so no code link
    "p2": "HR-Management-System",
    "p3": "chess-e-commerce-store",
    "p4": "tickets-system",
    "p5": "crowdfunding",
    "p6": "cafatria",
}

PIPELINE = ["applied", "screening", "interview", "offer", "rejected"]



TESTS = {
    "ar": ['من التجارب الجميلة أن تلتقي بمدرّب لا يكتفي بنقل المعرفة، بل يحرص أن يترك أثرًا طيبًا في نفوس من يتعلمون على يديه. الأستاذ عبدالرحمن علي نموذج للمدرّب المتمكن الذي يجمع بين العلم الغزير، والخلق الرفيع، والأمانة في العطاء. تشعر معه أن ما يقدمه ليس مجرد أداء لمهمة تدريبية، بل رسالة يؤديها بمحبة وحرص صادق على أن يستفيد كل متدرب ويخرج بأكبر قدر من المعرفة. له منا كل التقدير والامتنان، ونسأل الله أن يبارك في علمه وعمره وعمله، وأن يفتح له أبواب الخير، ويجعل ما يبذله من علم ونفع في ميزان حسناته، فالأثر الطيب يبقى، وأهل العطاء يستحقون الدعاء.', 'الأستاذ عبدالرحمن علي إنسان راق ومحترم، قبل أن يكون مدربًا متميزًا. لمست فيه صدق العطاء، والأمانة في تقديم المعلومة، وحب الخير للطلاب والحرص على أن تصل إليهم الفائدة بكل إخلاص ومحبة. متمكن من المواد التي يقدمها، ولديه معرفة عميقة وتمكن علمي واضح، ويتميز بأسلوب راقٍ في التعامل وحرص جميل على إيصال المعلومة. كل الشكر والتقدير له على ما قدمه من علم وجهد وعطاء. أسأل الله أن يبارك في علمه وعمله، وأن يجزيه خير الجزاء، وينفع به، ويجعل كل ما يقدمه في ميزان حسناته، ويرزقه من واسع فضله.', 'أستاذ متميز في أسلوبه وتعامله، يتمتع بالكفاءة والتمكن من المادة العلمية، ويحرص على إيصال المعلومة بأسلوب واضح وسلس. يتميز بحسن التعامل، وسعة الصدر، والتعاون مع الطلاب، مما يجعل تجربة التعلم معه ممتعة ومثمرة. كل الشكر والتقدير له على جهوده وعطائه المتميز.', 'دكتور متميز جدا متعاون ومهتم يحرص دائما على إيصال المعلومة بطريقة واضحة وبسيطه، يحرص على فهمنا دائما، متاح للمساعدة، يحرص ان كلنا مستفيدين، ويعيد يشرح اذا محد فهم، ويسوي مراجعات. دكتور متفاني في عمله الله يجزاه خير.', 'ممتاز ومتعاون وتوصيل المعلومه بأبسط الطرق، شكرا من الأعماق للمهندس عبدالرحمن.', 'مدرب مبدع بإيجاز المعلومات وتوصيلها بطرق سهله وممتعه.', 'رائع جدًا ما شاء الله تبارك الله.'],
    "en": ['It is one of the good experiences to meet an instructor who does not merely pass on knowledge, but cares about leaving a good mark on the people who learn from him. Mr Abdelrhman Ali is a model of the capable instructor who combines deep knowledge, high character and honesty in giving. With him you feel that what he offers is not just the performance of a training task, but a message he delivers with love and a sincere care that every trainee benefits and leaves with the greatest share of knowledge. He has our full appreciation and gratitude, and we ask God to bless his knowledge, his life and his work, to open the doors of good for him, and to place the knowledge and benefit he gives in the scale of his good deeds; a good mark remains, and the people of giving deserve the prayer.', 'Mr Abdelrhman Ali is a refined and respectful person before being a distinguished instructor. I sensed in him sincerity in giving, honesty in presenting information, and a love of good for the students, with a care that the benefit reaches them with full devotion and affection. He has a firm command of the material he presents, with deep knowledge and clear grounding in it, and he is distinguished by a refined manner in dealing and a beautiful care in delivering the information. All thanks and appreciation to him for the knowledge, effort and giving he offered. I ask God to bless his knowledge and work, to reward him with the best reward, to let others benefit through him, to place all that he offers in the scale of his good deeds, and to grant him from His wide bounty.', 'A distinguished instructor in his manner and his dealings, competent and in command of the subject. He cares about delivering the information in a clear and smooth way, and stands out for his good treatment, his patience and his cooperation with students, which makes learning with him an enjoyable and fruitful experience. All thanks and appreciation to him for his distinguished effort and giving.', 'A very distinguished doctor, cooperative and attentive: he always cares about delivering the information in a clear and simple way, always cares about our understanding, is available to help, makes sure we all benefit, explains again if anyone did not understand, and runs revisions. A devoted doctor in his work; may God reward him with good.', 'Excellent and cooperative, and he delivers the information in the simplest ways. Thanks from the depths to engineer Abdelrhman.', 'A creative instructor: he sums up the information and delivers it in easy and enjoyable ways.', "Excellent, ma sha' Allah, tabarak Allah."],
}

TEST_HEAD = {
    "en": {"eyebrow": "03 — From students", "h2": "What the students wrote.",
           "lede": "Feedback from the instructor review form, December 2026. Translated from the Arabic they wrote.",
           "nav": "Testimonials"},
    "ar": {"eyebrow": "٠٣ — آراء الطلاب", "h2": "ما كتبه الطلاب.",
           "lede": "من نموذج تقييم المدرب، ديسمبر ٢٠٢٦. النص كما كتبه الطلاب.",
           "nav": "آراء الطلاب"},
}


def tests_html(c):
    head = TEST_HEAD[c["lang"]]
    cards = "".join(
        f'<figure class="quote" data-reveal><blockquote>{esc(q)}</blockquote></figure>'
        for q in TESTS[c["lang"]]
    )
    return f"""
  <section class="sec" id="testimonials">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{esc(head['eyebrow'])}</p>
        <h2>{esc(head['h2'])}</h2>
        <p class="lede">{esc(head['lede'])}</p>
      </div>
      <div class="quotes">{cards}</div>
    </div>
  </section>"""


SHOTS = {
    "en": {
        "p1": [("/assets/shots/together.webp", "The landing page: a goal, a task, a friend."),
               ("/assets/shots/together-2.webp", "How it works: set a goal, find your people, share progress.")],
        "p2": [("/assets/shots/hr.webp", "Sign-in page, with the seeded demo account.")],
        "p3": [("/assets/shots/chess.webp", "The storefront, Arabic first, right to left."),
               ("/assets/shots/chess-2.webp", "Best sellers, with the category cards above.")],
        "p6": [("/assets/shots/cafatria.webp", "Sign-in, with both demo accounts on the page.")],
    },
    "ar": {
        "p1": [("/assets/shots/together.webp", "الصفحة الرئيسية: هدف، ومهمة، وصديق."),
               ("/assets/shots/together-2.webp", "كيف يعمل: حدّد هدفًا، واعثر على أصدقائك، وشارك تقدّمك.")],
        "p2": [("/assets/shots/hr.webp", "صفحة الدخول، مع الحساب التجريبي الجاهز.")],
        "p3": [("/assets/shots/chess.webp", "واجهة المتجر، عربية أولًا ومن اليمين إلى اليسار."),
               ("/assets/shots/chess-2.webp", "الأكثر مبيعًا، مع بطاقات الأقسام أعلاها.")],
        "p6": [("/assets/shots/cafatria.webp", "صفحة الدخول، وحسابا التجربة معروضان عليها.")],
    },
}

GAL_UI = {
    "en": {"hint": "Click to enlarge", "lb": "Screenshot viewer", "close": "Close",
           "prev": "Previous screenshot", "next": "Next screenshot", "of": "of"},
    "ar": {"hint": "اضغط للتكبير", "lb": "عارض الصور", "close": "إغلاق",
           "prev": "الصورة السابقة", "next": "الصورة التالية", "of": "من"},
}


def data_uri(path):
    """Inline a local image as a data URI so the page carries its own screenshots."""
    rel = path.lstrip('/')
    full = os.path.join(ROOT, rel)
    with open(full, 'rb') as f:
        raw = f.read()
    return 'data:image/webp;base64,' + base64.b64encode(raw).decode('ascii')


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def gallery_html(c, key, title, small=False):
    """One main screenshot plus a thumbnail strip; the strip is built in app.js
    from the images here, so every image is embedded in the page only once."""
    shots = SHOTS[c["lang"]].get(key) or []
    if not shots:
        return ""
    ui = GAL_UI[c["lang"]]
    thumbs = "".join(
        f'<img data-shot src="{data_uri(p)}" alt="{esc(cap)}" width="1200" height="610">'
        for p, cap in shots[1:]
    )
    cls = "shot shot-row" if small else "shot"
    return (
        f'<div class="gallery" data-gallery data-of="{esc(ui["of"])}">'
        f'<figure class="{cls}">'
        f'<img data-main src="{data_uri(shots[0][0])}" alt="{esc(shots[0][1])}" width="1200" height="610">'
        f'<figcaption class="shot-cap"><span data-cap>{esc(shots[0][1])}</span>'
        f'<span class="shot-hint">{esc(ui["hint"])}</span></figcaption>'
        f"</figure>"
        f'<div class="thumbs" data-thumbs hidden>{thumbs}</div>'
        f"</div>"
    )


def nav_html(c, other):
    links = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in c["nav"])
    return f"""
  <a class="skip" href="#main">{esc(c['skip'])}</a>
  <header class="nav">
    <div class="nav-in wrap">
      <a class="brand" href="#top">
        <span class="mark" aria-hidden="true">AA</span>
        <span>{esc(c['brand'])}<small>{esc(c['brand_sub'])}</small></span>
      </a>
      <nav class="nav-links" aria-label="{esc(c['nav'][0][1])}">{links}</nav>
      <div class="nav-right">
        <a class="icon-btn lang-btn" href="{other}" hreflang="{'ar' if c['lang']=='en' else 'en'}"
           aria-label="{esc(c['lang_switch_label'])}" data-other-lang="{'ar' if c['lang']=='en' else 'en'}">
          {ICON['globe']}{esc(c['lang_switch'])}
        </a>
        <button class="icon-btn" type="button" data-theme-toggle aria-pressed="false"
                data-label-light="{esc(c['theme_light'])}" data-label-dark="{esc(c['theme_dark'])}"
                aria-label="{esc(c['theme_light'])}">
          {ICON['sun']}
        </button>
      </div>
    </div>
  </header>"""


def hero_html(c):
    chips = "".join(
        f'<button class="chip" type="button" aria-pressed="{"true" if s == "interview" else "false"}">{s}</button>'
        for s in PIPELINE
    )
    return f"""
  <section class="hero" id="top">
    <div class="wrap hero-grid">
      <div>
        <p class="kicker"><img class="portrait" src="{data_uri('/assets/shots/portrait-crop.webp')}" alt="{esc(c['brand'])}" width="120" height="120">{esc(c['kicker'])}</p>
        <h1>{esc(c['h1'])}</h1>
        <p class="lede">{esc(c['lede'])}</p>
        <div class="meta-row">
          <span class="avail">{esc(c['available'])}</span>
          <span>{esc(c['place'])}</span>
          <span>{esc(c['relocate'])}</span>
        </div>
        <div class="cta-row">
          <a class="btn btn-primary" href="#work">{esc(c['cta1'])}{ICON['arrow']}</a>
          <a class="btn btn-ghost" href="#contact">{esc(c['cta2'])}</a>
          <a class="btn btn-ghost" href="{'/cv/' if c['lang']=='en' else '/cv/ar/'}" target="_blank" rel="noopener">{'CV' if c['lang']=='en' else 'السيرة الذاتية'}</a>
        </div>
        <div class="link-row">
          <a href="https://github.com/Abdelrhmannali" target="_blank" rel="noopener">{ICON['github']}github.com/Abdelrhmannali</a>
          <a href="https://www.linkedin.com/in/abdelrhmanaliali" target="_blank" rel="noopener">{ICON['linkedin']}linkedin.com/in/abdelrhmanaliali</a>
          <a href="mailto:abdelrhmanali981@gmail.com">{ICON['mail']}<bdi>abdelrhmanali981@gmail.com</bdi></a>
        </div>
      </div>
      <aside class="api-card" aria-label="Sample API response">
        <div class="api-top">
          <span class="lights" aria-hidden="true"><i></i><i></i><i></i></span>
          <span class="api-req"><b>LIVE</b> · 4 projects online</span>
        </div>
        <div class="api-body">
          <ul class="live-list">
            <li><span class="dot-ok" aria-hidden="true"></span><bdi>together</bdi><span class="live-meta">web + Android</span></li>
            <li><span class="dot-ok" aria-hidden="true"></span><bdi>cafatria</bdi><span class="live-meta">PHP · MySQL</span></li>
            <li><span class="dot-ok" aria-hidden="true"></span><bdi>chess-store</bdi><span class="live-meta">Laravel · React</span></li>
            <li><span class="dot-ok" aria-hidden="true"></span><bdi>hr-management</bdi><span class="live-meta">Laravel · React</span></li>
          </ul>
        </div>
      </aside>
    </div>
  </section>"""


def stats_html(c):
    cells = "".join(f'<div class="stat"><b>{esc(n)}</b><span>{esc(l)}</span></div>' for n, l in c["stats"])
    return f'<div class="stats wrap" style="padding-inline:0">{cells}</div>'


def work_html(c):
    p1 = c["p1"]
    b1 = "".join(f"<li>{esc(b)}</li>" for b in p1["bullets"])
    repo1 = REPOS.get("p1")
    featured_code = (
        f'<a class="act act-quiet" href="https://github.com/Abdelrhmannali/{repo1}" '
        f'target="_blank" rel="noopener">{ICON["github"]}{esc(c["code"])}</a>'
    ) if repo1 else ""
    featured = f"""
      <article class="featured" data-reveal>
        <div class="proj-head">
          <span class="proj-idx">01</span>
          <h3 class="proj-title">{esc(p1['title'])}</h3>
        </div>
        <p class="proj-sub">{esc(p1['sub'])}</p>
        <p class="stack">{esc(p1['stack'])}</p>
        {gallery_html(c, 'p1', p1['title'])}
        <div class="featured-grid">
          <div>
            <div class="block-label">{esc(c['problem'])}</div>
            <p>{esc(p1['problem'])}</p>
            <div class="block-label" style="margin-top:18px">{esc(c['built'])}</div>
            <p>{esc(p1['built'])}</p>
            <div class="actions">
              <a class="act" href="{p1['live']}" target="_blank" rel="noopener">{ICON['arrow_ur']}{esc(c['live'])}</a>
              {featured_code}
            </div>
          </div>
          <div>
            <div class="block-label">{esc(c['notes'])}</div>
            <ul class="eng">{b1}</ul>
          </div>
        </div>
      </article>"""

    rows = []
    for idx, key in (("02", "p6"), ("03", "p3"), ("04", "p2"), ("05", "p4"), ("06", "p5")):
        p = c[key]
        bullets = "".join(f"<li>{esc(b)}</li>" for b in p["bullets"])
        note = f'<p class="act-note">{esc(p["note"])}</p>' if p.get("note") else ""
        repo = REPOS[key]
        links = ""
        if p.get("live"):
            links += f'<a class="act" href="{p["live"]}" target="_blank" rel="noopener">{ICON["arrow_ur"]}{esc(c["live"])}</a>'
        if repo:
            links += (
                f'<a class="act act-quiet" href="https://github.com/Abdelrhmannali/{repo}" '
                f'target="_blank" rel="noopener">{ICON["github"]}{esc(c["code"])}</a>'
            )
        actions = f'<div class="actions">{links}</div>' 
        rows.append(f"""
      <article class="proj-row" data-reveal>
        <div>
          <div class="proj-head"><span class="proj-idx">{idx}</span><h3 class="proj-title">{esc(p['title'])}</h3></div>
          <p class="proj-sub">{esc(p['sub'])}</p>
          <span class="stack">{esc(p['stack'])}</span>
          {gallery_html(c, key, p['title'], small=True)}
        </div>
        <div>
          <div class="block-label">{esc(c['problem'])}</div>
          <p>{esc(p['problem'])}</p>
          <div class="block-label" style="margin-top:18px">{esc(c['built'])}</div>
          <ul class="eng">{bullets}</ul>
          {actions}
          {note}
        </div>
      </article>""")

    also = "".join(
        f'<a class="also-item" href="{u}" target="_blank" rel="noopener">{esc(n)}<span>{esc(s)}</span></a>'
        for n, s, u in c["also_items"]
    )
    return f"""
  <section class="sec" id="work">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{esc(c['work_eyebrow'])}</p>
        <h2>{esc(c['work_h2'])}</h2>
        <p class="lede">{esc(c['work_intro'])}</p>
      </div>
      {featured}
      {''.join(rows)}
      <div class="also">
        <h3>{esc(c['also'])}</h3>
        <div class="also-list">{also}</div>
      </div>
    </div>
  </section>"""


def experience_html(c):
    jobs = "".join(f"""
        <div class="tl-item">
          <div class="tl-when"><bdi>{esc(w)}</bdi></div>
          <div>
            <div class="tl-role">{esc(r)}</div>
            <div class="tl-org">{esc(o)}</div>
            <p class="tl-what">{esc(d)}</p>
          </div>
        </div>""" for w, r, o, d in c["jobs"])
    edu = "".join(f"""
        <div class="tl-item">
          <div class="tl-when"><bdi>{esc(w)}</bdi></div>
          <div>
            <div class="tl-role">{esc(r)}</div>
            <div class="tl-org">{esc(o)}</div>
            <p class="tl-what">{esc(d)}</p>
          </div>
        </div>""" for w, r, o, d in c["edu"])
    return f"""
  <section class="sec" id="experience">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{esc(c['exp_eyebrow'])}</p>
        <h2>{esc(c['exp_h2'])}</h2>
      </div>
      <div class="tl-group-label">{esc(c['exp_work'])}</div>
      <div class="tl">{jobs}</div>
      <div class="tl-group-label">{esc(c['exp_edu'])}</div>
      <div class="tl">{edu}</div>
    </div>
  </section>"""


def skills_html(c):
    groups = "".join(
        f'<div class="skill-group"><h3>{esc(g)}</h3><div class="tags">'
        + "".join(f'<span class="tag"><bdi>{esc(t)}</bdi></span>' for t in items)
        + "</div></div>"
        for g, items in c["skills"]
    )
    return f"""
  <section class="sec" id="skills">
    <div class="wrap">
      <div class="sec-head">
        <p class="eyebrow">{esc(c['skills_eyebrow'])}</p>
        <h2>{esc(c['skills_h2'])}</h2>
        <p class="lede">{esc(c['skills_intro'])}</p>
      </div>
      <div class="skills">{groups}</div>
    </div>
  </section>"""


def contact_html(c):
    langs = "".join(f"<span>{esc(x)}</span>" for x in c["now_langs"])
    return f"""
  <section class="sec" id="contact">
    <div class="wrap contact-grid">
      <div>
        <p class="eyebrow">{esc(c['contact_eyebrow'])}</p>
        <h2>{esc(c['contact_h2'])}</h2>
        <p class="lede" style="margin-top:16px">{esc(c['contact_p'])}</p>
        <div class="contact-list">
          <div class="contact-row"><span class="lbl">Email</span>
            <a href="mailto:abdelrhmanali981@gmail.com"><bdi>abdelrhmanali981@gmail.com</bdi></a></div>
          <div class="contact-row"><span class="lbl">{esc(c['phone_eg'])}</span>
            <a href="tel:+201146370855" dir="ltr"><bdi>+20 114 637 0855</bdi></a></div>
          <div class="contact-row"><span class="lbl">{esc(c['phone_sa'])}</span>
            <a href="tel:+966556354954" dir="ltr"><bdi>+966 55 635 4954</bdi></a></div>
          <div class="contact-row"><span class="lbl">LinkedIn</span>
            <a href="https://www.linkedin.com/in/abdelrhmanaliali" target="_blank" rel="noopener"><bdi>abdelrhmanaliali</bdi></a></div>
          <div class="contact-row"><span class="lbl">GitHub</span>
            <a href="https://github.com/Abdelrhmannali" target="_blank" rel="noopener"><bdi>Abdelrhmannali</bdi></a></div>
          <div class="contact-row"><span class="lbl">{'CV' if c['lang']=='en' else 'السيرة الذاتية'}</span>
            <a href="{'/cv/' if c['lang']=='en' else '/cv/ar/'}" target="_blank" rel="noopener"><bdi>{'abdelrhmanali.vercel.app/cv' if c['lang']=='en' else 'abdelrhmanali.vercel.app/cv/ar'}</bdi></a></div>
        </div>
      </div>
      <div class="contact-card">
        <div class="block-label">{esc(c['now_label'])}</div>
        <p>{esc(c['now_p'])}</p>
        <div class="lang-note">{langs}</div>
      </div>
    </div>
  </section>"""


def page(c):
    other = "/ar/" if c["lang"] == "en" else "/en/"
    canonical = SITE + ("/en/" if c["lang"] == "en" else "/ar/")
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Person",
        "name": "Abdelrhman Ali Abohassan",
        "jobTitle": "Full Stack Developer",
        "email": "mailto:abdelrhmanali981@gmail.com",
        "url": canonical,
        "telephone": ["+201146370855", "+966556354954"],
        "sameAs": ["https://github.com/Abdelrhmannali", "https://www.linkedin.com/in/abdelrhmanaliali"],
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "Kafr El Sheikh University"},
            {"@type": "EducationalOrganization", "name": "Information Technology Institute (ITI)"},
        ],
        "knowsAbout": ["PHP", "Laravel", "REST APIs", "MySQL", "PostgreSQL", "React", "Vue.js", "Docker"],
    }, ensure_ascii=False, indent=2)

    return f"""<!doctype html>
<html lang="{c['lang']}" dir="{c['dir']}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c['title'])}</title>
<meta name="description" content="{esc(c['desc'])}">
<meta name="author" content="Abdelrhman Ali Abohassan">
<meta name="theme-color" content="#101418">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="ar" href="{SITE}/ar/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{esc(c['og_title'])}">
<meta property="og:description" content="{esc(c['desc'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{'en_US' if c['lang']=='en' else 'ar_AR'}">
<meta property="og:site_name" content="Abdelrhman Ali">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(c['og_title'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/assets/og.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23101418'/%3E%3Ctext x='16' y='22' font-family='monospace' font-size='14' fill='%23f2b85b' text-anchor='middle'%3EAA%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css?v=20261228b">
<script type="application/ld+json">
{jsonld}
</script>
</head>
<body>
{nav_html(c, other)}
<main id="main">
{hero_html(c)}
{stats_html(c)}
{work_html(c)}
{experience_html(c)}
{tests_html(c)}
{skills_html(c)}
{contact_html(c)}
</main>
<footer>
  <div class="wrap foot-in">
    <span>{esc(c['foot_left'])}</span>
    <span>{esc(c['foot_right'])}</span>
    <a href="#top">{esc(c['top'])}</a>
  </div>
</footer>
<div class="lb" data-lightbox hidden role="dialog" aria-modal="true" aria-label="{esc(GAL_UI[c['lang']]['lb'])}">
  <button class="lb-btn lb-x" type="button" data-lb-close aria-label="{esc(GAL_UI[c['lang']]['close'])}">&times;</button>
  <button class="lb-btn lb-prev" type="button" data-lb-prev aria-label="{esc(GAL_UI[c['lang']]['prev'])}">&#8249;</button>
  <figure class="lb-fig">
    <img data-lb-img alt="">
    <figcaption data-lb-cap></figcaption>
  </figure>
  <button class="lb-btn lb-next" type="button" data-lb-next aria-label="{esc(GAL_UI[c['lang']]['next'])}">&#8250;</button>
</div>
<script src="/app.js?v=20261228b" defer></script>
</body>
</html>
"""


def main():
    for lang in ("en", "ar"):
        d = os.path.join(ROOT, lang)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(CONTENT[lang]))
    landing = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Abdelrhman Ali — Full Stack Developer</title>
<link rel="canonical" href="https://abdelrhmanali.vercel.app/en/">
<meta name="robots" content="noindex">
<script>
  (function () {
    var lang = null;
    try { lang = localStorage.getItem("aa-lang"); } catch (e) {}
    if (lang !== "ar" && lang !== "en") {
      lang = (navigator.language || "en").toLowerCase().indexOf("ar") === 0 ? "ar" : "en";
    }
    location.replace("/" + lang + "/");
  })();
</script>
</head>
<body>
<p><a href="/en/">English</a> · <a href="/ar/">العربية</a></p>
</body>
</html>
"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(landing)
    print("built: en/index.html, ar/index.html, index.html")


if __name__ == "__main__":
    main()
