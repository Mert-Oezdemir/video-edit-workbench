# ChatGPT / Codex / Claude Code ile yüzsüz Shorts üretimi

Durum: **Mevcut yerel üretim komutlarına bağlı çalışma rehberi ve geliştirme planı.** [Çalıştırılabilir animasyon başlangıçları ve ajan uygulama kılavuzu](../integrations/faceless-animation/README.md) bu rehberi tamamlar. Yeni bir genel amaçlı video motoru, MCP bağlantısı veya test edilmiş bulut entegrasyonu değildir.

## Amaç ve kaynak

İlham: [YouTube eğitimi](https://www.youtube.com/watch?v=GrFez9F0TF4), [Higgsfield rehberi](https://higgsfield.ai/de/@adilinthewildtempo/blogs/how-to-make-viral-faceless-shorts-using-claude-code). Tam transkript ve rehber içeriği bu ekleme sırasında doğrulanamadı; aşağıdaki tasarım özgün, sağlayıcı-bağımsız bir uyarlamadır. Başka bir videonun senaryosunu, karakterlerini, sesini veya skill dosyasını kopyalamaz. Viral başarı garanti edilmez.

## Aynı motor, üç giriş yolu

| Yol | Planlama | Yerel üretim |
|---|---|---|
| ChatGPT sohbeti | Fikir, senaryo, kaynak kontrolü, sahne tarifleri, başlık ve açıklama; gerekirse izinli görseller | Dosyaları kullanıcı proje klasörüne koyar, aşağıdaki Python komutlarını çalıştırır. Sohbet tek başına bilgisayarda FFmpeg çalıştırmış sayılmaz. |
| ChatGPT + Codex | Mevcut hesabın yetkileri içinde repo okuma, dosya hazırlama, yerel komut ve QA | Codex yerel çalışma alanında FFmpeg'i kullanır; bulut oturumunun yerel bilgisayara eriştiği varsayılmaz. |
| Claude Code | Aynı senaryo/sahne sözleşmesi, aynı komutlar | Claude Code yerel proje ortamında aynı motoru çağırır. Higgsfield MCP şart değildir. |

OpenAI [Codex belgeleri](https://developers.openai.com/codex/cli), [ChatGPT ve API faturalandırması](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [Claude Code kurulumu](https://code.claude.com/docs/en/setup). Oturumlu ajan kullanım hakları plan ve limitlere bağlıdır. ChatGPT aboneliği API anahtarı veya sınırsız API kredisi değildir. Varsayılan **ek API ücreti yok**; mevcut abonelik, donanım, elektrik ve indirme maliyetleri ayrı. Otomatik web arayüzü kazıma, gizli API veya ücret sınırı aşma yok.

## Aşamalar ve teslimler

1. Brief: amaç, hedef kitle, dil (varsayılan TR), süre (öneri 25–45 sn), özgün konu, stil, izinler ve araştırma tercihi. [Editoryal intake](editorial-intake.md) uygulanır.
2. Konu seçimi: 5 özgün fikir; kanca netliği, merak, doğrulanabilirlik, görselleştirme ve uygulanabilirliği 1–5 arasında editoryal olarak değerlendir. Puan izlenme tahmini değildir.
3. Senaryo: ilk 1–3 saniyede merak, ortada somut açıklama, sonunda vaat edilen cevap. Her paragraf bir sahne; yanıltıcı başlık, doğrulanmamış iddia veya yapay etkileşim yok. Kaynakları ve varlık lisanslarını work/NOTES.md içinde kaydet.
4. Sahne planı: anlatım, görsel, hareket ve altyazı notları. Önce süreyi yaklaşık planla; kaydedilmiş anlatımın gerçek süresine göre zamanları yeniden hizala.
5. Ses ve görsel: kendi sesin, izinli yerel ses dosyası veya lisansı uygun yerel Piper. Ses yoksa açıkça sessiz önizleme. Görsel için özgün basit grafikler, izinli yerel görseller veya ayrı render.
6. Yerel render: hazır faceless komutu veya çoklu sahne için mevcut produce.py. Çıktı hedefi 1080×1920, 30 fps (gelişmiş yürütücü), MP4.
7. İnsan incelemesi: FFprobe, decode, okunurluk, senkron, ses seviyesi, kadraj, kaynak hakları, gerçekçi sentetik içerik için uygun açıklama/etiket kontrolü. Başlık, açıklama ve kapak önerisini ayrı sakla; otomatik yükleme yok.
8. Yayın sonrası: kullanıcı sağlarsa YouTube Studio verisinden izlenme, kaydırma/izleme ve tutma eğrisini değerlendir. Sonraki videoda tek değişkeni sınamayı öner. Sahte izlenme veya toplu spam yok.

## A — Bugün çalıştırılabilir temel yol (API yok)

Depo kökünden Python 3.10+, FFmpeg/FFprobe, libass ve gerekli kodlayıcıları kontrol et:

```sh
python workbench.py doctor --json
python workbench.py faceless --help
python workbench.py init jobs/faceless-001
```

Aşağıdaki özgün örneği UTF-8 olarak jobs/faceless-001/src/script.txt dosyasına yaz; boş satır sahne ayırır:

```text
Bir gölge neden gün boyunca yer değiştirir?

Güneşin gökyüzündeki görünür konumu değiştikçe ışığın geliş açısı da değişir.

Bir çubuğun sabah uzun olan gölgesi, Güneş yükseldikçe genellikle kısalır.

Aynı çubuğun gölgesini gün içinde birkaç kez işaretleyerek değişimi görebilirsin.
```

```sh
python workbench.py faceless --project jobs/faceless-001 --script src/script.txt
```

Bu **sessiz tipografi tabanlı** bir MP4'tür; aşağıdaki seçenekler yalnızca ilgili varlıklar önceden mevcutsa kullanılır:

```sh
python workbench.py faceless --project jobs/faceless-002 --script src/script.txt --images src/images --narration src/voice.wav
```

İkinci komuttan önce yeni projeyi init ile oluştur ve senaryo, görseller ve ses dosyasını src/ içine yerleştir. Alternatif olarak kurulu Piper ve lisansı doğrulanmış yerel ses modeli ile --piper-model src/model.onnx --voice-license-confirmed kullan. Ses modeli ve görseller ayrıca sağlanır. Eski çıktı üzerine yazma; yeni proje adı kullan. [Türkçe hızlı başlangıç](../QUICKSTART_TR.md).

## B — Videodaki animasyon yaklaşımlarının yerel karşılıkları

| Stil | Önerilen uygulama | Gerçek durum |
|---|---|---|
| Kinetik yazı / fotoğraf | Workbench FFmpeg; isteğe bağlı yerel grafik | Temel komut hazır. |
| 8-bit piksel | Özgün piksel grafikler + kodla kare animasyonu (Python veya Canvas); yerel MP4 | Yerel pixel.py başlangıcı eklendi; konuya özel sahne kodu ve gerçek render doğrulaması gerekir. |
| 2D çöp adam + 3D ortam | Blender'da basit geometrik sahne ve 2D düzlem/çizim; kamera keyframe | [video-uretim-atolyesi Blender entegrasyonu](https://github.com/Mert-Oezdemir/video-uretim-atolyesi/tree/main/integrations/blender-higgsfield) ayrı projedir. |
| Tam 3D | Blender Python ile özgün nesneler, ışık, kamera; yerel render | Yerel blender_scene.py başlangıcı eklendi; Blender kurulumu, render ve donanım kontrolü gerekli. |
| Hareketli grafik | [prompt-motion-studio](https://github.com/Mert-Oezdemir/prompt-motion-studio) veya yerel HyperFrames | Ayrı renderer; Remotion lisansı uygun olmalı, ücretli Pro özellikleri kapalı. |
| AI görsel/video | İsteğe bağlı izinli ChatGPT görselleri (manuel aktarım) veya yerel ComfyUI | Hesap limitleri, donanım, model lisansı; zorunlu değil. Higgsfield, Meshy, ElevenLabs ücretli servisleri varsayılan kapalı. |

Sahne render'ları tek tek src/ veya work/external/ altında tutulur. Mevcut [harici dosya handoff sözleşmesi](free-video-tool-stack.md) ve scripts/external_handoff.py ile uygun kayıt yapılabilir; bu kayıt başka repoyu çalıştırmaz. Harici animasyonları kullanmak için [production.md](production.md) içindeki faceless manifest örneğini temel al, görüntü/video segmentlerini sırala, anlatımı ve çıktı zaman çizelgesi altyazılarını ekle. Mevcut altyapıyı çoğaltma.

```sh
python scripts/produce.py --project jobs/animated-001 init --mode faceless
# src/ varlıklarını hazırla, production.json içindeki yer tutucuları değiştir.
python scripts/produce.py --project jobs/animated-001 doctor
python scripts/produce.py --project jobs/animated-001 preview
# Kullanıcı önizlemeyi izleyip onayladıktan sonra SHA256 yer tutucusunu gerçek değerle değiştir:
python scripts/produce.py --project jobs/animated-001 final --approve-preview SHA256
```

Önizleme 360×640, final 1080×1920; onay, girdi ve önizleme özeti değişirse yenilenir. Animasyon veya sesin otomatik üretildiğini iddia etme. Gerektiğinde ayrı yerel [üretim araçları kataloğuna](free-video-tool-stack.md) bak.

## C — Her üç ajana verilecek ortak prompt

> Video Edit Workbench reposundaki AI_START.md, AGENTS.md, reference/faceless-shorts-agents-tr.md ve ilgili rehberleri oku. Konu: [KONU]. Hedef kitle: [KİTLE]. Dil: Türkçe. Hedef: 25–45 saniye, 9:16, özgün yüzsüz Short. Stil: [tipografi / piksel / çöp adam / 3D]. Varsayılan ek bütçe sıfır; ücretli API, bulut render, izinsiz indirme veya yayın yapma. Önce 5 özgün fikir ve tercih gerekçesi, seçilen senaryo, sahne listesi, doğrulanabilir kaynaklar ve hak durumu, başlık/açıklama önerisi hazırla. Görsel tariflerini sahne sahne ver. Çalışan yerel araçlara erişimin varsa önce doctor çalıştır, yeni proje aç, senaryoyu src/script.txt olarak yaz, mevcut faceless veya produce.py yolunu kullan ve yalnızca önizleme üret. Erişimin yoksa dosyaların tam içeriğini ve manuel komutları ver. Kaynakları koru; ücretli araç veya model kurulumu gerekiyorsa durup bildir. Render gerçekleşmediyse gerçekleşmiş gibi konuşma. Final onayı kullanıcıya ait.

## D — Geliştirme sırası (henüz uygulanmış özellikler değil)

- P0: Var olan yerel faceless komutu ve reviewed manifest ile ilk Türkçe örneği üret; sohbet/Codex/Claude çıktılarının aynı dosya sözleşmesine uyduğunu doğrula.
- P1: Piksel ve Blender çöp adam/tam 3D başlangıç betikleri eklendi; gerçek ortamda smoke render, 10 saniyelik özgün konu demosu ve görsel kalite doğrulaması henüz gerekli.
- P2: Blender ve yerel hareketli grafik modüllerini dosya bazlı handoff ile bağla; her araç için doctor ve Windows/macOS/Linux uyumluluk notu. MCP yalnızca gerçekten gerekiyorsa sandbox'lı proje erişimiyle.
- P3: İsteğe bağlı yerel TTS ve kelime zamanlı altyazı; ses lisansı, senkron ve sessiz fallback. Ayrı OpenAI API/Higgsfield gibi ücretli yollar ancak bütçe ve açık onayla tasarlanır; varsayılan yapılandırma değişmez.
- P4: Seri üretim kuyruğu (başlangıçta 1, ardından en fazla 3 eşzamanlı olmayan iş), benzersiz proje kimliği, yeniden deneme ve hata raporu; yalnızca insan onaylı çıktı. Otomatik yayın yok. Ölçülebilir kalite doğrulandıktan sonra kapasite artırılır.

Kabul ölçütü: Yerel doctor sonucu, yeni proje altında gerçek MP4, FFprobe 9:16 ölçüsü, ses/altyazı inceleme kaydı, kaynakların değişmediği kontrol, maliyet/izin kaydı, final için insan onayı. Test komutu: python -m unittest discover -s tests -v. Piksel başlangıcı için 1 saniyelik yerel MP4 ve decode/no-overwrite smoke kontrolü geçti; ayrıntı animasyon kılavuzunda. Blender render, tam repo test paketi, sesli uçtan uca üretim, bağlı MCP ve ücretli servis doğrulanmadı.
