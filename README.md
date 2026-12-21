# Portfolio — Bàn Hữu Sự

Trang giới thiệu cá nhân tại **https://shyit.id.vn** (tiếng Việt) và **https://shyit.id.vn/en/** (English).

- HTML/CSS/JS thuần, không framework, không thư viện ngoài; font Be Vietnam Pro tự host.
- Responsive, giao diện tối, hiệu ứng nhẹ (tôn trọng `prefers-reduced-motion`), nút lên đầu trang.
- SEO: title/description riêng từng ngôn ngữ, `hreflang`, canonical, Open Graph, JSON-LD `Person`, sitemap.
- Deploy tự động lên GitHub Pages bằng GitHub Actions mỗi khi push lên `main`.

## Sửa nội dung

Toàn bộ chữ nằm trong `build.py` (từ điển `TEXT`, có `vi` và `en`). Sửa xong chạy:

```bash
python3 build.py
```

rồi commit cả `index.html` và `en/index.html`. Workflow sẽ báo lỗi nếu quên chạy lệnh build.

## Cấu trúc

```
index.html            # trang tiếng Việt (sinh từ build.py)
en/index.html         # trang tiếng Anh (sinh từ build.py)
assets/style.css      # giao diện
assets/main.js        # menu mobile, hiệu ứng cuộn, nút lên đầu trang
assets/fonts/         # Be Vietnam Pro (SIL OFL)
assets/img/           # ảnh đại diện, ảnh dự án, ảnh Open Graph
404.html, robots.txt, sitemap.xml, favicon.svg, CNAME
.github/workflows/pages.yml
```
