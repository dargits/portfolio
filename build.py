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
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.2V17h16V7.2l-8 5.3-8-5.3zm1.6-.2L12 11.2 18.4 7H5.6z"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-2v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h2V5a2 2 0 0 1 2-2zm0 4h6a2 2 0 0 1 2 2v6h2V5H9v2zM5 9v10h10V9H5z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 16.6L5.2 12.3l1.4-1.4 2.9 2.9 7.9-7.9 1.4 1.4z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l7 7-1.4 1.4L13 8.8V20h-2V8.8l-4.6 4.6L5 12z"/></svg>',
    "down": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4h2v11.2l4.6-4.6L19 12l-7 7-7-7 1.4-1.4 4.6 4.6z"/></svg>',
    "external": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6h-2V7.4l-8.3 8.3-1.4-1.4L16.6 6H14V4zM5 6h6v2H7v9h9v-4h2v6H5V6z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></svg>',
    "close": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M6.4 5L12 10.6 17.6 5 19 6.4 13.4 12 19 17.6 17.6 19 12 13.4 6.4 19 5 17.6 10.6 12 5 6.4z"/></svg>',
}

TEXT = {
    "vi": {
        "lang": "vi", "locale": "vi_VN", "path": "/", "other": "/en/", "other_label": "EN",
        "title": "Bàn Hữu Sự — Web Developer | Portfolio",
        "desc": "Portfolio của Bàn Hữu Sự, sinh viên năm cuối CNTT tại ICTU (Thái Nguyên): dự án web, tự động hóa trình duyệt với Playwright và tìm hiểu bảo mật web.",
        "skip": "Bỏ qua tới nội dung",
        "nav": [("#du-an", "Dự án"), ("#ai", "Cách làm việc"), ("#ky-nang", "Kỹ năng"), ("#hanh-trinh", "Hành trình"), ("#lien-he", "Liên hệ")],
        "menu_label": "Mở menu",
        "h1_a": "Xin chào, mình là", "h1_b": "Bàn Hữu Sự",
        "roles": ["Web Developer", "Tự động hóa với Playwright", "Tìm hiểu bảo mật web"],
        "role_prefix": "Tập trung vào",
        "lead": "Sinh viên năm cuối ngành Công nghệ thông tin tại ICTU. Mình thích làm web, tự động hóa trình duyệt và đang tìm hiểu bảo mật web. Các dự án bên dưới mình làm cùng AI coding agent, còn phần yêu cầu, review, kiểm thử, triển khai và sửa lỗi là việc của mình.",
        "cta_projects": "Xem dự án", "cta_mail": "Gửi email",
        "scroll_hint": "Cuộn xuống để khám phá",
        "where": "Thái Nguyên, Việt Nam",
        "facts": [
            {"val": "3.66/4.0", "num": 3.66, "dec": 2, "suffix": "/4.0", "label": "GPA tại ICTU"},
            {"val": "Giải Ba", "label": "ICTU Online Judge 2024"},
            {"val": "2 sản phẩm", "num": 2, "dec": 0, "suffix": " sản phẩm", "label": "đang chạy thật trên AWS"},
            {"val": "6/2026", "label": "bắt đầu thực tập tại CodeGym"},
        ],
        "proj_eyebrow": "Dự án nổi bật", "proj_h2": "Những gì mình đã xây dựng",
        "proj_sub": "Cả hai dự án đều có mã nguồn công khai trên GitHub và đang chạy thật trên AWS EC2.",
        "projects": [
            {
                "num": "01",
                "name": "WebSec Check", "meta": "Dự án cá nhân · 12/2026",
                "url_display": "websec.shyit.id.vn/vi",
                "shots": [
                    {"img": "websec-home.webp", "alt": "Trang chủ WebSec Check", "label": "Trang chủ", "w": 1200, "h": 743},
                    {"img": "websec-result.webp", "alt": "Kết quả chấm điểm cấu hình bảo mật A–F trên WebSec Check", "label": "Kết quả quét", "w": 1200, "h": 743},
                    {"img": "websec-fingerprint.webp", "alt": "Trang kiểm tra dấu vân tay trình duyệt và rò rỉ WebRTC", "label": "Vân tay & WebRTC", "w": 1200, "h": 743},
                ],
                "points": [
                    "Công cụ dùng Playwright mở website bằng Chromium thật và chấm điểm cấu hình bảo mật A–F: HTTPS, security header, cookie, mixed content, kèm cấu hình gợi ý để sửa.",
                    "Trang kiểm tra rò rỉ IP qua WebRTC, múi giờ và báo cáo dấu vân tay trình duyệt, chạy hoàn toàn phía trình duyệt người dùng.",
                    "Tìm hiểu và áp dụng chống SSRF nhiều lớp; tự cấu hình AppArmor và seccomp để chạy Chromium có sandbox trong Docker.",
                    "Tự deploy lên AWS EC2 qua GitHub Actions và OIDC, tự debug các lỗi khi triển khai.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2", "GitHub Actions"],
                "links": [("Xem trực tiếp", "https://websec.shyit.id.vn/vi", True), ("Mã nguồn", "https://github.com/dargits/websec-check", False)],
            },
            {
                "num": "02",
                "name": "StayAway (Roomi)", "meta": "Dự án nhóm · Thực tập tại CodeGym · 2026",
                "url_display": "stay.shyit.id.vn",
                "shots": [
                    {"img": "roomi-home.webp", "alt": "Trang chủ đặt phòng StayAway", "label": "Trang đặt phòng", "w": 1200, "h": 750},
                    {"img": "roomi-room-map.webp", "alt": "Sơ đồ phòng theo tầng trong trang quản trị StayAway", "label": "Sơ đồ phòng", "w": 1200, "h": 750},
                ],
                "points": [
                    "Tham gia xây dựng hệ thống quản lý khách sạn, homestay: đặt phòng và kiểm tra trùng lịch, check-in/out, hóa đơn, housekeeping, báo cáo doanh thu.",
                    "Phân quyền 5 vai trò kiểm tra phía server, che CCCD/SĐT theo quyền, xác thực bằng session token lưu phía server.",
                    "Tự cấu hình Docker, CI/CD GitHub Actions và triển khai lên AWS EC2 với HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot", "MySQL", "React", "TypeScript", "Docker", "AWS EC2"],
                "links": [("Xem trực tiếp", "https://stay.shyit.id.vn", True), ("Mã nguồn", "https://github.com/dargits/roomi", False)],
            },
        ],
        "ai_eyebrow": "Cách làm việc", "ai_h2": "Làm cùng AI, nhưng tự chịu trách nhiệm",
        "ai_sub": "Mình dùng AI coding agent (Antigravity, Claude) để viết phần lớn code. Điều mình học được nhiều nhất là cách đặt yêu cầu rõ ràng, đọc hiểu và kiểm tra lại những gì AI viết.",
        "ai_left_h": "Phần mình đảm nhận",
        "ai_left": [
            "Viết yêu cầu chi tiết, chia việc thành từng mốc",
            "Review code, đặc biệt các phần liên quan bảo mật",
            "Chạy test, kiểm tra trên server thật trước khi merge",
            "Tự triển khai, đọc log và sửa lỗi khi sản phẩm chạy",
        ],
        "ai_right_h": "Nhật ký lỗi mình đã tự xử lý",
        "ai_term_cmd": "cat ~/debug-notes.log",
        "ai_right": [
            ("oidc", "GitHub OIDC bị từ chối vì định dạng sub mới có ID"),
            ("sandbox", "Chromium không chạy với sandbox do AppArmor trên Ubuntu 26.04"),
            ("disk", "Server hết dung lượng ổ đĩa khi pull Docker image"),
            ("proxy", "App nhận sai IP người dùng vì cấu hình proxy trong Docker"),
        ],
        "ai_term_status": "ĐÃ XỬ LÝ",
        "skills_eyebrow": "Kỹ năng", "skills_h2": "Công nghệ mình đã sử dụng",
        "skills": [
            ("Frontend", "cơ bản", ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Tailwind CSS"]),
            ("Backend", "", ["Java", "Spring Boot", "PHP", "Node.js/Express (cơ bản)", "REST API"]),
            ("Tự động hóa & kiểm thử", "", ["Playwright", "JUnit 5", "Mockito", "Vitest"]),
            ("Bảo mật web", "đang tìm hiểu", ["OWASP Top 10", "SSRF", "XSS", "Security headers", "RBAC"]),
            ("Hạ tầng", "", ["Linux", "Docker", "Nginx", "GitHub Actions", "AWS EC2"]),
            ("Dữ liệu & công cụ", "", ["MySQL", "Git", "Postman", "Jira"]),
        ],
        "journey_eyebrow": "Hành trình", "journey_h2": "Học tập và kinh nghiệm",
        "journey": [
            ("6/2026 – nay", "Thực tập sinh Web Backend · CodeGym", "Phát triển dự án StayAway theo nhóm, làm việc với Git flow, Jira và pull request."),
            ("2023 – 2027", "Đại học Công nghệ Thông tin và Truyền thông (ICTU)", "Ngành Công nghệ thông tin, GPA 3.66/4.0. Giải Ba ICTU Online Judge 2024."),
        ],
        "contact_eyebrow": "Liên hệ",
        "contact_h2": "Cùng làm việc nhé?",
        "contact_p": "Mình đang tìm cơ hội thực tập Web Developer / Automation tại Thái Nguyên. Rất vui được nhận email của bạn.",
        "copy_email": "Copy email",
        "copied": "Đã copy",
        "footer_left": "© {year} Bàn Hữu Sự",
        "top": "Lên đầu trang",
    },
    "en": {
        "lang": "en", "locale": "en_US", "path": "/en/", "other": "/", "other_label": "VI",
        "title": "Ban Huu Su — Web Developer | Portfolio",
        "desc": "Portfolio of Ban Huu Su, a final-year IT student at ICTU (Thai Nguyen, Vietnam): web projects, browser automation with Playwright and learning web security.",
        "skip": "Skip to content",
        "nav": [("#projects", "Projects"), ("#ai", "How I work"), ("#skills", "Skills"), ("#journey", "Journey"), ("#contact", "Contact")],
        "menu_label": "Open menu",
        "h1_a": "Hi, I'm", "h1_b": "Ban Huu Su",
        "roles": ["Web Developer", "Playwright Automation", "Learning Web Security"],
        "role_prefix": "Focused on",
        "lead": "Final-year Information Technology student at ICTU, Vietnam. I enjoy building web apps and browser automation, and I'm learning web security. I build my projects together with AI coding agents; writing the requirements, reviewing, testing, deploying and fixing issues is my job.",
        "cta_projects": "See projects", "cta_mail": "Email me",
        "scroll_hint": "Scroll to explore",
        "where": "Thai Nguyen, Vietnam",
        "facts": [
            {"val": "3.66/4.0", "num": 3.66, "dec": 2, "suffix": "/4.0", "label": "GPA at ICTU"},
            {"val": "3rd prize", "label": "ICTU Online Judge 2024"},
            {"val": "2 products", "num": 2, "dec": 0, "suffix": " products", "label": "running live on AWS"},
            {"val": "06/2026", "label": "started internship at CodeGym"},
        ],
        "proj_eyebrow": "Selected Work", "proj_h2": "Things I've built",
        "proj_sub": "Both projects are open source on GitHub and running live on AWS EC2.",
        "projects": [
            {
                "num": "01",
                "name": "WebSec Check", "meta": "Personal project · Dec 2026",
                "url_display": "websec.shyit.id.vn/en",
                "shots": [
                    {"img": "websec-home-en.webp", "alt": "WebSec Check home page", "label": "Home", "w": 1200, "h": 743},
                    {"img": "websec-result.webp", "alt": "WebSec Check A–F security configuration scan result", "label": "Scan Result", "w": 1200, "h": 743},
                    {"img": "websec-fingerprint.webp", "alt": "Browser fingerprint and WebRTC IP leak report", "label": "Fingerprint & WebRTC", "w": 1200, "h": 743},
                ],
                "points": [
                    "A tool that opens a website in real Chromium with Playwright and grades its security configuration A–F: HTTPS, security headers, cookies, mixed content, with suggested fixes.",
                    "Pages that check WebRTC IP leaks, timezone consistency and browser fingerprinting, running entirely in the visitor's browser.",
                    "Learned and applied multi-layer SSRF protection; configured AppArmor and seccomp to run Chromium with its sandbox inside Docker.",
                    "Deployed to AWS EC2 with GitHub Actions and OIDC, and debugged the deployment issues myself.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2", "GitHub Actions"],
                "links": [("Live demo", "https://websec.shyit.id.vn/en", True), ("Source code", "https://github.com/dargits/websec-check", False)],
            },
            {
                "num": "02",
                "name": "StayAway (Roomi)", "meta": "Team project · Internship at CodeGym · 2026",
                "url_display": "stay.shyit.id.vn",
                "shots": [
                    {"img": "roomi-home.webp", "alt": "StayAway booking home page", "label": "Booking Home", "w": 1200, "h": 750},
                    {"img": "roomi-room-map.webp", "alt": "StayAway admin room map by floor", "label": "Admin Room Map", "w": 1200, "h": 750},
                ],
                "points": [
                    "Helped build a management system for hotels and homestays: bookings with overlap checks, check-in/out, invoices, housekeeping, revenue reports.",
                    "Five roles checked on the server, masking of ID card and phone numbers by role, server-side session tokens.",
                    "Set up Docker, GitHub Actions CI/CD and deployment to AWS EC2 with HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot", "MySQL", "React", "TypeScript", "Docker", "AWS EC2"],
                "links": [("Live demo", "https://stay.shyit.id.vn", True), ("Source code", "https://github.com/dargits/roomi", False)],
            },
        ],
        "ai_eyebrow": "How I work", "ai_h2": "Working with AI, owning the result",
        "ai_sub": "I use AI coding agents (Antigravity, Claude) to write most of the code. What I learned most is how to give clear requirements and how to read and verify what the AI writes.",
        "ai_left_h": "My part",
        "ai_left": [
            "Write detailed requirements and split work into milestones",
            "Review code, especially security-related parts",
            "Run tests and check on the real server before merging",
            "Deploy, read logs and fix issues in production",
        ],
        "ai_right_h": "Issues I debugged myself",
        "ai_term_cmd": "cat ~/debug-notes.log",
        "ai_right": [
            ("oidc", "GitHub OIDC rejected because of the new ID-based sub claim"),
            ("sandbox", "Chromium failing to start with its sandbox under AppArmor on Ubuntu 26.04"),
            ("disk", "Server running out of disk while pulling Docker images"),
            ("proxy", "Wrong client IP because of the proxy setup inside Docker"),
        ],
        "ai_term_status": "FIXED",
        "skills_eyebrow": "Skills", "skills_h2": "Technologies I've used",
        "skills": [
            ("Frontend", "basic", ["HTML", "CSS", "JavaScript", "TypeScript", "React", "Tailwind CSS"]),
            ("Backend", "", ["Java", "Spring Boot", "PHP", "Node.js/Express (basic)", "REST API"]),
            ("Automation & testing", "", ["Playwright", "JUnit 5", "Mockito", "Vitest"]),
            ("Web security", "learning", ["OWASP Top 10", "SSRF", "XSS", "Security headers", "RBAC"]),
            ("Infrastructure", "", ["Linux", "Docker", "Nginx", "GitHub Actions", "AWS EC2"]),
            ("Data & tools", "", ["MySQL", "Git", "Postman", "Jira"]),
        ],
        "journey_eyebrow": "Journey", "journey_h2": "Education and experience",
        "journey": [
            ("Jun 2026 – now", "Web Backend Intern · CodeGym", "Building the StayAway project in a team with Git flow, Jira and pull requests."),
            ("2023 – 2027", "University of Information and Communication Technology (ICTU)", "Information Technology, GPA 3.66/4.0. Third prize, ICTU Online Judge 2024."),
        ],
        "contact_eyebrow": "Contact",
        "contact_h2": "Let's work together?",
        "contact_p": "I'm looking for a Web Developer / Automation internship in Thai Nguyen. I'd be happy to hear from you.",
        "copy_email": "Copy email",
        "copied": "Copied",
        "footer_left": "© {year} Ban Huu Su",
        "top": "Back to top",
    },
}

e = html.escape


def fact_html(f, idx):
    attrs = ""
    if "num" in f:
        attrs = f' data-count="{f["num"]}" data-dec="{f["dec"]}" data-suffix="{e(f["suffix"])}"'
    return (
        f'<div class="card fact reveal" data-delay="{idx * 80}">'
        f'<b class="fact-val"{attrs}>{e(f["val"])}</b>'
        f'<span>{e(f["label"])}</span>'
        f'</div>'
    )


def project_html(p, base, idx):
    shots = p["shots"]
    imgs = []
    tabs = []
    for i, s in enumerate(shots):
        active = " is-active" if i == 0 else ""
        imgs.append(
            f'<img class="gallery-img{active}" data-slide="{i}" '
            f'src="{base}assets/img/{s["img"]}" alt="{e(s["alt"])}" '
            f'width="{s["w"]}" height="{s["h"]}" loading="lazy" decoding="async">'
        )
        pressed = "true" if i == 0 else "false"
        tabs.append(
            f'<button class="gallery-tab{active}" type="button" data-slide="{i}" aria-pressed="{pressed}">'
            f'{e(s["label"])}</button>'
        )

    browser_frame = (
        f'<div class="project-media">'
        f'<div class="browser-frame">'
        f'<div class="browser-bar">'
        f'<span class="browser-dots" aria-hidden="true"><i></i><i></i><i></i></span>'
        f'<span class="browser-url">{e(p["url_display"])}</span>'
        f'</div>'
        f'<div class="gallery-stage" data-gallery title="{e(p["name"])}">{"".join(imgs)}</div>'
        f'</div>'
        f'<div class="gallery-tabs" role="group" aria-label="{e(p["name"])} screenshots">{"".join(tabs)}</div>'
        f'</div>'
    )

    points = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in p["tags"])
    links = "".join(
        f'<a class="btn {"primary" if primary else "ghost"}" href="{e(u)}" target="_blank" rel="noopener">'
        f'{ICON["external"] if primary else ICON["github"]}<span>{e(l)}</span></a>'
        for l, u, primary in p["links"]
    )
    alt_cls = " is-reverse" if idx % 2 == 1 else ""
    return (
        f'<article class="project-case{alt_cls} reveal">'
        f'<div class="project-visual">{browser_frame}</div>'
        f'<div class="project-body">'
        f'<div class="project-head">'
        f'<span class="project-num">{e(p["num"])}</span>'
        f'<span class="project-meta">{e(p["meta"])}</span>'
        f'</div>'
        f'<h3>{e(p["name"])}</h3>'
        f'<ul class="project-points">{points}</ul>'
        f'<div class="tags">{tags}</div>'
        f'<div class="project-links">{links}</div>'
        f'</div>'
        f'</article>'
    )


