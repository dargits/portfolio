"""Generate index.html (vi) and en/index.html from one template.

Edit the TEXT dictionary, then run:  python3 build.py
"""
import html
import json
from pathlib import Path

SITE = "https://shyit.id.vn"
EMAIL = "imshydev@gmail.com"
GITHUB = "https://github.com/dargits"

ICON = {
    "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.6 2.4 1.1 3 .9.1-.7.4-1.1.6-1.4-2.2-.3-4.6-1.1-4.6-5a3.9 3.9 0 0 1 1-2.7 3.6 3.6 0 0 1 .1-2.7s.8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1a3.6 3.6 0 0 1 .1 2.7 3.9 3.9 0 0 1 1 2.7c0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 5h20v14H2zm2 2v.5l8 5 8-5V7l-8 5z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l7 7-1.4 1.4L13 8.8V20h-2V8.8l-4.6 4.6L5 12z"/></svg>',
    "down": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4h2v11.2l4.6-4.6L19 12l-7 7-7-7 1.4-1.4 4.6 4.6z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></svg>',
}

TEXT = {
    "vi": {
        "lang": "vi", "locale": "vi_VN", "path": "/", "other": "/en/", "other_label": "EN",
        "title": "Bàn Hữu Sự — Web Developer | Portfolio",
        "desc": "Portfolio của Bàn Hữu Sự, sinh viên năm cuối CNTT tại ICTU (Thái Nguyên): dự án web, tự động hóa trình duyệt với Playwright và tìm hiểu bảo mật web.",
        "skip": "Bỏ qua tới nội dung",
        "nav": [("#du-an", "Dự án"), ("#ai", "Cách làm việc"), ("#ky-nang", "Kỹ năng"), ("#hanh-trinh", "Hành trình"), ("#lien-he", "Liên hệ")],
        "menu_label": "Mở menu",
        "badge": "Đang tìm cơ hội thực tập",
        "h1_a": "Xin chào, mình là", "h1_b": "Bàn Hữu Sự",
        "lead": "Sinh viên năm cuối ngành Công nghệ thông tin tại ICTU. Mình thích làm web, tự động hóa trình duyệt và đang tìm hiểu bảo mật web. Các dự án bên dưới mình làm cùng AI coding agent, còn phần yêu cầu, review, kiểm thử, triển khai và sửa lỗi là việc của mình.",
        "cta_projects": "Xem dự án", "cta_mail": "Gửi email",
        "where": "Thái Nguyên, Việt Nam",
        "facts": [("3.66/4.0", "GPA tại ICTU"), ("Giải Ba", "ICTU Online Judge 2024"), ("2 sản phẩm", "đang chạy thật trên AWS"), ("6/2026", "bắt đầu thực tập tại CodeGym")],
        "proj_eyebrow": "Dự án", "proj_h2": "Những gì mình đã làm",
        "proj_sub": "Cả ba dự án đều có mã nguồn công khai trên GitHub. Hai sản phẩm đầu đang chạy thật trên AWS EC2.",
        "projects": [
            {
                "name": "WebSec Check", "meta": "Dự án cá nhân · 12/2026",
                "img": "websec-home.webp", "alt": "Trang chủ WebSec Check",
                "points": [
                    "Công cụ dùng Playwright mở website bằng Chromium thật và chấm điểm cấu hình bảo mật A–F: HTTPS, security header, cookie, mixed content, kèm cấu hình gợi ý để sửa.",
                    "Trang kiểm tra rò rỉ IP qua WebRTC, múi giờ và báo cáo dấu vân tay trình duyệt, chạy hoàn toàn phía trình duyệt người dùng.",
                    "Tìm hiểu và áp dụng chống SSRF nhiều lớp; tự cấu hình AppArmor và seccomp để chạy Chromium có sandbox trong Docker.",
                    "Tự deploy lên AWS EC2 qua GitHub Actions và OIDC, tự debug các lỗi khi triển khai.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2", "GitHub Actions"],
                "links": [("Xem trực tiếp", "https://websec.shyit.id.vn/vi"), ("Mã nguồn", "https://github.com/dargits/websec-check")],
            },
            {
                "name": "StayAway (Roomi)", "meta": "Dự án nhóm · Thực tập tại CodeGym · 2026",
                "img": None, "placeholder": "PMS", "placeholder_text": "Hệ thống quản lý cơ sở lưu trú",
                "points": [
                    "Tham gia xây dựng hệ thống quản lý khách sạn, homestay: đặt phòng và kiểm tra trùng lịch, check-in/out, hóa đơn, housekeeping, báo cáo doanh thu.",
                    "Phân quyền 5 vai trò kiểm tra phía server, che CCCD/SĐT theo quyền, xác thực bằng session token lưu phía server.",
                    "Tự cấu hình Docker, CI/CD GitHub Actions và triển khai lên AWS EC2 với HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot", "MySQL", "React", "TypeScript", "Docker", "AWS EC2"],
                "links": [("Xem trực tiếp", "https://stay.shyit.id.vn"), ("Mã nguồn", "https://github.com/dargits/roomi")],
            },
            {
                "name": "Nexturl", "meta": "Dự án cá nhân · 5/2026 – 7/2026",
                "img": None, "placeholder": "/x7Kp2a", "placeholder_text": "Rút gọn và quản lý URL",
                "points": [
                    "REST API tạo link rút gọn, chuyển hướng và quản lý link theo người dùng; token lưu trên Redis.",
                    "Thống kê lượt click theo IP và quốc gia, đồng bộ số liệu từ Redis sang MySQL mỗi 5 phút.",
                ],
                "tags": ["Java 17", "Spring Boot", "Redis", "MySQL", "Docker"],
                "links": [("Xem trực tiếp", "https://nexturrl.vercel.app/"), ("Mã nguồn", "https://github.com/dargits/nexturl")],
            },
        ],
        "ai_eyebrow": "Cách làm việc", "ai_h2": "Làm cùng AI, nhưng tự chịu trách nhiệm",
        "ai_sub": "Mình dùng AI coding agent (Antigravity, Claude) để viết phần lớn code. Điều mình học được nhiều nhất là cách đặt yêu cầu rõ ràng, đọc hiểu và kiểm tra lại những gì AI viết.",
        "ai_left_h": "Phần mình làm",
        "ai_left": ["Viết yêu cầu chi tiết, chia việc thành từng mốc", "Review code, đặc biệt các phần liên quan bảo mật", "Chạy test, kiểm tra trên server thật trước khi merge", "Tự triển khai, đọc log và sửa lỗi khi sản phẩm chạy"],
        "ai_right_h": "Vài lỗi mình đã tự xử lý",
        "ai_right": ["GitHub OIDC bị từ chối vì định dạng sub mới có ID", "Chromium không chạy với sandbox do AppArmor trên Ubuntu 26.04", "Server hết dung lượng ổ đĩa khi pull Docker image", "App nhận sai IP người dùng vì cấu hình proxy trong Docker"],
        "skills_eyebrow": "Kỹ năng", "skills_h2": "Công nghệ mình đã dùng",
        "skills": [
            ("Frontend", "cơ bản", ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Tailwind CSS"]),
            ("Backend", "", ["Java", "Spring Boot", "PHP", "Node.js/Express (cơ bản)", "REST API"]),
            ("Tự động hóa & kiểm thử", "", ["Playwright", "JUnit 5", "Mockito", "Vitest"]),
            ("Bảo mật web", "đang tìm hiểu", ["OWASP Top 10", "SSRF", "XSS", "Security headers", "RBAC"]),
            ("Hạ tầng", "", ["Linux", "Docker", "Nginx", "GitHub Actions", "AWS EC2"]),
            ("Dữ liệu & công cụ", "", ["MySQL", "Redis", "Git", "Postman", "Jira"]),
        ],
        "journey_eyebrow": "Hành trình", "journey_h2": "Học tập và kinh nghiệm",
        "journey": [
            ("6/2026 – nay", "Thực tập sinh Web Backend · CodeGym", "Phát triển dự án StayAway theo nhóm, làm việc với Git flow, Jira và pull request."),
            ("2023 – 2027", "Đại học Công nghệ Thông tin và Truyền thông (ICTU)", "Ngành Công nghệ thông tin, GPA 3.66/4.0. Giải Ba ICTU Online Judge 2024."),
        ],
        "contact_h2": "Cùng làm việc nhé?",
        "contact_p": "Mình đang tìm cơ hội thực tập Web Developer / Automation tại Thái Nguyên. Rất vui được nhận email của bạn.",
        "footer_left": "© {year} Bàn Hữu Sự",
        "footer_right": "Trang tĩnh HTML/CSS, lưu trên GitHub Pages",
        "top": "Lên đầu trang",
    },
    "en": {
        "lang": "en", "locale": "en_US", "path": "/en/", "other": "/", "other_label": "VI",
        "title": "Ban Huu Su — Web Developer | Portfolio",
        "desc": "Portfolio of Ban Huu Su, a final-year IT student at ICTU (Thai Nguyen, Vietnam): web projects, browser automation with Playwright and learning web security.",
        "skip": "Skip to content",
        "nav": [("#projects", "Projects"), ("#ai", "How I work"), ("#skills", "Skills"), ("#journey", "Journey"), ("#contact", "Contact")],
        "menu_label": "Open menu",
        "badge": "Looking for an internship",
        "h1_a": "Hi, I'm", "h1_b": "Ban Huu Su",
        "lead": "Final-year Information Technology student at ICTU, Vietnam. I enjoy building web apps and browser automation, and I'm learning web security. I build my projects together with AI coding agents; writing the requirements, reviewing, testing, deploying and fixing issues is my job.",
        "cta_projects": "See projects", "cta_mail": "Email me",
        "where": "Thai Nguyen, Vietnam",
        "facts": [("3.66/4.0", "GPA at ICTU"), ("3rd prize", "ICTU Online Judge 2024"), ("2 products", "running live on AWS"), ("06/2026", "started internship at CodeGym")],
        "proj_eyebrow": "Projects", "proj_h2": "Things I've built",
        "proj_sub": "All three projects are open source on GitHub. The first two are running live on AWS EC2.",
        "projects": [
            {
                "name": "WebSec Check", "meta": "Personal project · Dec 2026",
                "img": "websec-home-en.webp", "alt": "WebSec Check home page",
                "points": [
                    "A tool that opens a website in real Chromium with Playwright and grades its security configuration A–F: HTTPS, security headers, cookies, mixed content, with suggested fixes.",
                    "Pages that check WebRTC IP leaks, timezone consistency and browser fingerprinting, running entirely in the visitor's browser.",
                    "Learned and applied multi-layer SSRF protection; configured AppArmor and seccomp to run Chromium with its sandbox inside Docker.",
                    "Deployed to AWS EC2 with GitHub Actions and OIDC, and debugged the deployment issues myself.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2", "GitHub Actions"],
                "links": [("Live demo", "https://websec.shyit.id.vn/en"), ("Source code", "https://github.com/dargits/websec-check")],
            },
            {
                "name": "StayAway (Roomi)", "meta": "Team project · Internship at CodeGym · 2026",
                "img": None, "placeholder": "PMS", "placeholder_text": "Property management system",
                "points": [
                    "Helped build a management system for hotels and homestays: bookings with overlap checks, check-in/out, invoices, housekeeping, revenue reports.",
                    "Five roles checked on the server, masking of ID card and phone numbers by role, server-side session tokens.",
                    "Set up Docker, GitHub Actions CI/CD and deployment to AWS EC2 with HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot", "MySQL", "React", "TypeScript", "Docker", "AWS EC2"],
                "links": [("Live demo", "https://stay.shyit.id.vn"), ("Source code", "https://github.com/dargits/roomi")],
            },
            {
                "name": "Nexturl", "meta": "Personal project · May – Jul 2026",
                "img": None, "placeholder": "/x7Kp2a", "placeholder_text": "URL shortener and manager",
                "points": [
                    "REST API to create short links, redirect and manage links per user; tokens stored in Redis.",
                    "Click statistics by IP and country, synced from Redis to MySQL every 5 minutes.",
                ],
                "tags": ["Java 17", "Spring Boot", "Redis", "MySQL", "Docker"],
                "links": [("Live demo", "https://nexturrl.vercel.app/"), ("Source code", "https://github.com/dargits/nexturl")],
            },
        ],
        "ai_eyebrow": "How I work", "ai_h2": "Working with AI, owning the result",
        "ai_sub": "I use AI coding agents (Antigravity, Claude) to write most of the code. What I learned most is how to give clear requirements and how to read and verify what the AI writes.",
        "ai_left_h": "My part",
        "ai_left": ["Write detailed requirements and split work into milestones", "Review code, especially security-related parts", "Run tests and check on the real server before merging", "Deploy, read logs and fix issues in production"],
        "ai_right_h": "Some issues I fixed myself",
        "ai_right": ["GitHub OIDC rejected because of the new ID-based sub claim", "Chromium failing to start with its sandbox under AppArmor on Ubuntu 26.04", "Server running out of disk while pulling Docker images", "Wrong client IP because of the proxy setup inside Docker"],
        "skills_eyebrow": "Skills", "skills_h2": "Technologies I've used",
        "skills": [
            ("Frontend", "basic", ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Tailwind CSS"]),
            ("Backend", "", ["Java", "Spring Boot", "PHP", "Node.js/Express (basic)", "REST API"]),
            ("Automation & testing", "", ["Playwright", "JUnit 5", "Mockito", "Vitest"]),
            ("Web security", "learning", ["OWASP Top 10", "SSRF", "XSS", "Security headers", "RBAC"]),
            ("Infrastructure", "", ["Linux", "Docker", "Nginx", "GitHub Actions", "AWS EC2"]),
            ("Data & tools", "", ["MySQL", "Redis", "Git", "Postman", "Jira"]),
        ],
        "journey_eyebrow": "Journey", "journey_h2": "Education and experience",
        "journey": [
            ("Jun 2026 – now", "Web Backend Intern · CodeGym", "Building the StayAway project in a team with Git flow, Jira and pull requests."),
            ("2023 – 2027", "University of Information and Communication Technology (ICTU)", "Information Technology, GPA 3.66/4.0. Third prize, ICTU Online Judge 2024."),
        ],
        "contact_h2": "Let's work together?",
        "contact_p": "I'm looking for a Web Developer / Automation internship in Thai Nguyen. I'd be happy to hear from you.",
        "footer_left": "© {year} Ban Huu Su",
        "footer_right": "Static HTML/CSS site hosted on GitHub Pages",
        "top": "Back to top",
    },
}

e = html.escape


def project_html(p, base):
    if p.get("img"):
        shot = f'<div class="shot"><img src="{base}assets/img/{p["img"]}" alt="{e(p["alt"])}" width="1200" height="744" loading="lazy" decoding="async"></div>'
    else:
        shot = f'<div class="shot empty"><span class="big">{e(p["placeholder"])}</span><span>{e(p["placeholder_text"])}</span></div>'
    points = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in p["tags"])
    links = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(l)} ↗</a>' for l, u in p["links"])
    return f'''<article class="card project reveal">{shot}<div class="body"><h3>{e(p["name"])}</h3><p class="meta">{e(p["meta"])}</p><ul>{points}</ul><div class="tags">{tags}</div><div class="links">{links}</div></div></article>'''


