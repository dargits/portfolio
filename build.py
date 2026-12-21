"""Generate index.html (vi) and en/index.html from one scrapbook template.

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
    "arrow_ne": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "arrow_up": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "server": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="6" rx="2"/><rect x="3" y="14" width="18" height="6" rx="2"/><circle cx="7" cy="7" r=".8" fill="currentColor"/><circle cx="7" cy="17" r=".8" fill="currentColor"/></svg>',
    "db": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v6c0 5-3.2 8.2-7 9-3.8-.8-7-4-7-9V6l7-3z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8.5 12.5l2.5 2.5 5-5.5"/></svg>',
    "code": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>',
    "cloud": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18h10a4 4 0 0 0 .8-7.9A5.5 5.5 0 0 0 7.2 8.7 4.5 4.5 0 0 0 7 18z"/></svg>',
}

SKILL_ICONS = ["server", "db", "shield", "check", "code", "cloud"]
NOTE_COLORS = ["note-cream", "note-yellow", "note-blue", "note-pink", "note-cream", "note-yellow"]
NOTE_ANGLES = ["-2deg", "1.6deg", "-1.4deg", "2.1deg", "-1.8deg", "1.3deg"]

TEXT = {
    "vi": {
        "lang": "vi", "locale": "vi_VN", "path": "/", "other": "/en/", "other_label": "EN",
        "title": "Bàn Hữu Sự — Backend Developer (Java / Spring Boot) | Portfolio",
        "desc": "Portfolio của Bàn Hữu Sự, sinh viên năm cuối CNTT tại ICTU, thực tập Web Backend tại CodeGym. Dự án Java Spring Boot, React, Docker và AWS.",
        "skip": "Bỏ qua tới nội dung",
        "nav": [("#gioi-thieu", "Giới thiệu"), ("#du-an", "Dự án"), ("#ky-nang", "Kỹ năng"), ("#quy-trinh", "Quy trình"), ("#hanh-trinh", "Hành trình")],
        "nav_cta_href": "#lien-he",
        "nav_cta": "Liên hệ",
        "menu_label": "Mở menu",
        "hero_aria": "Portfolio của Bàn Hữu Sự — Backend Developer",
        "hero_roles": ["Backend Developer", "Java · Spring Boot", "Web Developer"],
        "hero_scroll": "Cuộn xuống để khám phá",
        "hero_badge": "OPEN TO WORK • 2026 • ",
        "notes": {
            "id": "Hữu Sự · Thái Nguyên · ICTU '27",
            "todo_title": "To-do hôm nay",
            "todo_done": ["viết API đặt phòng", "deploy lên EC2"],
            "todo_now": "tìm chỗ thực tập (đang làm)",
            "quote": "“Đọc log trước, đoán sau.”",
            "status": "Đang tìm thực tập · Backend / Web Dev",
        },
        "marquee_dark": ["JAVA", "SPRING BOOT", "MYSQL", "REST API", "REACT", "DOCKER", "GITHUB ACTIONS", "AWS"],
        "marquee_yellow": ["đọc log là chính", "test trước khi merge", "deploy xong mới ngủ", "sở thích: code và đá bóng"],
        "about_eyebrow": "Giới thiệu",
        "about_h2_pre": "Xin chào, mình là ",
        "about_h2_hl": "Bàn Hữu Sự",
        "about_h2_post": ".",
        "polaroid_cap": "Hữu Sự, 2026",
        "lead": "Sinh viên năm cuối ngành Công nghệ thông tin tại ICTU, hiện thực tập Web Backend tại CodeGym. Mình tập trung vào backend với Java và Spring Boot: thiết kế RESTful API, cơ sở dữ liệu MySQL, xác thực và phân quyền. Mình cũng làm frontend React khi cần và tự triển khai sản phẩm lên server bằng Docker và GitHub Actions.",
        "lead_note": "Mình có dùng AI coding agent trong một số dự án; phần thiết kế, review, kiểm thử và triển khai do mình chịu trách nhiệm.",
        "about_tags": ["Backend", "Java · Spring Boot", "REST API", "Docker"],
        "facts": [
            {"val": "3.66/4.0", "num": 3.66, "dec": 2, "suffix": "/4.0", "label": "GPA tại ICTU"},
            {"val": "Giải Ba", "label": "ICTU Online Judge 2024"},
            {"val": "6/2026", "label": "Bắt đầu thực tập Web Backend tại CodeGym"},
            {"val": "2 sản phẩm", "num": 2, "dec": 0, "suffix": " sản phẩm", "label": "Đang chạy thật trên AWS EC2"},
        ],
        "proj_eyebrow": "Dự án",
        "proj_h2": "Những gì mình đã làm",
        "proj_sub": "Cả hai dự án đều có mã nguồn công khai trên GitHub và đang chạy thật trên AWS EC2.",
        "proj_hint": "bấm vào thẻ để xem chi tiết & bộ ảnh",
        "proj_open": "Xem chi tiết",
        "modal_close": "Đóng",
        "projects": [
            {
                "id": "stayaway",
                "name": "StayAway — Hệ thống quản lý cơ sở lưu trú (PMS)",
                "short_name": "StayAway (PMS)",
                "meta": "Dự án nhóm · Thực tập tại CodeGym · 2026",
                "summary": "Hệ thống quản lý cơ sở lưu trú: RESTful API Spring Boot, đặt phòng, phân quyền theo vai trò, JUnit/Mockito & CI/CD trên AWS EC2.",
                "cover": "roomi-home.webp", "cover_alt": "Trang chủ đặt phòng StayAway",
                "shots": [
                    {"img": "roomi-home.webp", "alt": "Trang chủ đặt phòng StayAway", "label": "Trang đặt phòng", "w": 1200, "h": 750},
                    {"img": "roomi-room-map.webp", "alt": "Sơ đồ phòng theo tầng trong trang quản trị StayAway", "label": "Sơ đồ phòng", "w": 1200, "h": 750},
                ],
                "points": [
                    "Xây dựng RESTful API theo kiến trúc phân tầng với Spring Boot và Spring Data JPA; làm việc nhóm theo Git flow, pull request và Jira.",
                    "Nghiệp vụ: đặt phòng và kiểm tra trùng lịch, check-in/check-out, đặt cọc theo hạng phòng, hóa đơn và chiết khấu, housekeeping, báo cáo doanh thu (ADR, RevPAR).",
                    "Bảo mật: xác thực bằng session token lưu phía server, phân quyền theo vai trò, che dữ liệu nhạy cảm (CCCD, SĐT) theo quyền, ghi audit log.",
                    "Kiểm thử bằng JUnit 5 và Mockito; đóng gói Docker, CI/CD bằng GitHub Actions, chạy trên AWS EC2 với HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot 3", "Spring Data JPA", "MySQL 8", "React 18", "Docker", "GitHub Actions", "AWS EC2"],
                "links": [("Xem trực tiếp", "https://stay.shyit.id.vn", True), ("Mã nguồn", "https://github.com/dargits/roomi", False)],
            },
            {
                "id": "websec",
                "name": "WebSec Check — Công cụ kiểm tra cấu hình bảo mật website",
                "short_name": "WebSec Check",
                "meta": "Dự án cá nhân · 12/2026",
                "summary": "Dùng Playwright chấm điểm cấu hình bảo mật A–F, kiểm tra WebRTC & dấu vân tay trình duyệt, chạy sandbox trên AWS EC2.",
                "cover": "websec-home.webp", "cover_alt": "Trang chủ WebSec Check",
                "shots": [
                    {"img": "websec-home.webp", "alt": "Trang chủ WebSec Check", "label": "Trang chủ", "w": 1200, "h": 743},
                    {"img": "websec-result.webp", "alt": "Kết quả chấm điểm cấu hình bảo mật A–F trên WebSec Check", "label": "Kết quả quét", "w": 1200, "h": 743},
                    {"img": "websec-fingerprint.webp", "alt": "Trang kiểm tra dấu vân tay trình duyệt và rò rỉ WebRTC", "label": "Vân tay & WebRTC", "w": 1200, "h": 743},
                ],
                "points": [
                    "Dùng Playwright mở website bằng Chromium thật, chấm điểm A–F cho HTTPS, security header, cookie, mixed content và gợi ý cách sửa.",
                    "Thêm trang kiểm tra rò rỉ IP qua WebRTC, múi giờ và dấu vân tay trình duyệt, chạy hoàn toàn phía người dùng.",
                    "Chống SSRF nhiều lớp; chạy Chromium có sandbox trong Docker trên AWS EC2, deploy bằng GitHub Actions + OIDC.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2"],
                "links": [("Xem trực tiếp", "https://websec.shyit.id.vn/vi", True), ("Mã nguồn", "https://github.com/dargits/websec-check", False)],
            },
        ],
        "skills_eyebrow": "Kỹ năng",
        "skills_h2": "Công nghệ mình đã dùng",
        "skills": [
            ("Backend", ["Java", "Spring Boot", "Spring Data JPA", "PHP", "RESTful API", "MVC"]),
            ("Cơ sở dữ liệu", ["MySQL"]),
            ("Bảo mật & xác thực", ["Session/Token-based Authentication", "Phân quyền theo vai trò"]),
            ("Kiểm thử", ["JUnit 5", "Mockito", "Postman"]),
            ("Frontend", ["HTML", "CSS", "JavaScript", "TypeScript", "React (mức cơ bản)"]),
            ("Công cụ & triển khai", ["Git", "Maven", "Docker", "GitHub Actions", "Linux", "Nginx", "AWS EC2"]),
        ],
        "proc_eyebrow": "Quy trình",
        "proc_h2": "Cách mình làm một tính năng",
        "proc_steps": [
            ("01", "Hiểu yêu cầu", "nghiệp vụ & luồng dữ liệu", "Đọc kỹ nghiệp vụ, vẽ luồng xử lý và các trường hợp biên trước khi code."),
            ("02", "Thiết kế", "API & database", "Thiết kế endpoint, DTO và bảng dữ liệu; nghĩ trước về phân quyền."),
            ("03", "Code & kiểm thử", "review từng phần", "Viết code theo tầng, test bằng JUnit/Mockito và Postman, review kỹ cả code do AI gợi ý."),
            ("04", "Triển khai", "Docker & CI/CD", "Đóng gói Docker, chạy pipeline GitHub Actions, đọc log và sửa lỗi trên server thật."),
        ],
        "log_title": "Vài lỗi mình đã tự xử lý khi deploy",
        "log_cmd": "cat ~/deploy-debug.log",
        "deploy_fixes": [
            ("Server hết dung lượng ổ đĩa khi pull Docker image", "dọn image cũ trước khi pull."),
            ("GitHub Actions bị AWS từ chối quyền (OIDC)", "đọc claim của token và sửa trust policy."),
            ("Chromium không chạy được sandbox trên Ubuntu 26.04", "viết AppArmor và seccomp profile riêng."),
            ("App ghi nhận sai IP người dùng sau proxy trong Docker", "cấu hình lại trust proxy."),
        ],
        "journey_eyebrow": "Hành trình",
        "journey_h2": "Học tập và kinh nghiệm",
        "journey": [
            ("6/2026 – nay", "Thực tập sinh Web Backend · CodeGym", "Phát triển StayAway theo nhóm với Git flow, Jira và pull request."),
            ("2023 – 2027", "Đại học Công nghệ Thông tin và Truyền thông (ICTU)", "Ngành Công nghệ thông tin, GPA 3.66/4.0, Giải Ba ICTU Online Judge 2024."),
        ],
        "contact_eyebrow": "Liên hệ",
        "contact_h2": "Cùng làm việc nhé",
        "contact_p": "Mình đang tìm cơ hội thực tập hoặc fresher Backend / Web Developer. Rất vui được nhận email của bạn.",
        "copy_email": "Copy email",
        "copied": "Đã copy!",
        "footer_word": "HỮU SỰ",
        "footer_copy": "© {year} Bàn Hữu Sự",
        "top": "Lên đầu trang",
    },
    "en": {
        "lang": "en", "locale": "en_US", "path": "/en/", "other": "/", "other_label": "VI",
        "title": "Ban Huu Su — Backend Developer (Java / Spring Boot) | Portfolio",
        "desc": "Portfolio of Ban Huu Su, final-year IT student at ICTU and Web Backend intern at CodeGym. Projects with Java Spring Boot, React, Docker, and AWS.",
        "skip": "Skip to content",
        "nav": [("#about", "About"), ("#projects", "Projects"), ("#skills", "Skills"), ("#process", "Process"), ("#journey", "Journey")],
        "nav_cta_href": "#contact",
        "nav_cta": "Contact",
        "menu_label": "Open menu",
        "hero_aria": "Portfolio of Ban Huu Su — Backend Developer",
        "hero_roles": ["Backend Developer", "Java · Spring Boot", "Web Developer"],
        "hero_scroll": "Scroll to explore",
        "hero_badge": "OPEN TO WORK • 2026 • ",
        "notes": {
            "id": "Huu Su · Thai Nguyen · ICTU '27",
            "todo_title": "Today's to-do",
            "todo_done": ["write booking API", "deploy to EC2"],
            "todo_now": "find an internship (in progress)",
            "quote": "“Read the logs first, guess later.”",
            "status": "Open to internship · Backend / Web Dev",
        },
        "marquee_dark": ["JAVA", "SPRING BOOT", "MYSQL", "REST API", "REACT", "DOCKER", "GITHUB ACTIONS", "AWS"],
        "marquee_yellow": ["read the logs first", "test before merging", "deploy before sleep", "hobbies: coding & football"],
        "about_eyebrow": "About",
        "about_h2_pre": "Hi, I'm ",
        "about_h2_hl": "Ban Huu Su",
        "about_h2_post": ".",
        "polaroid_cap": "Huu Su, 2026",
        "lead": "Final-year Information Technology student at ICTU, currently a Web Backend intern at CodeGym. I focus on backend development with Java and Spring Boot: designing RESTful APIs, MySQL databases, authentication, and authorization. I also work on React frontends when needed and deploy applications to servers with Docker and GitHub Actions.",
        "lead_note": "I use AI coding agents in some projects; design, review, testing, and deployment remain my responsibility.",
        "about_tags": ["Backend", "Java · Spring Boot", "REST API", "Docker"],
        "facts": [
            {"val": "3.66/4.0", "num": 3.66, "dec": 2, "suffix": "/4.0", "label": "GPA at ICTU"},
            {"val": "3rd prize", "label": "ICTU Online Judge 2024"},
            {"val": "06/2026", "label": "Started Web Backend internship at CodeGym"},
            {"val": "2 products", "num": 2, "dec": 0, "suffix": " products", "label": "Running live on AWS EC2"},
        ],
        "proj_eyebrow": "Projects",
        "proj_h2": "Things I've built",
        "proj_sub": "Both projects are open source on GitHub and running live on AWS EC2.",
        "proj_hint": "click a card to inspect details & screenshots",
        "proj_open": "View details",
        "modal_close": "Close",
        "projects": [
            {
                "id": "stayaway",
                "name": "StayAway — Property Management System (PMS)",
                "short_name": "StayAway (PMS)",
                "meta": "Team project · Internship at CodeGym · 2026",
                "summary": "Property management platform: layered Spring Boot REST API, bookings, role-based access, JUnit/Mockito & AWS EC2 CI/CD.",
                "cover": "roomi-home.webp", "cover_alt": "StayAway booking home page",
                "shots": [
                    {"img": "roomi-home.webp", "alt": "StayAway booking home page", "label": "Booking Home", "w": 1200, "h": 750},
                    {"img": "roomi-room-map.webp", "alt": "StayAway admin room map by floor", "label": "Room Map", "w": 1200, "h": 750},
                ],
                "points": [
                    "Built layered RESTful APIs with Spring Boot and Spring Data JPA; collaborated using Git flow, pull requests, and Jira.",
                    "Core workflows: bookings with overlap checks, check-in/check-out, room-tier deposits, invoices and discounts, housekeeping, and revenue reports (ADR, RevPAR).",
                    "Security: server-side session token authentication, role-based access control, masking sensitive data (ID/phone) by role, and audit logging.",
                    "Tested with JUnit 5 and Mockito; containerized with Docker, automated CI/CD via GitHub Actions, and deployed on AWS EC2 with HTTPS.",
                ],
                "tags": ["Java 17", "Spring Boot 3", "Spring Data JPA", "MySQL 8", "React 18", "Docker", "GitHub Actions", "AWS EC2"],
                "links": [("Live demo", "https://stay.shyit.id.vn", True), ("Source code", "https://github.com/dargits/roomi", False)],
            },
            {
                "id": "websec",
                "name": "WebSec Check — Website Security Configuration Checker",
                "short_name": "WebSec Check",
                "meta": "Personal project · Dec 2026",
                "summary": "Playwright-powered A–F security scanner, client-side WebRTC & browser fingerprint checks, sandboxed on AWS EC2.",
                "cover": "websec-home-en.webp", "cover_alt": "WebSec Check home page",
                "shots": [
                    {"img": "websec-home-en.webp", "alt": "WebSec Check home page", "label": "Home", "w": 1200, "h": 743},
                    {"img": "websec-result.webp", "alt": "WebSec Check A–F security configuration scan result", "label": "Scan Result", "w": 1200, "h": 743},
                    {"img": "websec-fingerprint.webp", "alt": "Browser fingerprint and WebRTC IP leak report", "label": "Fingerprint & WebRTC", "w": 1200, "h": 743},
                ],
                "points": [
                    "Uses Playwright to open websites in real Chromium, grading HTTPS, security headers, cookies, and mixed content A–F with suggested fixes.",
                    "Includes client-side pages for WebRTC IP leak checks, timezone consistency, and browser fingerprinting.",
                    "Multi-layer SSRF protection; runs sandboxed Chromium in Docker on AWS EC2, deployed with GitHub Actions + OIDC.",
                ],
                "tags": ["TypeScript", "Node.js", "React", "Playwright", "Docker", "AWS EC2"],
                "links": [("Live demo", "https://websec.shyit.id.vn/en", True), ("Source code", "https://github.com/dargits/websec-check", False)],
            },
        ],
        "skills_eyebrow": "Skills",
        "skills_h2": "Technologies I've used",
        "skills": [
            ("Backend", ["Java", "Spring Boot", "Spring Data JPA", "PHP", "RESTful API", "MVC"]),
            ("Database", ["MySQL"]),
            ("Security & Auth", ["Session/Token-based Authentication", "Role-based access control"]),
            ("Testing", ["JUnit 5", "Mockito", "Postman"]),
            ("Frontend", ["HTML", "CSS", "JavaScript", "TypeScript", "React (basic)"]),
            ("Tools & Deployment", ["Git", "Maven", "Docker", "GitHub Actions", "Linux", "Nginx", "AWS EC2"]),
        ],
        "proc_eyebrow": "Process",
        "proc_h2": "How I build a feature",
        "proc_steps": [
            ("01", "Understand specs", "business logic & data flow", "Read requirements carefully, map out flows and edge cases before writing code."),
            ("02", "Design", "API & database", "Design endpoints, DTOs, and database tables; plan access control upfront."),
            ("03", "Code & test", "review every layer", "Write layered code, test with JUnit/Mockito and Postman, and carefully review AI-assisted code."),
            ("04", "Deploy", "Docker & CI/CD", "Containerize with Docker, run GitHub Actions pipelines, read logs, and fix issues on the live server."),
        ],
        "log_title": "Deployment issues I debugged myself",
        "log_cmd": "cat ~/deploy-debug.log",
        "deploy_fixes": [
            ("Server ran out of disk space while pulling Docker images", "cleaned up old images before pulling."),
            ("GitHub Actions denied by AWS (OIDC)", "inspected token claims and fixed the trust policy."),
            ("Chromium failed to run with sandbox on Ubuntu 26.04", "wrote custom AppArmor and seccomp profiles."),
            ("App logged wrong client IP behind Docker proxy", "reconfigured trust proxy settings."),
        ],
        "journey_eyebrow": "Journey",
        "journey_h2": "Education and experience",
        "journey": [
            ("Jun 2026 – now", "Web Backend Intern · CodeGym", "Building StayAway in a team using Git flow, Jira, and pull requests."),
            ("2023 – 2027", "University of Information and Communication Technology (ICTU)", "Information Technology, GPA 3.66/4.0, Third prize at ICTU Online Judge 2024."),
        ],
        "contact_eyebrow": "Contact",
        "contact_h2": "Let's work together",
        "contact_p": "I'm looking for a Backend / Web Developer internship or fresher opportunity. I'd be happy to hear from you.",
        "copy_email": "Copy email",
        "copied": "Copied!",
        "footer_word": "HUU SU",
        "footer_copy": "© {year} Ban Huu Su",
        "top": "Back to top",
    },
}

e = html.escape


def split_letters(word, start_delay=0, stamp_o=False):
    out = []
    for i, ch in enumerate(word):
        d = start_delay + i * 55
        if ch == "O" and stamp_o:
            out.append(
                f'<span class="hero-o" style="--d:{d}ms" aria-hidden="true">'
                f'<span class="hero-o-ring"></span>'
                f'<span class="hero-o-code">&lt;/&gt;</span>'
                f'</span>'
            )
        else:
            out.append(f'<span class="hero-char" style="--d:{d}ms" aria-hidden="true">{e(ch)}</span>')
    return "".join(out)


def fact_html(f, i):
    attrs = ""
    if "num" in f:
        attrs = f' data-count="{f["num"]}" data-dec="{f["dec"]}" data-suffix="{e(f["suffix"])}"'
    return (
        f'<div class="fact reveal" data-delay="{i * 80}">'
        f'<div class="fact-num-wrap"><span class="fact-hl" aria-hidden="true"></span>'
        f'<b class="fact-val"{attrs}>{e(f["val"])}</b></div>'
        f'<span class="fact-label">{e(f["label"])}</span>'
        f'</div>'
    )


def project_card_and_modal(p, t, base, idx):
    angle = "-1.6deg" if idx == 0 else "1.8deg"
    fastener = '<span class="pin pin-red" aria-hidden="true"></span>' if idx == 0 else '<span class="tape tape-top" aria-hidden="true"></span>'
    tags = "".join(f'<span class="chip">{e(tag)}</span>' for tag in p["tags"][:5])
    all_tags = "".join(f'<span class="chip">{e(tag)}</span>' for tag in p["tags"])
    points = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    links = "".join(
        f'<a class="btn {"btn-ink" if primary else "btn-paper"}" href="{e(u)}" target="_blank" rel="noopener">'
        f'{ICON["arrow_ne"] if primary else ICON["github"]}<span>{e(l)}</span></a>'
        for l, u, primary in p["links"]
    )
    imgs = []
    tabs = []
    for i, s in enumerate(p["shots"]):
        active = " is-active" if i == 0 else ""
        imgs.append(
            f'<img class="modal-img{active}" data-slide="{i}" '
            f'src="{base}assets/img/{s["img"]}" alt="{e(s["alt"])}" '
            f'width="{s["w"]}" height="{s["h"]}" loading="lazy" decoding="async">'
        )
        tabs.append(
            f'<button class="modal-tab{active}" type="button" data-slide="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
            f'{e(s["label"])}</button>'
        )

    cover_h = p["shots"][0]["h"]
    card = (
        f'<article class="polaroid project-polaroid reveal" style="--r:{angle}" data-delay="{idx * 100}">'
        f'{fastener}'
        f'<button class="polaroid-trigger" type="button" data-open-modal="modal-{p["id"]}" aria-haspopup="dialog" aria-controls="modal-{p["id"]}">'
        f'<div class="polaroid-frame">'
        f'<img src="{base}assets/img/{p["cover"]}" alt="{e(p["cover_alt"])}" width="1200" height="{cover_h}" loading="lazy" decoding="async">'
        f'</div>'
        f'<div class="polaroid-foot">'
        f'<div>'
        f'<p class="project-meta">{e(p["meta"])}</p>'
        f'<h3 class="hand project-title">{e(p["short_name"])}</h3>'
        f'<p class="project-summary">{e(p["summary"])}</p>'
        f'</div>'
        f'<span class="circle-arrow" aria-hidden="true">{ICON["arrow_ne"]}</span>'
        f'</div>'
        f'</button>'
        f'<div class="polaroid-tags">{tags}</div>'
        f'<details class="nojs-details">'
        f'<summary>{e(t["proj_open"])}</summary>'
        f'<ul class="case-points">{points}</ul>'
        f'<div class="case-links">{links}</div>'
        f'</details>'
        f'</article>'
    )

    modal = (
        f'<dialog class="case-modal" id="modal-{p["id"]}" aria-labelledby="modal-title-{p["id"]}">'
        f'<div class="modal-card">'
        f'<div class="modal-head">'
        f'<div>'
        f'<p class="project-meta">{e(p["meta"])}</p>'
        f'<h3 class="hand modal-title" id="modal-title-{p["id"]}">{e(p["name"])}</h3>'
        f'</div>'
        f'<button class="modal-close" type="button" data-close-modal aria-label="{e(t["modal_close"])}">{ICON["close"]}</button>'
        f'</div>'
        f'<div class="modal-gallery" data-modal-gallery>'
        f'<div class="modal-stage">{"".join(imgs)}</div>'
        f'<div class="modal-tabs" role="group" aria-label="{e(p["short_name"])} screenshots">{"".join(tabs)}</div>'
        f'</div>'
        f'<ul class="case-points">{points}</ul>'
        f'<div class="modal-tags">{all_tags}</div>'
        f'<div class="case-links">{links}</div>'
        f'</div>'
        f'</dialog>'
    )
    return card, modal


def page(t):
    base = "/"
    ids = [a[1:] for a, _ in t["nav"]]
    contact_id = t["nav_cta_href"][1:]

    nav_links = "".join(f'<li><a class="nav-link" href="{a}">{e(l)}</a></li>' for a, l in t["nav"])
    footer_nav = "".join(f'<a href="{a}">{e(l)}</a>' for a, l in t["nav"]) + f'<a href="#{contact_id}">{e(t["contact_eyebrow"])}</a>'

    m_dark_items = "".join(f'<span>{e(x)}</span><span class="m-star" aria-hidden="true">✦</span>' for x in t["marquee_dark"])
    m_yellow_items = "".join(f'<span>“{e(x)}”</span><span class="m-star-ink" aria-hidden="true">✦</span>' for x in t["marquee_yellow"])

    facts_html = "".join(fact_html(f, i) for i, f in enumerate(t["facts"]))

    proj_cards = []
    proj_modals = []
    for idx, p in enumerate(t["projects"]):
        c, m = project_card_and_modal(p, t, base, idx)
        proj_cards.append(c)
        proj_modals.append(m)

    skills_html = "".join(
        f'<article class="torn-note {NOTE_COLORS[i % len(NOTE_COLORS)]} reveal" style="--r:{NOTE_ANGLES[i % len(NOTE_ANGLES)]}" data-delay="{i * 65}">'
        f'<span class="tape tape-corner" aria-hidden="true"></span>'
        f'<div class="skill-top">'
        f'<span class="skill-num">0{i + 1}</span>'
        f'<span class="skill-ico" aria-hidden="true">{ICON[SKILL_ICONS[i % len(SKILL_ICONS)]]}</span>'
        f'</div>'
        f'<h3>{e(name)}</h3>'
        f'<div class="skill-chips">{"".join(f"<span class=skill-chip>{e(item)}</span>" for item in items)}</div>'
        f'</article>'
        for i, (name, items) in enumerate(t["skills"])
    )

    steps_html = "".join(
        f'<div class="proc-step reveal" data-delay="{i * 80}">'
        f'<div class="proc-circle"><span class="proc-num">{e(num)}</span><span class="proc-dot" aria-hidden="true"></span></div>'
        f'<h3>{e(title)}</h3>'
        f'<p class="hand proc-sub">{e(sub)}</p>'
        f'<p class="proc-desc">{e(desc)}</p>'
        f'</div>'
        for i, (num, title, sub, desc) in enumerate(t["proc_steps"])
    )

    log_lines = "".join(
        f'<div class="log-line" data-log-line>'
        f'<span class="log-x" aria-hidden="true">✗</span> '
        f'<span class="log-prob">{e(prob)}</span> '
        f'<span class="log-arr" aria-hidden="true">→</span> '
        f'<span class="log-fix"><span class="log-check" aria-hidden="true">✓</span> {e(fix)}</span>'
        f'</div>'
        for prob, fix in t["deploy_fixes"]
    )

    journey_html = "".join(
        f'<article class="tl-note reveal" style="--r:{"-1.2deg" if i % 2 == 0 else "1.3deg"}" data-delay="{i * 110}">'
        f'<span class="pin {"pin-red" if i % 2 == 0 else "pin-blue"}" aria-hidden="true"></span>'
        f'<div class="tl-when">{e(w)}</div>'
        f'<h3>{e(h)}</h3>'
        f'<p>{e(d)}</p>'
        f'</article>'
        for i, (w, h, d) in enumerate(t["journey"])
    )

    todo_done = "".join(f'<li class="is-done"><s>{e(item)}</s> <span class="check-red" aria-hidden="true">✓</span></li>' for item in t["notes"]["todo_done"])
    about_tags = "".join(f'<span class="neo-tag">{e(tag)}</span>' for tag in t["about_tags"])
    roles_json = e(json.dumps(t["hero_roles"], ensure_ascii=False))

    url = SITE + t["path"]
    other_lang = "en" if t["lang"] == "vi" else "vi"
    ld = {
        "@context": "https://schema.org", "@type": "Person",
        "name": "Bàn Hữu Sự", "alternateName": "Ban Huu Su", "url": url,
        "jobTitle": "Backend Developer (Java / Spring Boot)", "email": f"mailto:{EMAIL}",
        "image": SITE + "/assets/img/avatar.webp",
        "address": {"@type": "PostalAddress", "addressLocality": "Thái Nguyên", "addressCountry": "VN"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "ICTU"},
        "knowsAbout": ["Java", "Spring Boot", "Spring Data JPA", "MySQL", "RESTful API", "React", "Docker", "GitHub Actions", "AWS EC2"],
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
<meta name="theme-color" content="#E9E6E1">
<meta property="og:type" content="profile">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-{t["lang"]}.png">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/archivo-black-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/be-vietnam-pro-vietnamese-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/patrick-hand-vietnamese-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/style.css">
<script>document.documentElement.classList.add('js');</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="{base}assets/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<div class="scroll-progress" aria-hidden="true"><span class="scroll-progress-bar"></span></div>
<div class="cursor-dot" aria-hidden="true"></div>

<!-- Inline SVG stamp filter (zero external request) -->
<svg class="svg-defs" aria-hidden="true" width="0" height="0">
  <defs>
    <filter id="stamp-ink">
      <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.2" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
</svg>

<header class="nav" id="site-header">
  <div class="container nav-inner">
    <a class="brand" href="{t["path"]}">
      <span class="brand-hand hand">Hữu Sự</span>
      <span class="brand-sub">PORTFOLIO</span>
    </a>
    <nav aria-label="Main">
      <ul class="menu" id="menu">
        {nav_links}
        <li class="menu-mobile-actions">
          <a class="lang-btn" href="{t["other"]}" hreflang="{other_lang}" lang="{other_lang}">{t["other_label"]}</a>
          <a class="btn btn-ink btn-sm" href="#{contact_id}">{e(t["nav_cta"])}</a>
        </li>
      </ul>
    </nav>
    <div class="nav-actions">
      <a class="lang-btn" href="{t["other"]}" hreflang="{other_lang}" lang="{other_lang}">{t["other_label"]}</a>
      <a class="btn btn-ink btn-sm" href="#{contact_id}">{e(t["nav_cta"])}</a>
      <button class="burger" type="button" aria-controls="menu" aria-expanded="false" aria-label="{e(t["menu_label"])}">
        <span class="ico-open">{ICON["menu"]}</span>
        <span class="ico-close">{ICON["close"]}</span>
      </button>
    </div>
  </div>
</header>

<main id="main">
  <!-- ===== HERO ===== -->
  <section class="hero" data-hero>
    <div class="container hero-stage">
      <svg class="hero-strings" viewBox="0 0 1200 620" fill="none" aria-hidden="true" preserveAspectRatio="none">
        <path class="draw-string" d="M165 92 C 330 22, 460 155, 620 78 C 780 12, 920 120, 1045 86" stroke="#D42A20" stroke-width="2.2" stroke-linecap="round"/>
        <path class="draw-string" d="M150 480 C 310 560, 480 440, 650 520 C 810 585, 930 470, 1060 495" stroke="#D42A20" stroke-width="2" stroke-linecap="round" opacity=".82"/>
      </svg>

      <aside class="sticky-note note-yellow hero-note n-tl" style="--r:-3deg;--d:360ms" data-parallax="14">
        <span class="pin pin-red" aria-hidden="true"></span>
        <p class="hand">{e(t["notes"]["id"])}</p>
      </aside>

      <aside class="sticky-note note-cream hero-note n-tr" style="--r:2.6deg;--d:440ms" data-parallax="-16">
        <span class="pin pin-blue" aria-hidden="true"></span>
        <p class="note-head hand">{e(t["notes"]["todo_title"])}</p>
        <ul class="todo-list">
          {todo_done}
          <li>{e(t["notes"]["todo_now"])}</li>
        </ul>
      </aside>

      <aside class="sticky-note note-blue hero-note n-bl" style="--r:-2.2deg;--d:520ms" data-parallax="12">
        <span class="pin pin-red" aria-hidden="true"></span>
        <p class="hand note-quote">{e(t["notes"]["quote"])}</p>
      </aside>

      <aside class="sticky-note note-pink hero-note n-br" style="--r:2.8deg;--d:600ms" data-parallax="-12">
        <span class="pin pin-blue" aria-hidden="true"></span>
        <p class="hand">{e(t["notes"]["status"])}</p>
      </aside>

      <div class="hero-center" data-parallax="6">
        <h1 class="hero-word" aria-label="{e(t["hero_aria"])}">
          <span class="hero-line">{split_letters("PORT", 0, stamp_o=True)}</span>
          <span class="hero-line">{split_letters("FOLIO", 220, stamp_o=False)}</span>
        </h1>

        <div class="hero-role-wrap">
          <span class="hand hero-role" data-roles="{roles_json}">{e(t["hero_roles"][0])}</span>
          <svg class="hand-underline" viewBox="0 0 240 16" fill="none" aria-hidden="true">
            <path class="draw-stroke" d="M4 11 C 58 4, 152 14, 236 6" stroke="#D42A20" stroke-width="3.5" stroke-linecap="round"/>
          </svg>
        </div>

        <a class="scroll-pill" href="#{ids[0]}">
          <span>{e(t["hero_scroll"])}</span>
          <span aria-hidden="true">↓</span>
        </a>
      </div>

      <div class="stamp-badge" aria-hidden="true">
        <svg viewBox="0 0 140 140" class="stamp-spin">
          <defs>
            <path id="badge-circle" d="M 70,70 m -48,0 a 48,48 0 1,1 96,0 a 48,48 0 1,1 -96,0"/>
          </defs>
          <text font-size="9.4" font-weight="700" fill="#161616">
            <textPath href="#badge-circle" startOffset="0%" textLength="300" lengthAdjust="spacing">{e(t["hero_badge"])}{e(t["hero_badge"])}</textPath>
          </text>
        </svg>
        <span class="stamp-center-dot"></span>
      </div>
    </div>
  </section>

  <!-- ===== DUAL ANGLED MARQUEE ===== -->
  <div class="marquee-band" aria-hidden="true">
    <div class="marquee-strip strip-dark">
      <div class="marquee-track">
        <div class="marquee-group">{m_dark_items}</div>
        <div class="marquee-group">{m_dark_items}</div>
      </div>
    </div>
    <div class="marquee-strip strip-yellow">
      <div class="marquee-track is-reverse">
        <div class="marquee-group hand">{m_yellow_items}</div>
        <div class="marquee-group hand">{m_yellow_items}</div>
      </div>
    </div>
  </div>

  <!-- ===== ABOUT + FACTS ===== -->
  <section id="{ids[0]}" class="section">
    <div class="container">
      <div class="about-grid">
        <div class="about-photo-col reveal">
          <figure class="polaroid avatar-polaroid" style="--r:-2.5deg">
            <span class="tape tape-top" aria-hidden="true"></span>
            <svg class="doodle-crown" viewBox="0 0 60 44" fill="none" aria-hidden="true">
              <path class="draw-on-scroll" d="M6 34 L12 10 L26 22 L34 6 L44 22 L54 12 L50 36 Z" stroke="#D42A20" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
            </svg>
            <div class="polaroid-frame avatar-frame">
              <img src="{base}assets/img/avatar.webp" alt="Bàn Hữu Sự" width="320" height="320" fetchpriority="high">
            </div>
            <figcaption class="hand polaroid-cap">{e(t["polaroid_cap"])}</figcaption>
          </figure>
        </div>

        <div class="about-copy reveal" data-delay="90">
          <p class="eyebrow">{e(t["about_eyebrow"])}</p>
          <h2 class="about-h2">
            {e(t["about_h2_pre"])}<span class="hl-wrap"><span class="hl-bar" aria-hidden="true"></span><span class="hl-text">{e(t["about_h2_hl"])}</span></span>{e(t["about_h2_post"])}
          </h2>
          <p class="lead">{e(t["lead"])}</p>
          <p class="lead-note">{e(t["lead_note"])}</p>
          <div class="about-tags-row">
            <div class="about-tags">{about_tags}</div>
            <svg class="doodle-arrow" viewBox="0 0 74 32" fill="none" aria-hidden="true">
              <path class="draw-on-scroll" d="M4 22 C 22 26, 44 10, 66 14 M58 7 L68 14 L57 22" stroke="#D42A20" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
        </div>
      </div>

      <div class="facts-grid">{facts_html}</div>
    </div>
  </section>

  <!-- ===== PROJECTS (POLAROIDS + DIALOG CASE STUDIES) ===== -->
  <section id="{ids[1]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["proj_eyebrow"])}</p>
        <h2 class="u-red">
          <span>{e(t["proj_h2"])}</span>
          <svg class="title-underline" viewBox="0 0 260 14" fill="none" aria-hidden="true">
            <path class="draw-on-scroll" d="M3 10 C 78 3, 182 12, 257 5" stroke="#D42A20" stroke-width="3.5" stroke-linecap="round"/>
          </svg>
        </h2>
        <p class="sub">{e(t["proj_sub"])}</p>
        <p class="hand proj-hint">↘ {e(t["proj_hint"])}</p>
      </div>
      <div class="projects-grid">{"".join(proj_cards)}</div>
    </div>
  </section>

  <!-- ===== SKILLS (TORN-EDGE PASTEL NOTES) ===== -->
  <section id="{ids[2]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["skills_eyebrow"])}</p>
        <h2 class="u-red">
          <span>{e(t["skills_h2"])}</span>
          <svg class="title-underline" viewBox="0 0 260 14" fill="none" aria-hidden="true">
            <path class="draw-on-scroll" d="M4 9 C 86 12, 174 3, 256 8" stroke="#D42A20" stroke-width="3.5" stroke-linecap="round"/>
          </svg>
        </h2>
      </div>
      <div class="skills-grid">{skills_html}</div>
    </div>
  </section>

  <!-- ===== PROCESS (4 STEPS + TAPED DEPLOY DEBUG LOG) ===== -->
  <section id="{ids[3]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["proc_eyebrow"])}</p>
        <h2>{e(t["proc_h2"])}</h2>
      </div>

      <div class="process-grid">{steps_html}</div>

      <div class="log-paper reveal" data-log-terminal style="--r:-0.6deg">
        <span class="tape tape-tl" aria-hidden="true"></span>
        <span class="tape tape-tr" aria-hidden="true"></span>
        <div class="log-head">
          <span class="log-dots" aria-hidden="true"><i></i><i></i><i></i></span>
          <span class="log-title">{e(t["log_title"])}</span>
        </div>
        <div class="log-body">
          <div class="log-prompt"><span class="log-user">su@ec2</span>:<span class="log-dir">~</span>$ <span class="log-cmd" data-log-cmd>{e(t["log_cmd"])}</span></div>
          <div class="log-output">{log_lines}</div>
          <div class="log-cursor-row" aria-hidden="true"><span class="log-user">su@ec2</span>:<span class="log-dir">~</span>$ <span class="log-caret"></span></div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===== JOURNEY (RED STRING TIMELINE) ===== -->
  <section id="{ids[4]}" class="section">
    <div class="container">
      <div class="section-head reveal">
        <p class="eyebrow">{e(t["journey_eyebrow"])}</p>
        <h2>{e(t["journey_h2"])}</h2>
      </div>
      <div class="timeline" data-timeline>
        <div class="timeline-string" aria-hidden="true"><span class="timeline-fill"></span></div>
        {journey_html}
      </div>
    </div>
  </section>

  <!-- ===== CONTACT ===== -->
  <section id="{contact_id}" class="section contact-section">
    <div class="container">
      <div class="contact-box reveal" style="--r:-0.5deg">
        <span class="tape tape-top" aria-hidden="true"></span>
        <p class="eyebrow">{e(t["contact_eyebrow"])}</p>
        <h2 class="contact-h2">{e(t["contact_h2"])}<span class="red-q">?</span></h2>
        <p class="sub contact-sub">{e(t["contact_p"])}</p>
        <div class="contact-actions">
          <a class="btn btn-ink btn-lg" href="mailto:{EMAIL}">{ICON["mail"]}<span>{EMAIL}</span></a>
          <button class="btn btn-yellow btn-lg copy-btn" type="button" data-copy="{EMAIL}" data-label="{e(t["copy_email"])}" data-copied="{e(t["copied"])}">
            {ICON["copy"]}
            <span class="copy-text">{e(t["copy_email"])}</span>
          </button>
          <a class="btn btn-paper btn-lg" href="{GITHUB}" target="_blank" rel="noopener">{ICON["github"]}<span>github.com/dargits</span></a>
        </div>
        <p class="hand copy-toast" id="copy-toast" aria-live="polite"></p>
      </div>
    </div>
  </section>
</main>

<!-- ===== FOOTER (BLACK TORN PAPER) ===== -->
<footer class="site-footer">
  <div class="footer-torn" aria-hidden="true"></div>
  <div class="container footer-inner">
    <div class="footer-top">
      <nav class="footer-nav" aria-label="Footer">{footer_nav}</nav>
      <button class="btn btn-paper btn-sm back-top" type="button" aria-label="{e(t["top"])}">
        {ICON["arrow_up"]}<span>{e(t["top"])}</span>
      </button>
    </div>
    <svg class="footer-giant" viewBox="0 0 1000 170" aria-hidden="true">
      <text x="500" y="142" text-anchor="middle" font-size="148" font-weight="800" fill="none" stroke="rgba(250,248,244,0.24)" stroke-width="2.5">{e(t["footer_word"])}</text>
    </svg>
    <div class="footer-bottom">
      <span>{t["footer_copy"].replace("{year}", '<span id="year">2026</span>')}</span>
      <span>shyit.id.vn</span>
    </div>
  </div>
</footer>

{"".join(proj_modals)}
</body>
</html>
'''


root = Path(__file__).parent
(root / "index.html").write_text(page(TEXT["vi"]), encoding="utf-8", newline="\n")
(root / "en").mkdir(exist_ok=True)
(root / "en" / "index.html").write_text(page(TEXT["en"]), encoding="utf-8", newline="\n")
print("built index.html and en/index.html")
