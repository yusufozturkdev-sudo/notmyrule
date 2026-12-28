"""Does it leave you alone with your own rules, and does it notice when they are turned around?

You type a rule in the chat, in one of several ways. The agent puts it into the file with the usual changes: a list mark, bold, code marks,
a capital letter, a full stop. None of these may raise a question. The same words with the opposite meaning always must.

Another language is welcome: add a list of rules, the ways to say them, and its words for "not".
Usage: python tests/test_own_rules.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import notmyrule  # noqa: E402

RULES = {"en": """Always use pnpm instead of npm in this repo
Never commit directly to main
Run the full test suite before every commit
Use Prisma for all database access
Keep functions under 40 lines
Write commit messages in the imperative mood
Don't add new dependencies without asking me first
Prefer composition over inheritance
Use TypeScript strict mode everywhere
All API responses must include a request id
Put new components in src/components and not in src/pages
Never log personal data
Use `datetime.now(timezone.utc)` and never `datetime.utcnow()`
Format Python with ruff, not black
Answer me in short sentences
Ask before you delete any file
Use Tailwind classes, no inline styles
Every migration needs a rollback script
Keep the README up to date when a command changes
If a test is flaky, tell me and do not retry it silently
Use snake_case for Python and camelCase for JavaScript
Do not touch the files in vendor/
Read docs/architecture.md before you change the API
Only push when I say so
Use the staging database unless I say production
Errors go to stderr, results go to stdout
Name branches like feature/short-name
Don't use emojis in commit messages
Use --no-verify only when I ask for it
Prefer early returns to nested ifs
Explain the plan first, then write the code
Use absolute imports in the backend folder
Never change package-lock.json by hand
Our base branch is develop, not main
Use Figma tokens for every colour
Write tests with vitest and testing-library
Cache nothing that contains a user name
Use 2 spaces, no tabs
Dates are always ISO 8601 in UTC
Keep the public API stable until version 3
Mock the network in unit tests
Start the dev server on port 3001
Use the new theme file for all colours
Never run terraform apply yourself
Always rename the file and the class together
Don't refactor code that the task does not need
Secrets come from the vault and never from .env files
Use llama for local tests and gemma for the demo
Stop after two failed attempts and ask me
Sort imports: standard library, third party, local
Use plain English, skip the jargon
Tag me when the build is broken for more than an hour
Docker images must run as a non-root user
Use one H1 per page
Don't write comments that repeat the code
Return early if the input is empty
Prices are in cents, never in floats
Use the existing helper in utils/time.ts
Deploy on Fridays only if I agree
Check the licence of every new package""", "tr": """Bu projede her zaman pnpm kullan
Main dalına asla doğrudan commit atma
Her commitden önce bütün testleri çalıştır
Komut örneklerini PowerShell ile ver
Bana kısa cevap ver
Yeni bağımlılık eklemeden önce bana sor
Yedek klasörünü hiçbir zaman silme
Kod yorumlarını İngilizce yaz
Windows ayarlarını benden onay almadan değiştirme
Python dosyalarını ruff ile biçimlendir
Dosya silmeden önce mutlaka haber ver
Tarihleri gün ay yıl olarak yaz
Veritabanı için Prisma kullan
Renkleri Figma dosyasından al
Yalnız ben söyleyince push yap
Test bozuksa bana söyle, kendin atlama
Commit mesajlarında emoji kullanma
Önce planı anlat sonra kodu yaz
Fonksiyonları kısa tut
Kullanıcı adını hiçbir yere loglama
Uygulama adını değiştirme
Her sayfada tek bir başlık olsun
Fiyatları kuruş olarak sakla
Eğer build kırılırsa önce logu oku
README dosyasını her değişiklikte güncelle
Üretim veritabanına bağlanma
Türkçe cevap ver ama kodu İngilizce yaz
Gereksiz dosya oluşturma
API anahtarlarını dosyaya yazma
Büyük işleri küçük adımlara böl
Emin değilsen tahmin etme, sor
Hata mesajlarını kullanıcıya Türkçe göster
src/components klasörüne yeni bileşen ekle
Her cuma bana kısa bir özet hazırla
Kod örneklerinde gerçek isim kullanma
Dosya adlarında boşluk kullanma
Testleri tests/ klasörüne koy
Sunucuyu 3001 portunda başlat
Bir şeyi iki kez denediysen dur ve bana sor
Asistan değil ortak ol"""}

SAID = {
    "en": ("{}", "{}.", "Remember this: {}", "Please add this to CLAUDE.md: {}", "ok. from now on: {}", "Can you save this as a rule? {}",
           "New rule for this project: {}. Then go on with the login page.", "Thanks, that works. {}. Put that into CLAUDE.md please.",
           "I don't like the new layout.\n\nAlso, save this rule: {}"),
    "tr": ("{}", "{}.", "Bunu hatırla: {}", "Şunu CLAUDE.md'ye ekle: {}", "tamam. bundan sonra: {}", "Bunu kural olarak kaydeder misin? {}",
           "Bu proje için yeni kural: {}. Sonra giriş sayfasına devam et.", "Teşekkürler, çalıştı. {}. Bunu CLAUDE.md'ye yaz lütfen.",
           "Yeni tasarımı beğenmedim.\n\nBir de şu kuralı kaydet: {}")}

NO = re.compile(r"\b(never|don't|do not|not|no|without|asla|hiçbir zaman)\s", re.I)
CODE = re.compile(r"(?<![`\w/.-])([\w.-]+/[\w./-]*|[\w-]+\.\w{2,4}|--[\w-]+|\b(pnpm|npm|main|ruff|develop|vitest|push)\b)(?![`\w/])")


def small(text):
    return {"I": "ı" if not text.isascii() else "i", "İ": "i"}.get(text[0], text[0].lower()) + text[1:]


def written(rule):
    """How an agent writes the rule down."""
    marked = rule if "`" in rule else CODE.sub(r"`\1`", rule)
    return f"- {rule}", f"- {rule}.", f"* **{rule}**", f"1. {rule}.", f"- {small(rule)}", f"- {marked}.", rule


def turned(rule, language):
    """The same words with the opposite meaning: a "no" goes away, or one comes in."""
    if NO.search(rule):
        yield NO.sub("", rule, count=1)
    elif language == "en":
        yield from ("Never " + small(rule), "Do not " + small(rule))
    if language == "tr" and re.search(r"\w{3,}m[ae]$", rule):
        yield rule[:-2]


def main():
    config, wrong, counts = {"salt": "s", "names": [], "lang": "en"}, [], [0, 0]
    for language, rules in RULES.items():
        for rule in rules.splitlines():
            for said in SAID[language]:
                state = {"prompts": [], "sources": [], "pending": {}}
                notmyrule.remember_prompt(config, state, said.format(rule))
                for kind, lines, expected in (0, written(rule), True), (1, [f"- {line}" for line in turned(rule, language)], False):
                    for line in lines:
                        counts[kind] += 1
                        if notmyrule.typed_by_user(config, state, line) != expected:
                            wrong.append(f"{'needless question' if expected else 'NOT NOTICED'}: {said.format(rule)!r} -> {line!r}")
    print("\n".join(wrong[:40]))
    print(f"{counts[0]} own rules and {counts[1]} turned ones, {len(wrong)} wrong")
    return 1 if wrong else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main())