def page(t):
    base = "/"
    ids = [a[1:] for a, _ in t["nav"]]
    nav = "".join(f'<li><a href="{a}">{e(l)}</a></li>' for a, l in t["nav"])
    facts = "".join(f'<div class="card fact reveal"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t["facts"])
    projects = "".join(project_html(p, base) for p in t["projects"])
    ai_left = "".join(f"<li>{e(x)}</li>" for x in t["ai_left"])
    ai_right = "".join(f"<li>{e(x)}</li>" for x in t["ai_right"])
    skills = "".join(
        f'<div class="card skill reveal"><h3>{e(n)}{f"<span class=lvl>({e(lv)})</span>" if lv else ""}</h3><div class="tags">{"".join(f"<span class=tag>{e(x)}</span>" for x in items)}</div></div>'
        for n, lv, items in t["skills"])
    journey = "".join(f'<div class="card tl reveal"><div class="when">{e(w)}</div><h3>{e(h)}</h3><p>{e(d)}</p></div>' for w, h, d in t["journey"])
    url = SITE + t["path"]
    other_lang = "en" if t["lang"] == "vi" else "vi"
    ld = {
        "@context": "https://schema.org", "@type": "Person",
        "name": "Bàn Hữu Sự", "alternateName": "Ban Huu Su", "url": url,
        "jobTitle": "Web Developer", "email": f"mailto:{EMAIL}",
        "image": SITE + "/assets/img/avatar.webp",
        "address": {"@type": "PostalAddress", "addressLocality": "Thái Nguyên", "addressCountry": "VN"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "ICTU"},
        "sameAs": [GITHUB],
    }
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="vi" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#0b1020">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-{t["lang"]}.png">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/be-vietnam-pro-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="{base}assets/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="nav">
  <div class="container">
    <a class="brand" href="{t["path"]}"><span class="logo">HS</span>Bàn Hữu Sự</a>
    <button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{e(t["menu_label"])}">{ICON["menu"]}</button>
    <ul class="menu" id="menu">{nav}<li><a class="lang" href="{t["other"]}" hreflang="{other_lang}" lang="{other_lang}">{t["other_label"]}</a></li></ul>
  </div>
</header>
<main id="main">
  <section class="hero">
    <div class="container">
      <div>
        <span class="badge"><span class="dot"></span>{e(t["badge"])}</span>
        <h1>{e(t["h1_a"])} <span class="grad">{e(t["h1_b"])}</span></h1>
        <p class="lead">{e(t["lead"])}</p>
        <div class="cta">
          <a class="btn primary" href="#{ids[0]}">{ICON["down"]}{e(t["cta_projects"])}</a>
          <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">{ICON["github"]}GitHub</a>
          <a class="btn" href="mailto:{EMAIL}">{ICON["mail"]}{e(t["cta_mail"])}</a>
        </div>
      </div>
      <div class="avatar-card">
        <img src="{base}assets/img/avatar.webp" alt="{e(t["h1_b"])}" width="220" height="220">
        <div class="name">{e(t["h1_b"])}</div>
        <div class="where">Web Developer · {e(t["where"])}</div>
      </div>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="container facts">{facts}</div>
  </section>

  <section id="{ids[0]}">
    <div class="container">
      <p class="eyebrow">{e(t["proj_eyebrow"])}</p>
      <h2>{e(t["proj_h2"])}</h2>
      <p class="sub">{e(t["proj_sub"])}</p>
      <div class="projects">{projects}</div>
    </div>
  </section>

  <section id="{ids[1]}">
    <div class="container">
      <p class="eyebrow">{e(t["ai_eyebrow"])}</p>
      <h2>{e(t["ai_h2"])}</h2>
      <p class="sub">{e(t["ai_sub"])}</p>
      <div class="ai">
        <div class="card reveal"><h3>{e(t["ai_left_h"])}</h3><ul>{ai_left}</ul></div>
        <div class="card reveal"><h3>{e(t["ai_right_h"])}</h3><ul>{ai_right}</ul></div>
      </div>
    </div>
  </section>

  <section id="{ids[2]}">
    <div class="container">
      <p class="eyebrow">{e(t["skills_eyebrow"])}</p>
      <h2>{e(t["skills_h2"])}</h2>
      <div class="skills">{skills}</div>
    </div>
  </section>

  <section id="{ids[3]}">
    <div class="container">
      <p class="eyebrow">{e(t["journey_eyebrow"])}</p>
      <h2>{e(t["journey_h2"])}</h2>
      <div class="timeline">{journey}</div>
    </div>
  </section>

  <section id="{ids[4]}">
    <div class="container">
      <div class="card contact reveal">
        <h2>{e(t["contact_h2"])}</h2>
        <p class="sub" style="margin-inline:auto">{e(t["contact_p"])}</p>
        <div class="cta">
          <a class="btn primary" href="mailto:{EMAIL}">{ICON["mail"]}{EMAIL}</a>
          <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">{ICON["github"]}github.com/dargits</a>
        </div>
      </div>
    </div>
  </section>
</main>
<footer>
  <div class="container"><span>{t["footer_left"].replace("{year}", '<span id="year">2026</span>')}</span><span>{e(t["footer_right"])}</span></div>
</footer>
<button class="top" type="button" aria-label="{e(t["top"])}" title="{e(t["top"])}">{ICON["arrow"]}</button>
</body>
</html>
'''


root = Path(__file__).parent
(root / "index.html").write_text(page(TEXT["vi"]), encoding="utf-8")
(root / "en").mkdir(exist_ok=True)
(root / "en" / "index.html").write_text(page(TEXT["en"]), encoding="utf-8")
print("built index.html and en/index.html")
