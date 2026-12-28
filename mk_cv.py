# -*- coding: utf-8 -*-
"""Print-ready CV pages (EN + AR), built from the same grounded facts as the site."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))

CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#eef1f4;color:#15191e;font:15px/1.55 "IBM Plex Sans",system-ui,sans-serif}
html[dir="rtl"] body{font-family:"IBM Plex Sans Arabic","IBM Plex Sans",system-ui,sans-serif}
.page{max-width:820px;margin:24px auto;background:#fff;padding:40px 46px;box-shadow:0 10px 40px rgba(10,20,30,.12)}
.top{display:flex;justify-content:space-between;gap:24px;align-items:flex-start;border-bottom:2px solid #f2b85b;padding-bottom:16px}
h1{margin:0;font-size:28px;letter-spacing:-.01em}
.role{margin:4px 0 0;color:#8a5a00;font-weight:600;font-size:15px}
.contact{margin:8px 0 0;font-size:13px;color:#465059;line-height:1.7}
.contact a{color:#465059;text-decoration:none}
.tools{display:flex;gap:8px;flex-wrap:wrap}
.tools a,.tools button{border:1px solid #c9d2da;background:#f7f9fb;border-radius:8px;padding:7px 12px;font:inherit;font-size:13px;color:#15191e;cursor:pointer;text-decoration:none}
.tools a:hover,.tools button:hover{border-color:#f2b85b}
h2{margin:24px 0 8px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#8a5a00}
html[dir="rtl"] h2{letter-spacing:0}
p{margin:0 0 8px}
ul{margin:0 0 10px;padding-inline-start:20px}
li{margin-bottom:4px}
.job{margin-bottom:12px}
.job-head{display:flex;justify-content:space-between;gap:16px;align-items:baseline}
.job-title{font-weight:600}
.job-when{color:#5c6771;font-size:13px;white-space:nowrap}
.job-org{color:#5c6771;font-size:13.5px;margin-bottom:4px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:6px 28px;font-size:14px}
.grid b{display:block;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:#5c6771}
html[dir="rtl"] .grid b{letter-spacing:0}
.proj{margin-bottom:10px;font-size:14px}
.proj b{font-weight:600}
.proj .links{font-size:12.5px;color:#465059;word-break:break-all}
@media print{
  body{background:#fff;font-size:10.6pt}
  .page{max-width:none;margin:0;padding:0;box-shadow:none}
  .tools{display:none}
  h2{margin-top:14px}
  .job,.proj{break-inside:avoid}
  @page{size:A4;margin:14mm}
}
"""

