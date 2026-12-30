# Claude Code ile sabit bir karaktere iskelet ekleyip yürüyüşünü sınayın

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Claude Code bağlı bir iskelet kurma hizmetini çağırabilir. Örnekte Codex içinden Tripo Studio MCP ile kâşife iskelet ve yürüyüş ekledik. Blender ağırlıkları ve adımları denetler.

![Walk](docs/preview.gif)

[GLB · static](examples/static.glb) → [GLB · walk](examples/motion.glb) · [MP4 · 30 fps](docs/motion.mp4)

## Örneği yerel olarak çalıştırın

Komutları proje kökünde Blender 5.2.2 ile ayrı ayrı çalıştırın. İlk komut örneği sınar. İkincisi bellekte bir sorun oluşturur ve hata vermelidir.

```sh
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py --
blender -b --factory-startup --python-exit-code 1 --python scripts/check.py -- --control
```

## Kontrol edilecek noktalar

65 kemik ve ağırlık atanmış 16.507 köşe var. Ayaklar sırayla adım atıyor. Tek bir köşeden ağırlıkları silince test başarısız olmalı. Dirsekleri ve dizleri izleyin.

![Motion measurements](docs/motion.svg)

[JSON · walk](docs/sample.json) · [JSON · −1](docs/control.json)

[Ölçüm sonuçları](docs/results.md) · [İş akışı ve sorun giderme](docs/workflow.md) · [Ajan talimatları](SKILL.md)

## Kendi modelinizi oluşturun

Bağımlılıkları yükledikten sonra örneği çevrimdışı çalıştırabilirsiniz. Yeni model için uyumlu bir ajanda Tripo Studio MCP kullanın. Yalnızca bağlantı kurulmamışsa aşağıdaki isteği yapıştırın.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Tarayıcıda oturum açıp araçları kontrol edin. Bulut görevinden önce girdileri ve tahmini kredi tutarını doğrulayın. Sohbette oturum bilgilerinizi paylaşmayın.

[Tripo Studio MCP · Bağlantı kılavuzu](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m40_a_readme_v1) · [Yapay zekâ ile üretilen örnek](NOTICE.md) · [JSON](docs/run.json)
