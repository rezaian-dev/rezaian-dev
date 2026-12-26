from __future__ import annotations

from html import escape
from pathlib import Path
import shutil

from weasyprint import HTML

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT.parent / "public"
ASSETS = ROOT / "assets"

# The resume and portfolio intentionally share the same destinations.  In
# particular, client work never gains a source/repository link here.
PROJECTS = [
    {
        "key": "nayeri", "cover": "nayeri-club.jpg", "logo": "nayeri.png", "accent": "#8b5cf6",
        "fa": {"name": "نایری کلاب", "type": "Full-Stack · E-commerce", "desc": "ویترین ساعت لوکس با عضویت، سفارش، گارانتی و اپ اندروید."},
        "en": {"name": "Nayeri Club", "type": "Full-Stack · E-commerce", "desc": "Luxury watch storefront with membership, orders, warranty tracking and an Android app."},
        "chips": [("nextdotjs", "Next.js 16"), ("react", "React 19"), ("typescript", "TypeScript"), ("mongodb", "MongoDB"), ("betterauth", "Better Auth"), ("capacitor", "Capacitor")],
        "links": [("https://nayeri-club.vercel.app", "live")],
    },
    {
        "key": "doctor", "cover": "doctor-booking.jpg", "logo": "doctor.png", "accent": "#3b82f6",
        "fa": {"name": "دکتر رزرو", "type": "Production · Healthcare", "desc": "نوبت‌دهی پزشکی با تقویم جلالی، OTP، پنل مدیریت و تست Playwright."},
        "en": {"name": "Doctor Booking", "type": "Production · Healthcare", "desc": "Medical appointments with a Jalali calendar, OTP, admin dashboard and Playwright tests."},
        "chips": [("nextdotjs", "Next.js 16"), ("react", "React 19"), ("mongodb", "MongoDB"), ("redis", "Redis"), ("playwright", "Playwright")],
        "links": [("https://doctor-booking-dusky-nine.vercel.app", "live"), ("https://github.com/rezaian-dev/doctor-booking", "source")],
    },
    {
        "key": "kiana", "cover": "kiana-khorsand.jpg", "logo": "kiana.png", "accent": "#0d9488",
        "fa": {"name": "کیانا خرسند", "type": "Healthcare · PWA", "desc": "روان‌درمانی با رزرو جلالی، داشبورد کاربر/مدیر و PWA آفلاین."},
        "en": {"name": "Kiana Khorsand", "type": "Healthcare · PWA", "desc": "Psychotherapy platform with Jalali booking, user/admin dashboards and offline PWA support."},
        "chips": [("nextdotjs", "Next.js 16"), ("react", "React 19"), ("mongodb", "MongoDB"), ("betterauth", "Better Auth"), ("pwa", "PWA")],
        "links": [("https://kiana-khorsand.vercel.app", "live"), ("https://github.com/rezaian-dev/kiana-khorsand", "source")],
    },
    {
        "key": "malli", "cover": "malli-kids.jpg", "logo": "malli.png", "accent": "#a855f7",
        "fa": {"name": "ملی‌کیدز", "type": "E-commerce · RTL", "desc": "فروشگاه پوشاک کودک با حساب کاربری، سبد خرید و پنل مدیریت."},
        "en": {"name": "Malli Kids", "type": "E-commerce · RTL", "desc": "Children's clothing store with customer accounts, cart and an admin dashboard."},
        "chips": [("nextdotjs", "Next.js 16"), ("react", "React 19"), ("betterauth", "Better Auth"), ("mongodb", "MongoDB")],
        "links": [("https://mallikids.ir", "live")],
    },
    {
        "key": "saghfinoo", "cover": "saghfinoo.jpg", "logo": "saghfinoo.png", "accent": "#f97316",
        "fa": {"name": "سقفینو", "type": "Front-End · Real Estate", "desc": "املاک RTL با جست‌وجوی پیشرفته، آگهی چندمرحله‌ای و نقشه‌ی تعاملی."},
        "en": {"name": "Saghfinoo", "type": "Front-End · Real Estate", "desc": "RTL real-estate platform with advanced search, multi-step listings and an interactive map."},
        "chips": [("react", "React 18"), ("vite", "Vite"), ("mui", "MUI"), ("leaflet", "Leaflet")],
        "links": [("https://saghfinoo.netlify.app", "live"), ("https://github.com/rezaian-dev/saghfinoo", "source")],
    },
    {
        "key": "shopping", "cover": "shopping-cart.jpg", "logo": "shoppingcart.png", "accent": "#0ea5e9",
        "fa": {"name": "ShoppingCart", "type": "Open Source", "desc": "سبد خرید ماژولار با TypeScript strict و محاسبه‌ی لحظه‌ای جمع."},
        "en": {"name": "ShoppingCart", "type": "Open Source", "desc": "Modular shopping cart with strict TypeScript and real-time totals."},
        "chips": [("typescript", "TypeScript"), ("webpack", "Webpack"), ("bootstrap", "Bootstrap 5")],
        "links": [("https://rezaian-dev.github.io/shopping-cart-ts", "live"), ("https://github.com/rezaian-dev/shopping-cart-ts", "source")],
    },
]