EN = {
    "lang": "en", "dir": "ltr", "title": "Abdelrhman Ali - CV (Full Stack Developer)",
    "name": "Abdelrhman Ali Abohassan",
    "role": "Full Stack Developer - Laravel / React / Vue",
    "contact": 'Jeddah, Saudi Arabia &middot; Egypt +20 114 637 0855 &middot; Saudi +966 55 635 4954<br>'
               'abdelrhmanali981@gmail.com &middot; <a href="https://github.com/Abdelrhmannali">github.com/Abdelrhmannali</a> &middot; '
               '<a href="https://www.linkedin.com/in/abdelrhmanaliali">linkedin.com/in/abdelrhmanaliali</a> &middot; '
               '<a href="https://abdelrhmanali.vercel.app">abdelrhmanali.vercel.app</a>',
    "print": "Print / save as PDF", "back": "Portfolio", "other": ("\u0627\u0644\u0639\u0631\u0628\u064a\u0629", "/cv/ar/"),
    "summary_h": "Profile",
    "summary": "Full stack developer, two years building web applications end to end: the API and the schema behind it, "
               "and the interface on top. PHP and Laravel on the server, React and Vue on the client, Docker and GitHub "
               "Actions for the parts that ship. Currently an external lecturer at Emaar Higher Institute, teaching "
               "databases and programming; before that a back-end developer at Camel Case in Jeddah, full stack at "
               "Soft Dream, and an external instructor at ITI.",
    "exp_h": "Experience",
    "jobs": [
        ("09/2026 - Present", "External Lecturer, remote", "Emaar Higher Institute",
         ["Lectures in the software diploma: databases and programming fundamentals."]),
        ("02/2026 - 06/2026", "Back-End Developer", "Camel Case - Jeddah, Saudi Arabia",
         ["Laravel back end for a product team: REST endpoints, database work and the integrations the interface depends on."]),
        ("06/2025 - 12/2025", "Full Stack Developer", "Soft Dream",
         ["Laravel on the server and Vue.js on the client, from the first migration to the last screen."]),
        ("07/2025", "External Instructor", "Information Technology Institute (ITI)",
         ["Designed and delivered summer training in JavaScript and HTML, and took responsibility for the sessions end to end."]),
    ],
    "edu_h": "Education",
    "edu": [
        ("2024 - 2025", "9-Month Postgraduate Diploma, Professional Training Program", "Information Technology Institute (ITI)",
         "Open source track. Job profiles: back-end (PHP/Laravel) and full stack (MERN)."),
        ("2020 - 2024", "BSc Computer and Information Science", "Kafr El Sheikh University",
         "Computer science department, grade Good. Graduation project: a website for finding craftsmen, graded Excellent."),
    ],
    "skills_h": "Skills",
    "skills": [
        ("Back end", "PHP, Laravel, Node.js, REST APIs, Sanctum authentication"),
        ("Front end", "React, Vue.js, JavaScript, TypeScript, Nuxt 3, HTML, CSS, Bootstrap"),
        ("Databases", "MySQL, PostgreSQL, MongoDB"),
        ("Tools", "Git, GitHub, GitHub Actions, Docker, Linux, Postman"),
    ],
    "proj_h": "Selected projects",
    "projects": [
        ("Together - goals, tasks and friends", "Laravel / React / MySQL / Android",
         "https://together-production-d4811d9c.up.railway.app/", None,
         "A goals app that ships as a web app and an Android app, in English, Arabic (RTL) and German. Goals break into dated tasks; sharing is chosen per goal."),
        ("Cafatria - cafeteria ordering", "PHP / MySQL / JavaScript / Bootstrap",
         "https://cafatria.onrender.com", "https://github.com/Abdelrhmannali/cafatria",
         "Student and admin sides of a campus cafeteria: menu, cart, orders and sales totals, written in plain PHP with hand-written queries and sessions."),
        ("Chess e-commerce store", "Laravel 13 / React / Vite / MySQL / Docker",
         "https://chess-store-deploy.onrender.com", "https://github.com/Abdelrhmannali/chess-e-commerce-store",
         "Storefront and admin panel on one REST API, containerised with Docker and deployed on Render, Arabic first with RTL."),
        ("HR management system", "Laravel 12 / React / MySQL / Sanctum",
         "https://hr-management-ui-hx0p.onrender.com", "https://github.com/Abdelrhmannali/HR-Management-System",
         "Attendance, payroll and role-based access for a small company, with CSV and PDF export. Five-person team project."),
    ],
    "langs_h": "Languages",
    "langs": "Arabic (native) &middot; English (professional working)",
}

