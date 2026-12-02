# Faceless Animation — ajan uygulama kılavuzu

Bu modül, mevcut Workbench motorunu değiştirmeden üç **özgün, prosedürel animasyon başlangıcı** sağlar. Bunlar içerik üretim şablonlarıdır; herhangi bir konuyu otomatik sinematik filme çeviren model değildir. Ajan senaryoya uygun yeni sahne geometrisi, hareket ve kompozisyon yazmalıdır.

## Başlangıç ve kaynak

Videonun [bölüm açıklamaları](https://zolotube.com/watch?v=GrFez9F0TF4) 27 Kasım 2026 tarihli eğitimin üç stili, senaryo, yeniden kullanım ve maliyet başlıklarını doğruluyor. [Higgsfield rehberi](https://higgsfield.ai/de/@adilinthewildtempo/blogs/how-to-make-viral-faceless-shorts-using-claude-code) doğrudan tam metin olarak alınamadı. [Higgsfield stickman skill](https://higgsfield.ai/skills/stickman-cartoon) ChatGPT dahil desteklenen ajanları gösteriyor; hesap, erişim ve kredi gereksinimleri geçerli. Yerel yol bu servisi çağırmaz.

## Ajanın uygulama sırası

1. AI_START.md, AGENTS.md, reference/faceless-shorts-agents-tr.md, reference/production.md oku; doctor --json çalıştır. Python, FFmpeg, FFprobe, gerekli font ve kodlayıcıları; 3D için Blender'ın gerçek sürümünü doğrula. Kullanıcı araştırma ve varlık hakları tercihlerini editorial-intake.md uyarınca ele al.
2. Her video için yeni jobs/<slug>/ klasörü aç. Brief, doğrulanmış kaynaklar, stil kartı, özgün senaryo ve sahne planını work/ altında sakla. Plan: sahne kimliği, anlatım, yaklaşık süre, görsel eylem, kamera, altyazı, efekt, varlık kaynağı ve lisans. Öneri 25–45 sn; gerçek ses süresine göre ayarla. Referansın yalnızca teknik özelliklerini analiz et; korunan varlıkları kopyalama.
3. Önce yerel, düşük maliyetli yol. Her sahnenin gerçek konusu ve eylemi için şablonun bir **kopyasını** iş klasöründe geliştir; repo şablonunu veya kullanıcı kaynağını değiştirme. Tek bir yürüyüş demosunu bütün senaryo boyunca tekrar etme. Tutarlı renk, karakter oranı, kamera ve ışık; her sahne anlatımı açıklamalı. Örneğin gölge videosunda çubuk, hareket eden ışık ve farklı gölge uzunluklarını gerçekten göster.
4. İlk olarak 1–3 sn render ve kare incelemesi. Sorunları düzelt; ardından tüm sahneleri ayrı ayrı üret. FFprobe ile gerçek süre, kare boyutu ve codec; tam decode ile dosya bütünlüğü. En az başlangıç/orta/son karelerini görsel olarak incele.
5. Kendi ses kaydı veya lisansı uygun yerel Piper ile anlatım üret; ses yoksa bunu açıkça bildir. Nihai konuşma metnine göre SRT veya production.json captions zamanlarını hizala; gerekirse mevcut yerel Whisper. Ses efektleri ve müzik yalnızca lisanslı veya özgün, sesi bastırmayacak düzeyde.
6. Mevcut produce.py faceless modunda sahne MP4'lerini kullan; örneği examples/production altından incele. Segmentleri gerçek sürelerle, anlatım ve çıktı zaman çizelgesi altyazılarıyla tanımla. Doctor → preview → insan incelemesi → SHA256 onayı → final. Başlık, açıklama, kaynaklar ve kapak önerisi ayrı dosyalar; otomatik yayın yok.
7. Kalite kontrol: özgünlük, konuya uyum, sabit karakter tasarımı, fizik/olgu doğruluğu, 9:16 kadraj, alt/sağ platform arayüzüne taşmayan altyazılar, gerçek ses senkronu, telif, gerçek çıktı ve ücret kaydı. Gerçekçi sentetik içerik için platform açıklama gerekliliklerini güncel olarak kontrol et. Kritik hata varsa teslim etmeden düzelt; kullanıcı onayı olmadan final onayı taklit etme.

## Çalıştırılabilir başlangıçlar

Depo kökünden; Python 3.10+, PATH üzerinde FFmpeg (libx264), FFprobe. 3D için PATH üzerinde Blender (4.2+ önerilir; sürüm ve render desteğini gerçek ortamda kontrol et).

```sh
python workbench.py doctor --json
python integrations/faceless-animation/pixel.py --output jobs/pixel-demo/src/scene.mp4 --seconds 6 --motion walk --palette night
```

Piksel: 180x320 gerçek düşük çözünürlükte çizim, nearest-neighbor 1080x1920, 30 fps, paralaks ve animasyon, sessiz MP4. jump ve day seçenekleri de var. Konuya özgü karakter, mekanizma ve hareket eklemek için frame() kopyasını düzenle. Ağ veya ek Python paketi gerekmez.

```sh
blender --version
blender --background --disable-autoexec --python-exit-code 1 --python integrations/faceless-animation/blender_scene.py -- --style stickman --output jobs/stickman-demo/work/frames --seconds 2
ffmpeg -n -framerate 30 -start_number 1 -i jobs/stickman-demo/work/frames/frame_%04d.png -vf scale=1080:1920 -c:v libx264 -pix_fmt yuv420p jobs/stickman-demo/work/stickman.mp4
```

Tam 3D için --style full3d ve **yeni** çıktı klasörü kullan. Blender betiği gerçek perspektif, geometri, kamera hareketi, ışık ve anahtar kareler içerir. Stickman düz kameraya dönük mesh karakter; full3d hacimli ilkel geometri karakterdir. --final seçeneği 1080x1920 PNG kareleri üretir; varsayılan 360x640 duman testi. .blend dosyası ve PNG kareleri saklanır. Önizlemeyi büyütmek final kalite render'ı değildir. Blender çalışmazsa raporla; piksel/kinetik yazı alternatifini kullanıcı stil tercihini koruyarak sun. Güvenilmeyen .blend/Python çalıştırma.

```sh
ffprobe -v error -show_streams -show_format -of json jobs/pixel-demo/src/scene.mp4
ffmpeg -v error -i jobs/pixel-demo/src/scene.mp4 -f null -
python scripts/produce.py --project jobs/my-short init --mode faceless
```

Son komuttan sonra izinli sahne MP4'lerini yeni projenin src/ klasörüne kopyala, production.json dosyasını gerçek sürelerle doldur. [Üretim sözleşmesi](../../reference/production.md) ile devam et.

## Sürümün sınırları

- Piksel duman testi 2026-12-02: Linux ortamında Git blob SHA 7e3abcfe7effbfd7449a50435c3170dbf541d9a6 ile birebir eşleşen betik çalıştı; deterministik/değişen kareler, 1 sn 1080x1920 30 fps MP4, FFmpeg tam decode ve üzerine yazmayı reddetme doğrulandı (çıktı SHA256 75f6982a3c34a56a41a235c3e236ce926217cb2574f667d943e7e6f656369392). Bu test sesli bir Short veya tüm repo testleri değildir. Blender kurulu olmadığı için 2D/3D render doğrulanmadı; hedef bilgisayarda smoke testlerini çalıştır.
- Otomatik konudan sahne koduna çeviren bağımsız LLM servisi, gelişmiş karakter rig'i, lip-sync, GPU kurulum veya hazır ücretli hesap yok. Ajanın kod yazma ve yerel shell erişimi gerekir; yalnızca sohbet varsa dosyaları ve komutları kullanıcıya ver.
- Higgsfield, Meshy, ElevenLabs veya OpenAI API ancak açık maliyet ve veri aktarımı onayıyla ayrı değerlendirilebilir; ücretsiz rotada kullanılmaz.
- Ana repo testleri: python -m unittest discover -s tests -v. Gerçek Blender duman testi yukarıdaki komutla. Sadece test dosyası var diye test geçti denmez.