BOOKS = [
    {"key": "ts", "cover": "ts-guide.jpg", "accent": "#c4b5fd", "dark": "#111827", "fa": ("TypeScript — مرجع پروژه‌محور", "۴۰ فصل", "از مدل ذهنی تایپ تا معماری Production؛ ۲۲۰ صفحه و پروژه‌های عملی."), "en": ("TypeScript — Project-Based Guide", "40 chapters", "From type mental models to production architecture; 220 pages and practical projects."), "links": [("https://rezaian-dev.github.io/typescript-persian-guide/", "read"), ("https://github.com/rezaian-dev/typescript-persian-guide", "source")]},
    {"key": "js", "cover": "js-guide.jpg", "accent": "#fde68a", "dark": "#1c1917", "fa": ("JavaScript ES2025", "۳۸ فصل", "از اسکوپ و closure تا event loop، امنیت و معماری Production."), "en": ("JavaScript ES2025", "38 chapters", "From scope and closures to the event loop, security and production architecture."), "links": [("https://rezaian-dev.github.io/javascript-persian-guide/", "read"), ("https://github.com/rezaian-dev/javascript-persian-guide", "source")]},
    {"key": "react", "cover": "react-guide.jpg", "accent": "#67e8f9", "dark": "#082f49", "fa": ("React 19.2 — راهنمای جامع", "۳۷ فصل", "از کامپوننت و هوک تا Suspense، Compiler و معماری UI."), "en": ("React 19.2 — Complete Guide", "37 chapters", "From components and hooks to Suspense, Compiler and UI architecture."), "links": [("https://rezaian-dev.github.io/react-19-persian-guide/", "read"), ("https://github.com/rezaian-dev/react-19-persian-guide", "source")]},
    {"key": "next", "cover": "next-guide.jpg", "accent": "#93c5fd", "dark": "#0f172a", "fa": ("Next.js 16 — راهنمای جامع", "۳۷ فصل", "App Router، Server Components، کش، تست، SEO و دیپلوی."), "en": ("Next.js 16 — Complete Guide", "37 chapters", "App Router, Server Components, caching, testing, SEO and deployment."), "links": [("https://rezaian-dev.github.io/nextjs-16-persian-guide/", "read"), ("https://github.com/rezaian-dev/nextjs-16-persian-guide", "source")]},
    {"key": "git", "cover": "git-guide.jpg", "accent": "#fdba74", "dark": "#292524", "fa": ("Git & GitHub 2026", "۳۶ فصل", "از commit DAG تا pull request، Actions و Copilot."), "en": ("Git & GitHub 2026", "36 chapters", "From commit DAG to pull requests, Actions and Copilot."), "links": [("https://rezaian-dev.github.io/git-github-persian-guide/", "read"), ("https://github.com/rezaian-dev/git-github-persian-guide", "source")]},
    {"key": "n8n", "cover": "n8n-guide.jpg", "accent": "#c4b5fd", "dark": "#1e1b4b", "fa": ("n8n — اتوماسیون قابل‌اعتماد", "۲۶ فصل", "workflowهای قابل‌اعتماد، API، deployment امن و کنترل AI."), "en": ("n8n — Reliable Automation", "26 chapters", "Reliable workflows, APIs, secure deployment and controlled AI."), "links": [("https://rezaian-dev.github.io/n8n-persian-guide/", "read"), ("https://github.com/rezaian-dev/n8n-persian-guide", "source")]},
]

DEV_BRIDGE = {
    "cover": "dev-bridge-cover.jpg", "accent": "#67e8f9", "dark": "#0f172a",
    "fa": ("Dev Bridge — از کد تا قرارداد", "۳۰ فصل · ۵۵ صفحه", "از مشتری‌یابی و قیمت‌گذاری تا قرارداد، مذاکره و تحویل حرفه‌ای."),
    "en": ("Dev Bridge — From Code to Contract", "30 chapters · 55 pages", "From finding clients and pricing to contracts, negotiation and professional delivery."),
    "links": [("https://rezaian-dev.github.io/dev-bridge/", "read"), ("https://github.com/rezaian-dev/dev-bridge", "source")],
}