AR = {
    "lang": "ar", "dir": "rtl", "title": "\u0639\u0628\u062f\u0627\u0644\u0631\u062d\u0645\u0646 \u0639\u0644\u064a - \u0627\u0644\u0633\u064a\u0631\u0629 \u0627\u0644\u0630\u0627\u062a\u064a\u0629",
    "name": "\u0639\u0628\u062f\u0627\u0644\u0631\u062d\u0645\u0646 \u0639\u0644\u064a \u0623\u0628\u0648 \u062d\u0633\u0646",
    "role": "\u0645\u0637\u0648\u0651\u0631 \u0641\u0648\u0644 \u0633\u062a\u0627\u0643 - Laravel / React / Vue",
    "contact": '\u062c\u062f\u0629\u060c \u0627\u0644\u0633\u0639\u0648\u062f\u064a\u0629 &middot; \u0645\u0635\u0631 +20 114 637 0855 &middot; \u0627\u0644\u0633\u0639\u0648\u062f\u064a\u0629 +966 55 635 4954<br>'
               'abdelrhmanali981@gmail.com &middot; <a href="https://github.com/Abdelrhmannali">github.com/Abdelrhmannali</a> &middot; '
               '<a href="https://www.linkedin.com/in/abdelrhmanaliali">linkedin.com/in/abdelrhmanaliali</a> &middot; '
               '<a href="https://abdelrhmanali.vercel.app/ar/">abdelrhmanali.vercel.app</a>',
    "print": "\u0637\u0628\u0627\u0639\u0629 / \u062d\u0641\u0638 PDF", "back": "\u0627\u0644\u0628\u0648\u0631\u062a\u0641\u0644\u064a\u0648", "other": ("English", "/cv/"),
    "summary_h": "\u0646\u0628\u0630\u0629",
    "summary": "\u0645\u0637\u0648\u0651\u0631 \u0641\u0648\u0644 \u0633\u062a\u0627\u0643 \u0628\u062e\u0628\u0631\u0629 \u0633\u0646\u062a\u064a\u0646 \u0641\u064a \u0628\u0646\u0627\u0621 \u062a\u0637\u0628\u064a\u0642\u0627\u062a \u0648\u064a\u0628 \u0645\u0646 \u0627\u0644\u0637\u0631\u0641\u064a\u0646: \u0627\u0644\u0640API \u0648\u0642\u0627\u0639\u062f\u0629 \u0627\u0644\u0628\u064a\u0627\u0646\u0627\u062a \u062e\u0644\u0641\u0647\u060c \u0648\u0627\u0644\u0648\u0627\u062c\u0647\u0629 \u0641\u0648\u0642\u0647. PHP \u0648Laravel \u0641\u064a \u0627\u0644\u062e\u0644\u0641\u060c \u0648React \u0648Vue \u0641\u064a \u0627\u0644\u0648\u0627\u062c\u0647\u0629\u060c \u0648Docker \u0648GitHub Actions \u0644\u0645\u0627 \u064a\u064f\u0646\u0634\u0631. \u062d\u0627\u0644\u064a\u064b\u0627 \u0645\u062d\u0627\u0636\u0631 \u062e\u0627\u0631\u062c\u064a \u0641\u064a \u0645\u0639\u0647\u062f \u0625\u0639\u0645\u0627\u0631 \u0627\u0644\u0639\u0627\u0644\u064a\u060c \u064a\u062f\u0631\u0651\u0633 \u0642\u0648\u0627\u0639\u062f \u0627\u0644\u0628\u064a\u0627\u0646\u0627\u062a \u0648\u0623\u0633\u0627\u0633\u064a\u0627\u062a \u0627\u0644\u0628\u0631\u0645\u062c\u0629\u061b \u0648\u0642\u0628\u0644\u0647\u0627 \u0645\u0637\u0648\u0651\u0631 \u0628\u0627\u0643 \u0625\u0646\u062f \u0641\u064a Camel Case \u0628\u062c\u062f\u0629\u060c \u0648\u0641\u0648\u0644 \u0633\u062a\u0627\u0643 \u0641\u064a Soft Dream\u060c \u0648\u0645\u062f\u0631\u0651\u0628 \u062e\u0627\u0631\u062c\u064a \u0641\u064a \u0645\u0639\u0647\u062f \u062a\u0643\u0646\u0648\u0644\u0648\u062c\u064a\u0627 \u0627\u0644\u0645\u0639\u0644\u0648\u0645\u0627\u062a.",
    "exp_h": "\u0627\u0644\u062e\u0628\u0631\u0629",
    "jobs": [
        ("09/2026 - \u0627\u0644\u0622\u0646", "\u0645\u062d\u0627\u0636\u0631 \u062e\u0627\u0631\u062c\u064a\u060c \u0639\u0646 \u0628\u064f\u0639\u062f", "\u0645\u0639\u0647\u062f \u0625\u0639\u0645\u0627\u0631 \u0627\u0644\u0639\u0627\u0644\u064a",
         ["\u0645\u062d\u0627\u0636\u0631\u0627\u062a \u0641\u064a \u062f\u0628\u0644\u0648\u0645\u0629 \u0627\u0644\u0628\u0631\u0645\u062c\u064a\u0627\u062a: \u0642\u0648\u0627\u0639\u062f \u0627\u0644\u0628\u064a\u0627\u0646\u0627\u062a \u0648\u0623\u0633\u0627\u0633\u064a\u0627\u062a \u0627\u0644\u0628\u0631\u0645\u062c\u0629."]),
        ("02/2026 - 06/2026", "\u0645\u0637\u0648\u0651\u0631 \u0628\u0627\u0643 \u0625\u0646\u062f", "Camel Case - \u062c\u062f\u0629\u060c \u0627\u0644\u0633\u0639\u0648\u062f\u064a\u0629",
         ["\u0628\u0627\u0643 \u0625\u0646\u062f Laravel \u0644\u0641\u0631\u064a\u0642 \u0645\u0646\u062a\u062c: \u0648\u0627\u062c\u0647\u0627\u062a REST\u060c \u0648\u0623\u0639\u0645\u0627\u0644 \u0642\u0627\u0639\u062f\u0629 \u0627\u0644\u0628\u064a\u0627\u0646\u0627\u062a\u060c \u0648\u0627\u0644\u062a\u0643\u0627\u0645\u0644\u0627\u062a \u0627\u0644\u062a\u064a \u062a\u0639\u062a\u0645\u062f \u0639\u0644\u064a\u0647\u0627 \u0627\u0644\u0648\u0627\u062c\u0647\u0629."]),
        ("06/2025 - 12/2025", "\u0645\u0637\u0648\u0651\u0631 \u0641\u0648\u0644 \u0633\u062a\u0627\u0643", "Soft Dream",
         ["Laravel \u0641\u064a \u0627\u0644\u062e\u0644\u0641 \u0648Vue.js \u0641\u064a \u0627\u0644\u0648\u0627\u062c\u0647\u0629\u060c \u0645\u0646 \u0623\u0648\u0644 migration \u062d\u062a\u0649 \u0622\u062e\u0631 \u0634\u0627\u0634\u0629."]),
        ("07/2025", "\u0645\u062f\u0631\u0651\u0628 \u062e\u0627\u0631\u062c\u064a", "\u0645\u0639\u0647\u062f \u062a\u0643\u0646\u0648\u0644\u0648\u062c\u064a\u0627 \u0627\u0644\u0645\u0639\u0644\u0648\u0645\u0627\u062a (ITI)",
         ["\u0635\u0645\u0645\u062a \u062a\u062f\u0631\u064a\u0628\u064b\u0627 \u0635\u064a\u0641\u064a\u064b\u0627 \u0641\u064a JavaScript \u0648HTML \u0648\u0642\u062f\u0651\u0645\u062a\u0647\u060c \u0648\u062a\u062d\u0645\u0651\u0644\u062a \u0645\u0633\u0626\u0648\u0644\u064a\u0629 \u0627\u0644\u062c\u0644\u0633\u0627\u062a \u0645\u0646 \u0623\u0648\u0644\u0647\u0627 \u0644\u0622\u062e\u0631\u0647\u0627."]),
    ],
    "edu_h": "\u0627\u0644\u062a\u0639\u0644\u064a\u0645",
    "edu": [
        ("2024 - 2025", "\u062f\u0628\u0644\u0648\u0645 \u062f\u0631\u0627\u0633\u0627\u062a \u0639\u0644\u064a\u0627 \u062a\u0633\u0639\u0629 \u0623\u0634\u0647\u0631 - \u0628\u0631\u0646\u0627\u0645\u062c \u062a\u062f\u0631\u064a\u0628 \u0645\u0647\u0646\u064a", "\u0645\u0639\u0647\u062f \u062a\u0643\u0646\u0648\u0644\u0648\u062c\u064a\u0627 \u0627\u0644\u0645\u0639\u0644\u0648\u0645\u0627\u062a (ITI)",
         "\u0645\u0633\u0627\u0631 \u0627\u0644\u0645\u0635\u0627\u062f\u0631 \u0627\u0644\u0645\u0641\u062a\u0648\u062d\u0629. \u0627\u0644\u0645\u0633\u0627\u0631\u0627\u062a \u0627\u0644\u0648\u0638\u064a\u0641\u064a\u0629: \u0628\u0627\u0643 \u0625\u0646\u062f (PHP/Laravel) \u0648\u0641\u0648\u0644 \u0633\u062a\u0627\u0643 (MERN)."),
        ("2020 - 2024", "\u0628\u0643\u0627\u0644\u0648\u0631\u064a\u0648\u0633 \u0627\u0644\u062d\u0627\u0633\u0628\u0627\u062a \u0648\u0627\u0644\u0645\u0639\u0644\u0648\u0645\u0627\u062a", "\u062c\u0627\u0645\u0639\u0629 \u0643\u0641\u0631 \u0627\u0644\u0634\u064a\u062e",
         "\u0642\u0633\u0645 \u0639\u0644\u0648\u0645 \u0627\u0644\u062d\u0627\u0633\u0628\u060c \u0628\u062a\u0642\u062f\u064a\u0631 \u062c\u064a\u062f. \u0645\u0634\u0631\u0648\u0639 \u0627\u0644\u062a\u062e\u0631\u062c: \u0645\u0648\u0642\u0639 \u0644\u0644\u0628\u062d\u062b \u0639\u0646 \u0627\u0644\u062d\u0631\u0641\u064a\u064a\u0646\u060c \u0628\u062a\u0642\u062f\u064a\u0631 \u0645\u0645\u062a\u0627\u0632."),
    ],
    "skills_h": "\u0627\u0644\u0645\u0647\u0627\u0631\u0627\u062a",
    "skills": [
        ("\u0627\u0644\u062e\u0644\u0641", "PHP\u060c Laravel\u060c Node.js\u060c \u0648\u0627\u062c\u0647\u0627\u062a REST\u060c \u0645\u0635\u0627\u062f\u0642\u0629 Sanctum"),
        ("\u0627\u0644\u0648\u0627\u062c\u0647\u0629", "React\u060c Vue.js\u060c JavaScript\u060c TypeScript\u060c Nuxt 3\u060c HTML\u060c CSS\u060c Bootstrap"),
        ("\u0642\u0648\u0627\u0639\u062f \u0627\u0644\u0628\u064a\u0627\u0646\u0627\u062a", "MySQL\u060c PostgreSQL\u060c MongoDB"),
        ("\u0627\u0644\u0623\u062f\u0648\u0627\u062a", "Git\u060c GitHub\u060c GitHub Actions\u060c Docker\u060c Linux\u060c Postman"),
    ],
    "proj_h": "\u0645\u0634\u0627\u0631\u064a\u0639 \u0645\u062e\u062a\u0627\u0631\u0629",
    "projects": [
        ("Together - \u0623\u0647\u062f\u0627\u0641 \u0648\u0645\u0647\u0627\u0645 \u0648\u0623\u0635\u062f\u0642\u0627\u0621", "Laravel / React / MySQL / \u0623\u0646\u062f\u0631\u0648\u064a\u062f",
         "https://together-production-d4811d9c.up.railway.app/", None,
         "\u062a\u0637\u0628\u064a\u0642 \u0623\u0647\u062f\u0627\u0641 \u064a\u064f\u0642\u062f\u0651\u0645 \u0643\u062a\u0637\u0628\u064a\u0642 \u0648\u064a\u0628 \u0648\u0643\u062a\u0637\u0628\u064a\u0642 \u0623\u0646\u062f\u0631\u0648\u064a\u062f\u060c \u0628\u0627\u0644\u0625\u0646\u062c\u0644\u064a\u0632\u064a\u0629 \u0648\u0627\u0644\u0639\u0631\u0628\u064a\u0629 (RTL) \u0648\u0627\u0644\u0623\u0644\u0645\u0627\u0646\u064a\u0629. \u0627\u0644\u0647\u062f\u0641 \u064a\u064f\u0641\u0643\u0651\u0643 \u0625\u0644\u0649 \u0645\u0647\u0627\u0645 \u0644\u0647\u0627 \u062a\u0648\u0627\u0631\u064a\u062e\u060c \u0648\u0627\u0644\u0645\u0634\u0627\u0631\u0643\u0629 \u064a\u062e\u062a\u0627\u0631\u0647\u0627 \u0627\u0644\u0645\u0633\u062a\u062e\u062f\u0645 \u0644\u0643\u0644 \u0647\u062f\u0641."),
        ("Cafatria - \u0637\u0644\u0628\u0627\u062a \u0627\u0644\u0643\u0627\u0641\u062a\u064a\u0631\u064a\u0627", "PHP / MySQL / JavaScript / Bootstrap",
         "https://cafatria.onrender.com", "https://github.com/Abdelrhmannali/cafatria",
         "\u062c\u0627\u0646\u0628\u0627 \u0627\u0644\u0637\u0627\u0644\u0628 \u0648\u0627\u0644\u0645\u0633\u0626\u0648\u0644 \u0641\u064a \u0643\u0627\u0641\u062a\u064a\u0631\u064a\u0627 \u062c\u0627\u0645\u0639\u064a\u0629: \u0627\u0644\u0642\u0627\u0626\u0645\u0629 \u0648\u0627\u0644\u0633\u0644\u0629 \u0648\u0627\u0644\u0637\u0644\u0628\u0627\u062a \u0648\u0625\u062c\u0645\u0627\u0644\u064a\u0627\u062a \u0627\u0644\u0628\u064a\u0639\u060c \u0628\u0640PHP \u0645\u0643\u062a\u0648\u0628\u0629 \u064a\u062f\u0648\u064a\u064b\u0627."),
        ("\u0645\u062a\u062c\u0631 \u0634\u0637\u0631\u0646\u062c \u0625\u0644\u0643\u062a\u0631\u0648\u0646\u064a", "Laravel 13 / React / Vite / MySQL / Docker",
         "https://chess-store-deploy.onrender.com", "https://github.com/Abdelrhmannali/chess-e-commerce-store",
         "\u0648\u0627\u062c\u0647\u0629 \u0645\u062a\u062c\u0631 \u0648\u0644\u0648\u062d\u0629 \u062a\u062d\u0643\u0645 \u0639\u0644\u0649 API \u0648\u0627\u062d\u062f\u0629\u060c \u062f\u0627\u062e\u0644 Docker \u0648\u0645\u0646\u0634\u0648\u0631 \u0639\u0644\u0649 Render\u060c \u0639\u0631\u0628\u064a \u0623\u0648\u0644\u064b\u0627 \u0628\u062a\u062e\u0637\u064a\u0637 RTL."),
        ("\u0646\u0638\u0627\u0645 \u0625\u062f\u0627\u0631\u0629 \u0627\u0644\u0645\u0648\u0627\u0631\u062f \u0627\u0644\u0628\u0634\u0631\u064a\u0629", "Laravel 12 / React / MySQL / Sanctum",
         "https://hr-management-ui-hx0p.onrender.com", "https://github.com/Abdelrhmannali/HR-Management-System",
         "\u062d\u0636\u0648\u0631 \u0648\u0631\u0648\u0627\u062a\u0628 \u0648\u0635\u0644\u0627\u062d\u064a\u0627\u062a \u062d\u0633\u0628 \u0627\u0644\u062f\u0648\u0631 \u0644\u0634\u0631\u0643\u0629 \u0635\u063a\u064a\u0631\u0629\u060c \u0645\u0639 \u062a\u0635\u062f\u064a\u0631 CSV \u0648PDF. \u0645\u0634\u0631\u0648\u0639 \u0641\u0631\u064a\u0642 \u0645\u0646 \u062e\u0645\u0633\u0629."),
    ],
    "langs_h": "\u0627\u0644\u0644\u063a\u0627\u062a",
    "langs": "\u0627\u0644\u0639\u0631\u0628\u064a\u0629 (\u0644\u063a\u0629 \u0623\u0645) &middot; \u0627\u0644\u0625\u0646\u062c\u0644\u064a\u0632\u064a\u0629 (\u0645\u0633\u062a\u0648\u0649 \u0639\u0645\u0644 \u0645\u0647\u0646\u064a)",
}


