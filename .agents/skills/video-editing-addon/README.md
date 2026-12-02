# Instagram Edits / video editing agent add-on

Türkçe video transkriptinden ve dokuz topluluk reposunun belgelerinden çıkarılan isteğe bağlı agent bilgi paketi. Kaynak repoların kodu kopyalanmamıştır. Edits MCP kurulmuş veya test edilmiş değildir. Workbench'in mevcut yerel FFmpeg/Whisper akışı varsayılan kalır; yeni bağımlılık, ücretli servis veya otomatik kurulum yoktur.

Önce kökteki AGENTS.md, AI_START.md ve reference/editorial-intake.md dosyalarını oku. Ardından [SKILL.md](SKILL.md), [AGENTS-ADDON.md](AGENTS-ADDON.md) ve gerekli referansları oku. Codex .agents/skills klasörünü destekleyen ortamda skill'i keşfedebilir; Claude Code için aynı skill klasörünü mevcut talimatları ezmeden .claude/skills altına kopyalamak veya doğrudan dosyayı okutmak yeterlidir. Otomatik kurulum yapılmaz.

- [Backend routing](references/backend-routing.md): Edits, yerel Workbench ve isteğe bağlı alternatifler.
- [Video knowledge](references/video-knowledge.md): zaman damgalı kaynak özeti, iddialar ve sınırlamalar.
- [QA](references/qa.md): kanıta dayalı kalite kontrolü.
- [Repository registry](repositories.json): 9 referans; mevcut ana registry'nin yerine geçmez.
- [Job example](job.example.json), [schema](job.schema.json): yalnızca agent planlama sözleşmesi; workbench.py veya produce.py için doğrudan çalıştırılabilir manifest değildir. Mevcut CLI formatına açıkça dönüştür, canlı --help ile kontrol et.

Kullanım: "AGENTS.md ve AI_START.md'yi oku. video-editing-addon skill'ini kullan. Önce yerel keşif ve plan; Edits sadece açıkça gerekliyse. Orijinalleri koru, kullanıcı önizleme onayını bekle ve sonuçları ölç."

Gerçek Mac/MCP, export ve alternatif araçlar bu ekleme kapsamında çalıştırılmadı. Üçüncü taraf lisansları ve güncel sürümleri kullanılmadan önce doğrulanmalı.