TEXT = {
    "fa": {
        "title": "محمدرضا رضائیان — رزومه", "author": "محمدرضا رضائیان", "name": "محمدرضا رضائیان", "role": "مهندس فرانت‌اند", "tagline": "محصول‌های سریع، تمیز و قابل نگهداری؛ از ایده تا دیپلوی.",
        "profile_label": "PROFILE", "profile": "با بیش از ۳ سال تجربه، محصول‌های واقعی با React، Next.js و TypeScript می‌سازم؛ از ایده تا دیپلوی و تست. تمرکز من روی کد تمیز، Performance، دسترس‌پذیری و تجربه‌ی کامل فارسی/RTL است.",
        "stats": [("۳+", "سال تجربه"), ("۶", "پروژه با نسخه‌ی زنده"), ("۷", "راهنمای فنی فارسی"), ("۱۰۰", "امتیاز SEO")],
        "skills": "مهارت‌های کلیدی", "core": "CORE STACK", "selected": "پروژه‌های منتخب", "selected_en": "SELECTED WORK", "more": "پروژه‌های بیشتر", "more_en": "MORE WORK", "books": "تألیف و منابع فنی", "books_en": "PERSIAN HANDBOOKS", "education": "تحصیلات و زبان‌ها", "way": "نحوه‌ی کار من", "impact": "برجسته‌های فنی", "impact_en": "IMPACT & QUALITY",
        "frontend": "Frontend", "data": "State & Data", "backend": "Backend & Quality", "live": "نسخه‌ی زنده", "online": "نسخه‌ی آنلاین", "source": "سورس", "read": "مطالعه‌ی آنلاین",
        "degree": "کارشناسی", "school": "دانشکده‌ی فنی و حرفه‌ای شهید شمسی‌پور", "persian": "فارسی", "native": "زبان مادری", "english": "English", "intermediate": "متوسط · B1",
        "principles": [("علت را پیدا کن، بعد اصلاح کن", "قبل از وصله، ریشه‌ی مشکل را دنبال می‌کنم."), ("کیفیت را با عدد بسنج", "Lighthouse، تست و دسترس‌پذیری؛ نه فقط حس خوب."), ("وب فارسی را جدی بگیر", "RTL، تقویم جلالی و زمان تهران بخشی از محصول‌اند.")],
        "highlights": [("100", "امتیاز SEO", "دکتر رزرو · Lighthouse"), ("26", "API Route", "دکتر رزرو"), ("17", "فایل تست", "Playwright"), ("17", "هوک سفارشی", "سقفینو")],
        "location": "کرج، ایران", "availability": "آماده‌ی همکاری · ریموت یا حضوری", "page": "صفحه",
    },
    "en": {
        "title": "Mohammad Reza Rezaian — Resume", "author": "Mohammad Reza Rezaian", "name": "Mohammad Reza Rezaian", "role": "Front-End Engineer", "tagline": "Fast, clean and maintainable products — from idea to deployment.",
        "profile_label": "PROFILE", "profile": "Front-end engineer with 3+ years of experience building real products with React, Next.js and TypeScript — from idea to deployment and testing. I care about clean code, performance, accessibility and a complete Persian/RTL experience.",
        "stats": [("3+", "Years of experience"), ("6", "Live projects"), ("7", "Persian technical guides"), ("100", "SEO score")],
        "skills": "Core skills", "core": "CORE STACK", "selected": "Selected projects", "selected_en": "SELECTED WORK", "more": "More projects", "more_en": "MORE WORK", "books": "Technical writing & resources", "books_en": "PERSIAN HANDBOOKS", "education": "Education & languages", "way": "How I work", "impact": "Impact & quality", "impact_en": "IMPACT & QUALITY",
        "frontend": "Frontend", "data": "State & Data", "backend": "Backend & Quality", "live": "Live site", "online": "Live site", "source": "Source", "read": "Read online",
        "degree": "B.Sc.", "school": "Shahid Shamsipour Technical and Vocational College", "persian": "Persian", "native": "Native", "english": "English", "intermediate": "Intermediate · B1",
        "principles": [("Find the cause, then fix it", "I trace the root cause before applying a patch."), ("Measure quality", "Lighthouse, tests and accessibility — not just a good feeling."), ("Take the Persian web seriously", "RTL, Jalali calendars and Tehran time are part of the product.")],
        "highlights": [("100", "SEO score", "Doctor Booking · Lighthouse"), ("26", "API routes", "Doctor Booking"), ("17", "Test files", "Playwright"), ("17", "Custom hooks", "Saghfinoo")],
        "location": "Karaj, Iran", "availability": "Open to work · Remote or on-site", "page": "Page",
    },
}

CONTACT = [
    ("https://github.com/rezaian-dev", "github", "github.com/rezaian-dev", ""),
    ("https://rezaian-dev.vercel.app/fa", "portfolio", "rezaian-dev.vercel.app", ""),
    ("tel:+989018106646", "phone", "+98 901 810 6646", ""),
    ("mailto:mrezaian.dev@gmail.com", "gmail", "mrezaian.dev@gmail.com", ""),
    ("https://www.google.com/maps/search/?api=1&query=Karaj%2C%20Iran", "maps", None, "location"),
    ("https://t.me/rezaian_dev", "telegram", "t.me/rezaian_dev", ""),
    ("https://www.linkedin.com/in/mr-rezaian", "linkedin", "linkedin.com/in/mr-rezaian", ""),
    ("mailto:mrezaian.dev@gmail.com", "availability", None, "availability"),
]