def page(c):
    jobs = "".join(
        '<div class="job"><div class="job-head"><span class="job-title">%s</span>'
        '<span class="job-when">%s</span></div><div class="job-org">%s</div>'
        '<ul>%s</ul></div>' % (t, w, o, "".join("<li>%s</li>" % b for b in bl))
        for w, t, o, bl in c["jobs"])
    edu = "".join(
        '<div class="job"><div class="job-head"><span class="job-title">%s</span>'
        '<span class="job-when">%s</span></div><div class="job-org">%s</div><p>%s</p></div>' % (t, w, o, d)
        for w, t, o, d in c["edu"])
    skills = "".join('<div><b>%s</b>%s</div>' % (k, v) for k, v in c["skills"])
    projs = "".join(
        '<div class="proj"><b>%s</b> &mdash; %s<br>%s<div class="links"><a href="%s">%s</a>%s</div></div>' % (
            n, st, d, live, live, (' &middot; <a href="%s">%s</a>' % (code, code)) if code else "")
        for n, st, live, code, d in c["projects"])
    other_txt, other_href = c["other"]
    return """<!doctype html>
<html lang="%s" dir="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>%s</style>
</head>
<body>
<div class="page">
  <div class="top">
    <div>
      <h1>%s</h1>
      <p class="role">%s</p>
      <p class="contact">%s</p>
    </div>
    <div class="tools">
      <button type="button" onclick="window.print()">%s</button>
      <a href="%s" hreflang="%s">%s</a>
      <a href="%s">%s</a>
    </div>
  </div>
  <h2>%s</h2>
  <p>%s</p>
  <h2>%s</h2>
  %s
  <h2>%s</h2>
  %s
  <h2>%s</h2>
  <div class="grid">%s</div>
  <h2>%s</h2>
  %s
  <h2>%s</h2>
  <p>%s</p>
</div>
</body>
</html>
""" % (c["lang"], c["dir"], c["title"], c["role"], CSS, c["name"], c["role"], c["contact"],
       c["print"], other_href, "ar" if c["lang"] == "en" else "en", other_txt,
       "/en/" if c["lang"] == "en" else "/ar/", c["back"],
       c["summary_h"], c["summary"], c["exp_h"], jobs, c["edu_h"], edu,
       c["skills_h"], skills, c["proj_h"], projs, c["langs_h"], c["langs"])


os.makedirs(os.path.join(ROOT, "cv", "ar"), exist_ok=True)
open(os.path.join(ROOT, "cv", "index.html"), "w", encoding="utf-8").write(page(EN))
open(os.path.join(ROOT, "cv", "ar", "index.html"), "w", encoding="utf-8").write(page(AR))
print("cv pages written")
