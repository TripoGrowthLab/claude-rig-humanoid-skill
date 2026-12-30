# Gắn xương cho nhân vật tĩnh bằng Claude Code và kiểm tra dáng đi

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · **Tiếng Việt** · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code có thể gọi dịch vụ gắn xương đã kết nối. Trong ví dụ này, chúng tôi dùng Tripo Studio MCP qua Codex để thêm bộ xương và dáng đi cho nhà thám hiểm. Blender kiểm tra trọng số và bước chân.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Chạy ví dụ trên máy

Chạy riêng từng lệnh từ thư mục gốc với Blender 5.2.2. Lệnh đầu kiểm tra mẫu. Lệnh sau mô phỏng lỗi trong bộ nhớ và phải báo lỗi.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Nội dung cần kiểm tra

Có 65 xương, cả 16.507 đỉnh đều có trọng số và hai chân bước luân phiên. Xóa trọng số của một đỉnh phải khiến phép thử thất bại. Quan sát cả khuỷu tay và đầu gối.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Kết quả đo](docs/results.md) · [Quy trình và khắc phục sự cố](docs/workflow.md) · [Chỉ dẫn cho tác nhân](SKILL.md)

## Tạo mô hình của bạn

Sau khi cài các phần phụ thuộc, bạn có thể chạy ví dụ ngoại tuyến. Để tạo mô hình mới, hãy dùng Tripo Studio MCP trong một tác nhân tương thích. Chỉ dán yêu cầu dưới đây nếu chưa kết nối.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Đăng nhập qua trình duyệt và kiểm tra các công cụ. Xác nhận dữ liệu đầu vào và số tín dụng ước tính trước khi chạy tác vụ trên đám mây. Không cung cấp thông tin đăng nhập trong cuộc trò chuyện.

[Tripo Studio MCP · Hướng dẫn kết nối](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Ví dụ do AI tạo](NOTICE.md) · [JSON](docs/run.json)
