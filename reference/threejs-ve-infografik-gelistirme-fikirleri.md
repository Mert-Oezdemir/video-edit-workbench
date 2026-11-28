# Three.js ve hareketli infografik geliştirme fikirleri

Tarih: 2026-11-28 · Durum: öneri/backlog; çalışan özellik veya test sonucu değildir.

## Neden?

İncelenen iki sosyal medya paylaşımı, video motoruna Three.js eklemeyi ve tek cümleyle sunulan merak uyandırıcı akış şemalarını öneriyor. İkinci paylaşım mizahi bir etkileşim hipotezidir, algoritmanın doğrulanmış tarifi değildir. Amaç karmaşıklık değil anlaşılır görsel anlatım; Blender'ı kaldırmak değil uygun iş için daha hafif bir yol açmak.

## Mevcut temeli koru

[SKILL.md](../SKILL.md), [style.md](style.md) ve [creative-tools.md](creative-tools.md) GSAP/Three.js tarayıcı sahnesini zaten tanımlar. [render.mjs](../scripts/render.mjs), [audit.mjs](../scripts/audit.mjs) ve program zaman çizelgesi yeniden kullanılmalı. Basit FFmpeg yolu varsayılan kalsın; 3B yalnızca açıklamaya katkı sağladığında devreye girsin. Ücretli API, harici yükleme ve otomatik yayın varsayılan olarak kapalı.

## Önerilen geliştirme sırası

1. **P0 – Mevcut motoru doğrula:** mevcut tarayıcı render komutlarını ve bağımlılıklarını incele; 3 saniyelik yerel GSAP + Three.js sahnesini üret. Aynı zaman kodu aynı kamerayı ve nesne durumunu vermeli; shader/font/asset hazır olmadan kare alınmamalı. WebGL yoksa 2B sürüm veya açık hata. Blender ve Three.js hızını aynı çözünürlük, FPS, sahne ve cihazda ölçmeden üstünlük iddia etme.
2. **P1 – Bildirimsel sahne sözleşmesi:** mevcut work/program.json yerine geçmeyen sürümlü bir sahne manifesti tasarla: sceneId, renderer (html/three/diagram), startFrame, durationFrames, fps, width, height, seed, assets, fallback. Zamanı tek kaynaktan al (frame/fps); requestAnimationFrame farkına bağlı animasyon kullanma. Sadece izinli yerel dosyalar ve bilinen şablonlar; LLM metni doğrudan çalıştırılabilir JS olmasın.
3. **P1 – Açıklayıcı şablonlar:** 3B patlatılmış parça görünümü, kamera ile katmanları açan anlatım, karar ağacı, karşılaştırma kartı ve zaman çizelgesi. 3B sahnede metni okunaklı HTML katmanında tut; Türkçe karakterler, güvenli alanlar, altyazı ve azaltılmış hareket seçeneği.
4. **P2 – Flowboard / Remotion aktarımı:** [Flowboard Studio](https://github.com/Mert-Oezdemir/flowboard-studio) JSON'ını önce şema ve bağlantı doğrulamasından geçir; SVG/PNG veya izinli HTML sahnesi olarak ekle. [Prompt Motion Studio](https://github.com/Mert-Oezdemir/prompt-motion-studio) MP4 çıktısını mevcut external_handoff yaklaşımıyla incelemeye al. Ayrı render motorlarının zaman tabanını eşleştir; dış repoları otomatik kurma.
5. **P2 – Performans ve kalite raporu:** kare başına süre, toplam render süresi, bellek, eksik kare, font/asset hataları ve çıktı süresi/FPS. 1080x1920 ve 1920x1080 için 2B/3B örnekler; 4K isteğe bağlı. GPU, tarayıcı ve sürüm bilgilerini raporla. Kaynak medya korunmalı.

## Kabul ölçütleri (önerilen)

- [ ] 90 kare / 30 fps / 3 saniyelik örnek FFprobe ile doğrulanır.
- [ ] Aynı sahnenin seçili kareleri tekrar render edildiğinde görsel fark toleransı belgelenir; farklı GPU'larda bit düzeyinde eşitlik vaat edilmez.
- [ ] Font/asset hatası veya WebGL kaybı sessizce siyah kare üretmez.
- [ ] Diyagramda taşma, yüz/altyazı çakışması yok; kaynak bağlantıları ve görsel hakları gözden geçirilir.
- [ ] Basit FFmpeg modlarının regresyon testleri geçer; preview insan onayı olmadan yayınlanmaz.

İlk uygulama: sadece P0 ve tek 3B sahne. Tüm repoları birleştirme ya da yeni bir video motoru yazma kararı bu doğrulamadan sonra.
