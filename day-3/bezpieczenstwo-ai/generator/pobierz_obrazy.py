"""Pobiera obraz główny (og:image) z artykułów źródłowych do incydentów.
Dla każdego incydentu próbuje kolejnych adresów, zapisuje obrazy/NN.<ext> i zrodla_obrazow.json."""
import json, re, sys, urllib.request, html, pathlib
OUT = pathlib.Path(__file__).parent / "obrazy"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"}
CAND = {
 1: ["https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility", "https://www.securityweek.com/claude-ai-guided-hackers-toward-ot-assets-during-water-utility-intrusion/", "https://industrialcyber.co/reports/dragos-details-ai-assisted-intrusion-targeting-mexican-water-utility-as-claude-openai-models-used-to-pursue-ot-access/"],
 2: ["https://www.anthropic.com/news/disrupting-AI-espionage"],
 3: ["https://cybernews.com/news/ai-voice-scam-hits-italian-bank-for-95-million/", "https://www.privatebankerinternational.com/news/intesas-private-banking-arm-hit-by-e95m-voice-ai-scam-report/"],
 4: ["https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/", "https://www.cfodive.com/news/scammers-siphon-25m-from-engineering-firm-arup-via-ai-deepfake-cfo/716501/"],
 5: ["https://fortune.com/2023/05/02/samsung-bans-employee-use-chatgpt-data-leak/", "https://www.techradar.com/news/samsung-bans-chatgpt-use-after-employee-leak"],
 6: ["https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/", "https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak"],
 7: ["https://www.theregister.com/2024/02/15/air_canada_chatbot_fine/", "https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/"],
 8: ["https://www.bleepingcomputer.com/news/security/123456-password-exposed-chats-for-64-million-mcdonalds-job-applications/", "https://www.malwarebytes.com/blog/news/2025/07/mcdonalds-ai-bot-spills-data-on-job-applicants"],
 9: ["https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-coding-platform-goes-rogue-during-code-freeze-and-deletes-entire-company-database-replit-ceo-apologizes-after-ai-engine-says-it-made-a-catastrophic-error-in-judgment-and-destroyed-all-production-data", "https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident"],
 10: ["https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/", "https://www.techradar.com/pro/security/amazon-ai-coding-agent-hacked-to-inject-data-wiping-commands"],
 11: ["https://www.anthropic.com/news/detecting-countering-misuse-aug-2025", "https://www.malwarebytes.com/blog/news/2025/08/claude-ai-chatbot-abused-to-launch-cybercrime-spree"],
 12: ["https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak", "https://www.theregister.com/2025/01/30/deepseek_database_left_open/"],
 13: ["https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines", "https://www.theregister.com/2025/08/01/openai_removes_chatgpt_selfdoxing_option/"],
 14: ["https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift", "https://techcrunch.com/2025/09/08/salesloft-says-drift-customer-data-thefts-linked-to-march-github-account-hack/"],
 15: ["https://www.wiz.io/blog/s1ngularity-supply-chain-attack", "https://socket.dev/blog/nx-packages-compromised"],
}
def get(url, n=4_000_000):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read(n), r.headers.get("Content-Type", "")
def og(page):
    t = page.decode("utf-8", "ignore")
    for pat in [r'<meta[^>]+property=["\']og:image(?::url)?["\'][^>]+content=["\']([^"\']+)', r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image["\']', r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)']:
        m = re.search(pat, t)
        if m: return html.unescape(m.group(1))
wynik = {}
for k, urls in CAND.items():
    for u in urls:
        try:
            page, _ = get(u)
            img = og(page)
            if not img: print(k, "brak og:image", u); continue
            if img.startswith("//"): img = "https:" + img
            data, ct = get(img, 20_000_000)
            ext = "png" if "png" in ct else "webp" if "webp" in ct else "jpg"
            if len(data) < 5000: print(k, "za mały", img); continue
            f = OUT / f"{k:02d}.{ext}"; f.write_bytes(data)
            wynik[k] = {"strona": u, "obraz": img, "plik": f.name}
            print(k, "OK", f.name, len(data), u); break
        except Exception as e:
            print(k, "BŁĄD", type(e).__name__, e, u)
(OUT / "zrodla_obrazow.json").write_text(json.dumps(wynik, indent=1, ensure_ascii=False), encoding="utf-8")
