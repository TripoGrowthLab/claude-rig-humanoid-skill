# ใส่โครงกระดูกให้ตัวละครด้วย Claude Code แล้วตรวจท่าเดิน

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · **ไทย**

Claude Code เรียกใช้บริการริกที่เชื่อมต่อไว้ได้ ตัวอย่างนี้ใช้ Tripo Studio MCP ผ่าน Codex เพื่อใส่โครงกระดูกและท่าเดินให้นักสำรวจ แล้วใช้ Blender ตรวจค่าน้ำหนักกับจังหวะก้าว

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## รันตัวอย่างบนเครื่อง

ใช้ Blender 5.2.2 รันทีละคำสั่งจากโฟลเดอร์หลัก คำสั่งแรกตรวจไฟล์ตัวอย่าง คำสั่งที่สองจำลองข้อผิดพลาดในหน่วยความจำและควรแจ้งข้อผิดพลาด

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## สิ่งที่ต้องตรวจสอบ

มีกระดูก 65 ชิ้น จุดยอดทั้ง 16,507 จุดมีค่าน้ำหนักและเท้าก้าวสลับกัน เมื่อลบค่าน้ำหนักของจุดเดียว การทดสอบต้องไม่ผ่าน สังเกตข้อศอกและหัวเข่าด้วย

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[ผลการวัด](docs/results.md) · [ขั้นตอนและการแก้ปัญหา](docs/workflow.md) · [คำแนะนำสำหรับเอเจนต์](SKILL.md)

## สร้างโมเดลของคุณเอง

เมื่อติดตั้งเครื่องมือแล้วจะรันตัวอย่างแบบออฟไลน์ได้ หากต้องการสร้างโมเดลใหม่ ให้ใช้ Tripo Studio MCP ในเอเจนต์ที่รองรับ วางคำขอด้านล่างเฉพาะเมื่อยังไม่ได้เชื่อมต่อ

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

เข้าสู่ระบบผ่านเบราว์เซอร์แล้วตรวจสอบรายการเครื่องมือ ยืนยันข้อมูลนำเข้าและจำนวนเครดิตโดยประมาณก่อนเริ่มงานบนคลาวด์ อย่าส่งข้อมูลเข้าสู่ระบบในแชต

[Tripo Studio MCP · วิธีเชื่อมต่อ](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [ตัวอย่างที่สร้างด้วย AI](NOTICE.md) · [JSON](docs/run.json)