SKILL_GROUPS = [
    ("frontend", "code", [("react", "React 19"), ("nextdotjs", "Next.js 16"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("tailwindcss", "Tailwind CSS"), ("shadcnui", "shadcn/ui"), ("mui", "MUI"), ("rtl", "RTL")]),
    ("data", "api", [("swr", "SWR"), ("reacthookform", "React Hook Form"), ("zod", "Zod"), ("mongodb", "MongoDB"), ("redis", "Redis")]),
    ("backend", "git", [("api", "API Routes"), ("express", "Express"), ("betterauth", "Better Auth"), ("capacitor", "Capacitor"), ("vite", "Vite"), ("playwright", "Playwright"), ("git", "Git")]),
]


def e(value: object) -> str:
    return escape(str(value), quote=True)


def icon(name: str) -> str:
    return f"assets/tech/{e(name)}.svg"


def chips_html(chips: list[tuple[str, str]], small: bool = False) -> str:
    return '<div class="chips' + (' small' if small else '') + '">' + ''.join(
        f'<span class="chip"><img alt="" src="{icon(icon_name)}"/>{e(label)}</span>' for icon_name, label in chips
    ) + '</div>'


def project_links_html(project: dict, t: dict) -> str:
    anchors = []
    single = len(project["links"]) == 1
    for href, kind in project["links"]:
        label = t["online"] if single and kind == "live" and t["online"] == "نسخه‌ی آنلاین" else t[kind]
        anchors.append(f'<a href="{e(href)}">{e(label)}</a>')
    if single:
        return '<table class="project-links"><tr><td colspan="2" class="online-only">' + anchors[0] + '</td></tr></table>'
    return '<table class="project-links"><tr><td>' + anchors[0] + '</td><td>' + anchors[1] + '</td></tr></table>'


def project_html(project: dict, index: int, locale: str) -> str:
    t = TEXT[locale]
    p = project[locale]
    return f'''<article class="project-card" style="--accent:{e(project['accent'])}">
      <div class="project-cover">
        <img class="project-cover-image" src="../public/images/projects/{e(project['cover'])}" alt=""/>
        <span class="project-shade"></span>
        <div class="project-cover-content">
          <img class="project-logo" src="assets/project-logos/{e(project['logo'])}" alt=""/>
          <div class="project-heading"><div class="project-name">{e(p['name'])}</div><div class="project-type">{e(p['type'])}</div></div>
        </div>
        <span class="project-index">{index:02d} / SELECTED</span>
      </div>
      <div class="project-body">
        <p class="project-desc">{e(p['desc'])}</p>
        {chips_html(project['chips'], small=True)}
        {project_links_html(project, t)}
      </div>
    </article>'''


def book_links_html(book: dict, t: dict) -> str:
    cells = []
    for href, kind in book['links']:
        label = t['read'] if kind == 'read' else t['source']
        cells.append(f'<td><a href="{e(href)}">{e(label)}</a></td>')
    return '<table class="book-links"><tr>' + ''.join(cells) + '</tr></table>'


def book_html(book: dict, locale: str, featured: bool = False) -> str:
    title, chapters, desc = book[locale]
    classes = 'book-card featured' if featured else 'book-card'
    return f'''<article class="{classes}" style="--book-accent:{e(book['accent'])};--book-dark:{e(book['dark'])}">
      <img class="book-cover" src="{'assets' if featured else '../public/images/projects'}/{e(book['cover'])}" alt=""/>
      <div class="book-info"><div class="book-title">{e(title)}</div><div class="book-chapters">{e(chapters)}</div><div class="book-desc">{e(desc)}</div>{book_links_html(book, TEXT[locale])}</div>
    </article>'''


def contact_html(locale: str) -> str:
    t = TEXT[locale]
    cells = []
    for href, kind, label, special in CONTACT:
        if special == 'location':
            label = t['location']
        elif special == 'availability':
            label = t['availability']
        asset_name = 'googlemaps' if kind == 'maps' else kind
        icon_src = f"assets/{asset_name}.svg" if kind not in {'portfolio', 'availability'} else ('assets/portfolio-mr.png' if kind == 'portfolio' else '')
        icon_html = f'<img alt="" src="{e(icon_src)}"/>' if icon_src else '<span class="status-dot"></span>'
        extra = ' rtl' if locale == 'fa' and (special in {'location', 'availability'} or kind == 'availability') else ''
        cells.append(f'<td><a class="contact-chip {kind}-bg" href="{e(href)}"><span class="contact-icon {kind}-bg">{icon_html}</span><span class="contact-label{extra}">{e(label)}</span></a></td>')
    return '<table class="contact-table" aria-label="Contact"><tr>' + ''.join(cells[:4]) + '</tr><tr>' + ''.join(cells[4:]) + '</tr></table>'


def section_head(title: str, en: str) -> str:
    return f'<div class="section-head"><div class="section-title">{e(title)}</div><div class="section-en">{e(en)}</div></div>'


def page_one(locale: str) -> str:
    t = TEXT[locale]
    projects = ''.join(f'<td class="project-cell">{project_html(p, i + 1, locale)}</td>' for i, p in enumerate(PROJECTS[:4]))
    # Two table rows keep the two-column project grid stable in WeasyPrint.
    project_rows = '<tr>' + ''.join(f'<td class="project-cell">{project_html(p, i + 1, locale)}</td>' for i, p in enumerate(PROJECTS[:2])) + '</tr><tr>' + ''.join(f'<td class="project-cell">{project_html(p, i + 3, locale)}</td>' for i, p in enumerate(PROJECTS[2:4])) + '</tr>'
    skill_cards = ''.join(f'<div class="skill-card"><h3><img alt="" src="{icon(icon_name)}"/>{e(t[key])}</h3>{chips_html(chips)}</div>' for key, icon_name, chips in SKILL_GROUPS)
    stats = ''.join(f'<div class="stat"><strong>{e(value)}</strong><span>{e(label)}</span></div>' for value, label in t['stats'])
    return f'''<section class="page page-one">
      <header class="hero"><img class="hero-bg" src="assets/header-3d-background.png" alt=""/><span class="hero-shade"></span>
        <div class="hero-top"><img class="portrait" src="assets/avatar-wide.jpg" alt="{e(t['name'])}"/><div class="identity"><div class="eyebrow">FRONT-END ENGINEER</div><h1>{e(t['name'])}</h1><div class="role"><span class="latin">React &amp; Next.js</span><span> · </span>{e(t['role'])}</div><div class="hero-tagline">{e(t['tagline'])}</div></div></div>
        {contact_html(locale)}
      </header>
      <section class="section profile-section"><div class="profile-row"><div class="summary-card"><div class="mini-label">{e(t['profile_label'])}</div><p>{e(t['profile'])}</p></div><div class="stats">{stats}</div></div></section>
      <section class="section">{section_head(t['skills'], t['core'])}<div class="skill-grid">{skill_cards}</div></section>
      <section class="section">{section_head(t['selected'], t['selected_en'])}<table class="project-grid" aria-label="{e(t['selected'])}">{project_rows}</table></section>
      <footer class="footer"><span class="page-number" dir="ltr">1 / 2</span></footer>
    </section>'''


def page_two(locale: str) -> str:
    t = TEXT[locale]
    more_rows = '<tr>' + ''.join(f'<td class="project-cell">{project_html(p, i + 5, locale)}</td>' for i, p in enumerate(PROJECTS[4:])) + '</tr>'
    book_rows = ''
    for start in (0, 3):
        book_rows += '<tr>' + ''.join(f'<td class="book-cell">{book_html(b, locale)}</td>' for b in BOOKS[start:start + 3]) + '</tr>'
    book_rows += f'<tr><td class="book-cell featured-book-cell" colspan="3">{book_html(DEV_BRIDGE, locale, featured=True)}</td></tr>'
    principles = ''.join(f'<div class="principle"><div class="principle-number">{i}</div><div><div class="principle-title">{e(title)}</div><div class="principle-text">{e(text)}</div></div></div>' for i, (title, text) in enumerate(t['principles'], 1))
    highlights = ''.join(f'<div class="highlight-card"><strong>{e(value)}</strong><span>{e(label)}</span><small>{e(note)}</small></div>' for value, label, note in t['highlights'])
    return f'''<section class="page page-two"><div class="page-two-topline"></div>
      <section class="section">{section_head(t['more'], t['more_en'])}<table class="project-grid" aria-label="{e(t['more'])}">{more_rows}</table></section>
      <section class="section">{section_head(t['books'], t['books_en'])}<table class="book-grid" aria-label="{e(t['books'])}">{book_rows}</table></section>
      <div class="bottom-row"><section class="bottom-card"><h3><img alt="" src="{icon('education')}"/>{e(t['education'])}</h3><div class="education-degree">{e(t['degree'])}</div><div class="education-school">{e(t['school'])}</div><div class="language-row"><div class="language-main"><div class="language-name">{e(t['persian'])}</div><div class="language-track"><div class="language-fill" style="width:100%"></div></div></div><div class="language-level">{e(t['native'])}</div></div><div class="language-row"><div class="language-main"><div class="language-name latin">{e(t['english'])}</div><div class="language-track"><div class="language-fill" style="width:65%"></div></div></div><div class="language-level">{e(t['intermediate'])}</div></div></section>
      <section class="bottom-card"><h3><img alt="" src="{icon('code')}"/>{e(t['way'])}</h3>{principles}</section></div>
      <section class="section">{section_head(t['impact'], t['impact_en'])}<div class="highlight-grid">{highlights}</div></section>
      <footer class="footer"><span class="page-number" dir="ltr">2 / 2</span></footer>
    </section>'''


CSS = r'''
@font-face { font-family: Vazirmatn; src: url("../src/fonts/Vazirmatn.woff2") format("woff2"); font-weight: 100 900; }
@font-face { font-family: Inter; src: url("../src/fonts/Inter.woff2") format("woff2"); font-weight: 100 900; }
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { color: #172033; background: #f5f7fb; font-family: Vazirmatn, Inter, sans-serif; font-size: 8pt; line-height: 1.55; }
html[lang="en"] body { font-family: Inter, Vazirmatn, sans-serif; }
a { color: inherit; text-decoration: none; }
.latin { font-family: Inter, Vazirmatn, sans-serif; direction: ltr; unicode-bidi: isolate; }
.page { width: 210mm; height: 297mm; padding: 8mm 11mm 10mm; position: relative; overflow: hidden; page-break-after: always; background: #f5f7fb; }
.page:last-child { page-break-after: auto; }
.hero { height: 59mm; padding: 4mm; border-radius: 4mm; position: relative; overflow: hidden; color: #fff; background: #0b1024; box-shadow: 0 2mm 5mm rgba(15,23,42,.16); }
.hero-bg, .hero-shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.hero-bg { object-fit: cover; opacity: .72; }
.hero-shade { background: linear-gradient(90deg,rgba(7,12,28,.28),rgba(7,12,28,.68)); }
.hero-top { position: relative; z-index: 1; display: flex; direction: ltr; align-items: center; gap: 4mm; height: 28mm; }
.portrait { width: 23mm; height: 23mm; flex: none; border-radius: 50%; object-fit: cover; object-position: center 30%; border: .8mm solid #a5b4fc; box-shadow: 0 0 0 1mm rgba(99,102,241,.25); }
.identity { flex: 1; min-width: 0; }
[dir="rtl"] .identity { text-align: right; }
[dir="ltr"] .identity { text-align: left; }
.eyebrow { font-family: Inter, sans-serif; direction: ltr; font-size: 5.8pt; font-weight: 700; letter-spacing: 1.3pt; color: #67e8f9; }
h1 { margin: .8mm 0 .5mm; font-size: 19pt; line-height: 1.2; font-weight: 800; letter-spacing: -.3pt; }
.role { color: #e0e7ff; font-size: 8pt; }
.role .latin { color: #67e8f9; font-weight: 700; }
.hero-tagline { margin-top: 1mm; color: #c7d2fe; font-size: 6.2pt; }
.contact-table { position: relative; z-index: 1; width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 1.5mm; margin: 2mm -1.5mm 0; direction: ltr; }
.contact-table td { width: 25%; padding: 0; vertical-align: top; }
.contact-chip { display: block; height: 8mm; padding: 1mm 1.3mm; border: .22mm solid rgba(255,255,255,.22); border-radius: 2mm; background: rgba(15,23,42,.55); color: #fff; white-space: nowrap; }
.contact-icon { display: inline-block; width: 5mm; height: 5mm; border-radius: 1.4mm; text-align: center; line-height: 5mm; vertical-align: middle; margin-right: 1mm; }
.contact-icon img { width: 3.2mm; height: 3.2mm; vertical-align: middle; }
.contact-label { display: inline-block; vertical-align: middle; font-family: Inter, Vazirmatn, sans-serif; direction: ltr; text-align: left; font-size: 4.8pt; }
.contact-label.rtl { font-family: Vazirmatn, sans-serif; direction: rtl; text-align: right; font-size: 5.2pt; }
.github-bg { background: #24292f; } .linkedin-bg { background: #0a66c2; } .telegram-bg { background: #26a5e4; } .gmail-bg { background: #ea4335; } .maps-bg { background: #4285f4; } .portfolio-bg { background: #eef2ff; } .phone-bg { background: #6366f1; }
.availability { background: rgba(16,185,129,.18); border-color: rgba(52,211,153,.42); }
.status-dot { display: inline-block; width: 2mm; height: 2mm; border-radius: 50%; background: #34d399; vertical-align: middle; margin-right: 1mm; }
.section { margin-top: 3mm; }
.section-head { display: flex; align-items: center; justify-content: space-between; margin-bottom: 2mm; }
.section-title { display: flex; align-items: center; font-size: 10.5pt; font-weight: 800; color: #1e293b; }
.section-title::before { content: ""; width: 1mm; height: 5mm; margin-left: 1.7mm; border-radius: 2mm; background: linear-gradient(#6366f1,#22d3ee); }
.section-en { font-family: Inter, sans-serif; direction: ltr; font-size: 5.2pt; font-weight: 700; letter-spacing: 1pt; color: #94a3b8; }
.profile-row { display: flex; align-items: stretch; direction: rtl; }
[dir="ltr"] .profile-row { direction: ltr; }
.summary-card { width: 62%; padding: 2.5mm 3mm; border: .22mm solid #dbe4f0; border-radius: 3mm; background: linear-gradient(135deg,#fff,#eef2ff); }
.mini-label { font-family: Inter, sans-serif; direction: ltr; text-align: right; font-size: 5.2pt; font-weight: 700; letter-spacing: 1pt; color: #6366f1; }
.summary-card p { margin: .8mm 0 0; color: #475569; font-size: 6.6pt; line-height: 1.65; }
.stats { width: 36%; display: grid; grid-template-columns: 1fr 1fr; gap: 2mm; margin-right: 2mm; }
[dir="ltr"] .stats { margin-right: 0; margin-left: 2mm; }
.stat { height: 12mm; padding: 1.2mm; border: .22mm solid #dbe4f0; border-radius: 2.5mm; background: #fff; text-align: center; }
.stat strong { display: block; font-family: Inter, Vazirmatn, sans-serif; direction: ltr; font-size: 12pt; line-height: 1; color: #4f46e5; }
.stat span { display: block; margin-top: .6mm; color: #64748b; font-size: 5.2pt; }
.skill-grid { display: flex; gap: 3mm; }
.skill-card { width: 32.2%; height: 34mm; padding: 2.2mm; border: .22mm solid #dbe4f0; border-radius: 3mm; background: #fff; }
.skill-card h3 { margin: 0 0 1.4mm; display: flex; align-items: center; justify-content: center; direction: ltr; font-family: Inter, Vazirmatn, sans-serif; font-size: 6.8pt; color: #334155; }
.skill-card h3 img { width: 3.2mm; height: 3.2mm; margin-right: 1mm; }
.chips { display: flex; flex-wrap: wrap; gap: .8mm; justify-content: center; direction: ltr; }
.chip { display: inline-flex; align-items: center; justify-content: center; min-height: 4.5mm; padding: .35mm 1mm; border: .2mm solid #e2e8f0; border-radius: 4mm; background: #f8fafc; color: #475569; font-family: Inter, Vazirmatn, sans-serif; direction: ltr; font-size: 4.8pt; line-height: 1.2; white-space: nowrap; }
.chip img { width: 2.3mm; height: 2.3mm; margin-right: .6mm; }
.project-grid, .book-grid { width: 100%; table-layout: fixed; border-collapse: collapse; }
.project-cell { width: 50%; padding: 0 1.2mm 2mm; vertical-align: top; }
.project-card { height: 60mm; overflow: hidden; border: .22mm solid #dbe4f0; border-radius: 3mm; background: #fff; box-shadow: 0 1mm 2.5mm rgba(30,41,59,.07); }
.project-cover { height: 19.5mm; position: relative; overflow: hidden; background: #172033; }
.project-cover-image, .project-shade { position: absolute; inset: 0; width: 100%; height: 100%; }
.project-cover-image { object-fit: cover; opacity: .3; filter: brightness(.65) saturate(.75); }
.project-shade { background: linear-gradient(135deg,rgba(7,12,28,.28),rgba(7,12,28,.62)); }
.project-cover-content { position: relative; z-index: 2; display: flex; align-items: center; gap: 2mm; height: 100%; padding: 2mm 2.5mm; }
.project-logo { width: 8mm; height: 8mm; flex: none; object-fit: contain; border: .22mm solid rgba(255,255,255,.5); border-radius: 2mm; background: #fff; }
.project-heading { flex: 1; min-width: 0; }
.project-name { color: #fff; font-size: 8.5pt; font-weight: 800; line-height: 1.2; }
.project-type { display: inline-block; margin-top: .5mm; padding: .25mm 1mm; border-radius: 3mm; color: #fff; background: rgba(255,255,255,.18); font-family: Inter, Vazirmatn, sans-serif; direction: ltr; font-size: 4.5pt; }
.project-index { position: absolute; z-index: 2; bottom: 1mm; left: 2.5mm; direction: ltr; color: rgba(255,255,255,.75); font-family: Inter, sans-serif; font-size: 4pt; font-weight: 700; letter-spacing: .6pt; }
.project-body { height: 39.5mm; padding: 2mm 2.5mm; display: flex; flex-direction: column; }
.project-desc { height: 10mm; margin: 0 0 1mm; color: #475569; font-size: 6.3pt; line-height: 1.45; overflow: hidden; }
.project-body .chips { height: 9mm; justify-content: flex-start; overflow: hidden; }
.project-body .chip { min-height: 4mm; padding: .25mm .8mm; font-size: 4.3pt; }
.project-body .chip img { width: 2mm; height: 2mm; }
.project-links { width: 100%; table-layout: fixed; border-collapse: collapse; margin-top: auto; border-top: .2mm solid #edf2f7; }
.project-links td { padding-top: .8mm; vertical-align: middle; }
.project-links td:first-child { text-align: right; } .project-links td:last-child { text-align: left; }
.project-links a { color: var(--accent); font-size: 5.1pt; font-weight: 700; }
.project-links a::after { content: " ↗"; font-family: Inter, sans-serif; direction: ltr; }
.project-links .online-only { text-align: right !important; }
.page-two-topline { height: .8mm; margin-bottom: 2mm; border-radius: 2mm; background: linear-gradient(90deg,#6366f1,#22d3ee,transparent); }
.book-cell { width: 33.333%; padding: 0 1mm 2mm; vertical-align: top; }
.book-card { height: 34mm; padding: 2mm; display: flex; gap: 2mm; overflow: hidden; border: .22mm solid rgba(148,163,184,.35); border-radius: 3mm; background: linear-gradient(135deg,var(--book-dark),#1e1b4b); color: #fff; }
.book-cover { width: 14mm; height: 21mm; flex: none; object-fit: cover; border: .25mm solid rgba(255,255,255,.4); border-radius: 1.2mm; }
.book-info { flex: 1; min-width: 0; }
.book-title { color: #fff; font-size: 5.7pt; font-weight: 800; line-height: 1.3; }
.book-chapters { margin-top: .4mm; color: var(--book-accent); font-size: 4.9pt; font-weight: 700; }
.book-desc { height: 8mm; margin-top: .5mm; color: #cbd5e1; font-size: 5pt; line-height: 1.35; overflow: hidden; }
.book-links { width: 100%; table-layout: fixed; border-collapse: collapse; margin-top: .5mm; }
.book-links td { padding: 0; }
.book-links a { color: #a5f3fc; font-size: 4.4pt; line-height: 1.3; }
.book-links a::after { content: " ↗"; font-family: Inter, sans-serif; direction: ltr; }
.featured-book-cell { width: 100% !important; padding: 0 0 2mm !important; }
.book-card.featured { height: 30mm; background: linear-gradient(110deg,#0f172a,#164e63 58%,#4f46e5); }
.book-card.featured .book-cover { width: 16mm; height: 22mm; }
.book-card.featured .book-title { font-size: 6.4pt; }
.book-card.featured .book-desc { height: 6mm; }
.bottom-row { display: flex; justify-content: space-between; gap: 3mm; margin-top: 2mm; }
.bottom-card { width: 49%; min-height: 41mm; padding: 2.5mm 3mm; border: .22mm solid #dbe4f0; border-radius: 3mm; background: #fff; }
.bottom-card h3 { margin: 0 0 1.2mm; display: flex; align-items: center; font-size: 8pt; color: #1e293b; }
.bottom-card h3 img { width: 3.5mm; height: 3.5mm; margin-right: 1.2mm; }
.education-degree { color: #4f46e5; font-size: 7pt; font-weight: 800; }
.education-school { margin-top: .5mm; color: #64748b; font-size: 5.8pt; }
.language-row { display: flex; align-items: center; justify-content: space-between; gap: 2mm; margin-top: 1.2mm; }
.language-main { flex: 1; }
.language-name { font-size: 6pt; font-weight: 700; }
.language-level { color: #64748b; font-size: 5pt; white-space: nowrap; }
.language-track { height: 1.1mm; margin-top: .5mm; border-radius: 2mm; background: #e2e8f0; overflow: hidden; }
.language-fill { height: 100%; border-radius: 2mm; background: linear-gradient(90deg,#6366f1,#22d3ee); }
.principle { display: flex; align-items: flex-start; margin-top: 1.2mm; }
.principle:first-of-type { margin-top: 0; }
.principle-number { width: 4.5mm; height: 4.5mm; flex: none; margin-right: 1.3mm; border-radius: 50%; background: #eef2ff; color: #4f46e5; text-align: center; line-height: 4.5mm; font-family: Inter, sans-serif; font-size: 5pt; font-weight: 800; }
.principle-title { font-size: 5.8pt; font-weight: 800; color: #334155; }
.principle-text { color: #64748b; font-size: 5pt; line-height: 1.4; }
.highlight-grid { display: flex; justify-content: space-between; gap: 2mm; }
.highlight-card { width: 24%; min-height: 25mm; padding: 2mm 1.2mm; border: .22mm solid #dbe4f0; border-radius: 3mm; background: linear-gradient(135deg,#fff,#eef2ff); text-align: center; }
.highlight-card strong { display: block; font-family: Inter, Vazirmatn, sans-serif; direction: ltr; font-size: 13pt; line-height: 1; color: #4f46e5; }
.highlight-card span { display: block; margin-top: .6mm; color: #475569; font-size: 5.3pt; font-weight: 700; }
.highlight-card small { display: block; margin-top: .4mm; color: #94a3b8; font-size: 4.6pt; }
.footer { position: absolute; bottom: 4mm; left: 11mm; right: 11mm; text-align: center; }
.page-number { display: inline-block; direction: ltr; unicode-bidi: isolate; padding: .5mm 2mm; border: .2mm solid #dbe4f0; border-radius: 4mm; background: #fff; color: #64748b; font-size: 6pt; }
'''


def document(locale: str) -> str:
    t = TEXT[locale]
    direction = 'rtl' if locale == 'fa' else 'ltr'
    return f'''<!DOCTYPE html><html dir="{direction}" lang="{locale}"><head><meta charset="utf-8"/><meta name="author" content="{e(t['author'])}"/><meta name="description" content="{e(t['title'])}"/><title>{e(t['title'])}</title><style>{CSS}</style></head><body>{page_one(locale)}{page_two(locale)}</body></html>'''


def main() -> None:
    PUBLIC.mkdir(parents=True, exist_ok=True)
    outputs = {
        'fa': PUBLIC / 'MohammadReza_Rezaian_Resume_FA.pdf',
        'en': PUBLIC / 'MohammadReza_Rezaian_Resume_EN.pdf',
    }
    for locale, output in outputs.items():
        html = document(locale)
        html_path = ROOT / f'resume-{locale}.html'
        html_path.write_text(html, encoding='utf-8')
        HTML(string=html, base_url=str(ROOT) + '/').write_pdf(str(output))
        # Keep the original public URL working for existing bookmarks.
        if locale == 'fa':
            shutil.copyfile(output, PUBLIC / 'MohammadReza_Rezaian_Resume.pdf')
        print(locale, output, output.stat().st_size)


if __name__ == '__main__':
    main()
