# Pasang kerangka karakter dengan Claude Code dan periksa langkahnya

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · **Bahasa Indonesia** · [ไทย](README.th.md)

Claude Code dapat memanggil layanan rigging yang terhubung. Pada contoh ini, Tripo Studio MCP melalui Codex memberi penjelajah kerangka dan gerakan berjalan. Blender memeriksa bobot dan langkahnya.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Jalankan contoh di komputer

Jalankan perintah secara terpisah dari direktori utama proyek dengan Blender 5.2.2. Perintah pertama menguji contoh. Perintah kedua menyimulasikan masalah di memori dan harus menghasilkan galat.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Hal yang perlu diperiksa

Ada 65 tulang dan 16.507 titik dengan bobot. Kaki melangkah bergantian. Menghapus bobot satu titik harus menggagalkan uji. Amati siku dan lutut.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Hasil pengukuran](docs/results.md) · [Panduan dan pemecahan masalah](docs/workflow.md) · [Petunjuk untuk agen](SKILL.md)

## Buat model sendiri

Setelah dependensi terpasang, contoh dapat dijalankan secara luring. Untuk membuat model baru, gunakan Tripo Studio MCP di agen yang kompatibel. Tempel permintaan berikut hanya jika belum terhubung.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Masuk melalui peramban dan periksa daftar alat. Konfirmasikan masukan dan perkiraan kredit sebelum memulai tugas cloud. Jangan bagikan informasi masuk di obrolan.

[Tripo Studio MCP · Panduan koneksi](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Contoh buatan AI](NOTICE.md) · [JSON](docs/run.json)