def page(t):
    base = "/"
    ids = [a[1:] for a, _ in t["nav"]]
    nav = "".join(f'<li><a class="nav-link" href="{a}">{e(l)}</a></li>' for a, l in t["nav"])
    facts = "".join(fact_html(f, i) for i, f in enumerate(t["facts"]))
    projects = "".join(project_html(p, base, i) for i, p in enumerate(t["projects"]))
    ai_left = "".join(
        f'<li class="ai-step reveal" data-delay="{i * 70}">'
        f'<span class="step-idx">0{i + 1}</span><span>{e(x)}</span></li>'
        for i, x in enumerate(t["ai_left"])
    )
    ai_term_lines = "".join(
        f'<div class="term-line" data-term-line>'
        f'<span class="term-tag">[{e(tag)}]</span> '
        f'<span class="term-msg">{e(msg)}</span> '
        f'<span class="term-ok">{e(t["ai_term_status"])}</span>'
        f'</div>'
        for tag, msg in t["ai_right"]
    )
    skills = "".join(
        f'<div class="card skill reveal" data-delay="{i * 60}">'
        f'<div class="skill-head"><h3>{e(n)}</h3>'
        f'{f"<span class=lvl>{e(lv)}</span>" if lv else ""}</div>'
        f'<div class="tags">{"".join(f"<span class=tag>{e(x)}</span>" for x in items)}</div>'
        f'</div>'
        for i, (n, lv, items) in enumerate(t["skills"])
    )
    journey = "".join(
        f'<div class="card tl reveal" data-delay="{i * 100}">'
        f'<span class="tl-dot" aria-hidden="true"></span>'
        f'<div class="when">{e(w)}</div>'
        f'<h3>{e(h)}</h3>'
        f'<p>{e(d)}</p>'
        f'</div>'
        for i, (w, h, d) in enumerate(t["journey"])
    )
    roles_json = e(json.dumps(t["roles"], ensure_ascii=False))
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
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="vi" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#070913">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-{t["lang"]}.png">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/be-vietnam-pro-vietnamese-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/be-vietnam-pro-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/style.css">
<script>document.documentElement.classList.add('js');</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="{base}assets/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<div class="scroll-progress" aria-hidden="true"><span class="scroll-progress-bar"></span></div>
<div class="bg-aurora" aria-hidden="true"></div>
<canvas class="bg-canvas" aria-hidden="true"></canvas>
<div class="cursor-dot" aria-hidden="true"></div>
<div class="cursor-ring" aria-hidden="true"></div>

<header class="nav" id="site-header">
  <div class="container">
    <a class="brand" href="{t["path"]}"><img class="logo-img" src="{base}favicon.svg" alt="" width="30" height="30"><span>Bàn Hữu Sự</span></a>
    <button class="burger" type="button" aria-controls="menu" aria-expanded="false" aria-label="{e(t["menu_label"])}">
      <span class="icon-open">{ICON["menu"]}</span>
      <span class="icon-close">{ICON["close"]}</span>
    </button>
    <nav aria-label="Main">
      <ul class="menu" id="menu">
        {nav}
        <li><a class="lang" href="{t["other"]}" hreflang="{other_lang}" lang="{other_lang}">{t["other_label"]}</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-copy">
        <h1 class="hero-title">
          <span class="line-mask"><span class="line-inner" style="--d:40ms">{e(t["h1_a"])}</span></span>
          <span class="line-mask"><span class="line-inner grad" style="--d:140ms">{e(t["h1_b"])}</span></span>
        </h1>
        <p class="hero-role hero-anim" style="--d:260ms">
          <span class="role-prefix">{e(t["role_prefix"])}</span>
          <span class="role-rotator" data-roles="{roles_json}">{e(t["roles"][0])}</span>
        </p>
        <p class="lead hero-anim" style="--d:340ms">{e(t["lead"])}</p>
        <div class="cta hero-anim" style="--d:420ms">
          <a class="btn primary" data-magnetic href="#{ids[0]}">{ICON["down"]}<span>{e(t["cta_projects"])}</span></a>
          <a class="btn ghost" href="{GITHUB}" target="_blank" rel="noopener">{ICON["github"]}<span>GitHub</span></a>
          <a class="btn ghost" href="mailto:{EMAIL}">{ICON["mail"]}<span>{e(t["cta_mail"])}</span></a>
        </div>
      </div>
      <div class="hero-visual hero-anim" style="--d:220ms">
        <div class="avatar-card" data-tilt>
          <div class="avatar-ring">
            <img src="{base}assets/img/avatar.webp" alt="{e(t["h1_b"])}" width="220" height="220" fetchpriority="high">
          </div>
          <div class="avatar-name">{e(t["h1_b"])}</div>
          <div class="avatar-where">{ICON["pin"]}<span>{e(t["where"])}</span></div>
        </div>
      </div>
    </div>
    <div class="container">
      <a class="scroll-cue" href="#{ids[0]}">
        <span class="scroll-mouse" aria-hidden="true"><span></span></span>
        <span>{e(t["scroll_hint"])}</span>
      </a>
    </div>
  </section>

  <section class="facts-section" aria-label="Highlights">
    <div class="container facts">{facts}</div>
  </section>

  <section id="{ids[0]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["proj_eyebrow"])}</p>
        <h2>{e(t["proj_h2"])}</h2>
        <p class="sub">{e(t["proj_sub"])}</p>
      </div>
      <div class="projects">{projects}</div>
    </div>
  </section>

  <section id="{ids[1]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["ai_eyebrow"])}</p>
        <h2>{e(t["ai_h2"])}</h2>
        <p class="sub">{e(t["ai_sub"])}</p>
      </div>
      <div class="ai-grid">
        <div class="card ai-panel reveal">
          <h3>{e(t["ai_left_h"])}</h3>
          <ol class="ai-steps">{ai_left}</ol>
        </div>
        <div class="terminal reveal" data-terminal>
          <div class="term-bar">
            <span class="browser-dots" aria-hidden="true"><i></i><i></i><i></i></span>
            <span class="term-title">{e(t["ai_right_h"])}</span>
          </div>
          <div class="term-body">
            <div class="term-prompt"><span class="prompt-user">su@ec2</span>:<span class="prompt-dir">~</span>$ <span class="term-cmd" data-term-cmd>{e(t["ai_term_cmd"])}</span></div>
            <div class="term-output">{ai_term_lines}</div>
            <div class="term-cursor-line" aria-hidden="true"><span class="prompt-user">su@ec2</span>:<span class="prompt-dir">~</span>$ <span class="term-caret"></span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section id="{ids[2]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["skills_eyebrow"])}</p>
        <h2>{e(t["skills_h2"])}</h2>
      </div>
      <div class="skills">{skills}</div>
    </div>
  </section>

  <section id="{ids[3]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["journey_eyebrow"])}</p>
        <h2>{e(t["journey_h2"])}</h2>
      </div>
      <div class="timeline" data-timeline>
        <div class="timeline-track" aria-hidden="true"><span class="timeline-fill"></span></div>
        {journey}
      </div>
    </div>
  </section>

  <section id="{ids[4]}" class="section">
    <div class="container">
      <div class="contact-wrap reveal">
        <div class="contact">
          <p class="eyebrow">{e(t["contact_eyebrow"])}</p>
          <h2>{e(t["contact_h2"])}</h2>
          <p class="sub">{e(t["contact_p"])}</p>
          <div class="cta contact-cta">
            <a class="btn primary lg" data-magnetic href="mailto:{EMAIL}">{ICON["mail"]}<span>{EMAIL}</span></a>
            <button class="btn ghost lg copy-btn" type="button" data-copy="{EMAIL}" data-label="{e(t["copy_email"])}" data-copied="{e(t["copied"])}">
              <span class="copy-ico">{ICON["copy"]}</span>
              <span class="check-ico" aria-hidden="true">{ICON["check"]}</span>
              <span class="copy-text">{e(t["copy_email"])}</span>
            </button>
            <a class="btn ghost lg" href="{GITHUB}" target="_blank" rel="noopener">{ICON["github"]}<span>github.com/dargits</span></a>
          </div>
          <span class="sr-only" role="status" aria-live="polite" id="copy-live"></span>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="container">
    <span>{t["footer_left"].replace("{year}", '<span id="year">2026</span>')}</span>
  </div>
</footer>

<button class="top" type="button" aria-label="{e(t["top"])}" title="{e(t["top"])}">{ICON["arrow"]}</button>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Screenshot preview" hidden>
  <button class="lightbox-close" type="button" aria-label="Close">{ICON["close"]}</button>
  <figure class="lightbox-figure">
    <img class="lightbox-img" src="" alt="">
    <figcaption class="lightbox-cap"></figcaption>
  </figure>
</div>
</body>
</html>
'''


root = Path(__file__).parent
(root / "index.html").write_text(page(TEXT["vi"]), encoding="utf-8", newline="\n")
(root / "en").mkdir(exist_ok=True)
(root / "en" / "index.html").write_text(page(TEXT["en"]), encoding="utf-8", newline="\n")
print("built index.html and en/index.html")
