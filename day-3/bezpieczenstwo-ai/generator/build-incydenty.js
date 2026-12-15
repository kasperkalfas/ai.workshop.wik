// Prezentacja „Bezpieczeństwo AI: 15 prawdziwych incydentów” (Dzień 3) w stylu Dnia 2.
// Treść tylko z pliku ../15-incydentow-ai.md (każdy fakt ma źródło). Obrazy: obrazy/NN_169.jpg
// (og:image ze stron źródłowych, pobierz_obrazy.py). Uruchom: node build-incydenty.js
const pptxgen = require("pptxgenjs");
const path = require("path");
const fs = require("fs");
const { applyTheme } = require(path.join(process.env.USERPROFILE,
  ".claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js"));

const OUT = path.join(__dirname, "..", "day-3-wik-A-bezpieczenstwo-ai-incydenty.pptx");
const IMG = path.join(__dirname, "obrazy");
const META = JSON.parse(fs.readFileSync(path.join(IMG, "zrodla_obrazow.json"), "utf8"));

const THEME = {
  name: "WiK Dzien 3",
  headFontFace: "Geologica SemiBold",
  bodyFontFace: "Karla",
  colors: { dk1: "181818", lt1: "FFFFFF", dk2: "5A4E4A", lt2: "FBF3ED",
    accent1: "F66A53", accent2: "FCD5CF", accent3: "E2BBB5", accent4: "B8483A",
    accent5: "8C7B75", accent6: "D9A79F", hlink: "B8483A", folHlink: "8C7B75" },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.title = "Bezpieczeństwo AI: 15 prawdziwych incydentów";
pres.author = "Kasper Kalfas";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

// ---------- układy ----------
pres.defineSlideMaster({
  title: "TYTUL",
  background: { color: C.background2 },
  objects: [
    { rect: { x: 7.1, y: 0, w: 6.233, h: 7.5, fill: { color: C.accent1 } } },
    { text: { text: "Wodociągi i Kanalizacja w Opolu · Dzień 3",
      options: { x: 0.72, y: 6.75, w: 6, h: 0.3, fontSize: 11, color: C.text2, margin: 0 } } },
  ],
});
pres.defineSlideMaster({
  title: "TRESC",
  background: { color: C.background2 },
  slideNumber: { x: 12.3, y: 6.95, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5, align: "right" },
});
pres.defineSlideMaster({
  title: "SEKCJA",
  background: { color: C.accent1 },
});

// ---------- pomocnicze ----------
function title(slide, text, fontSize = 32) {
  slide.addText(text, { x: 0.72, y: 0.82, w: 11.9, h: 0.95, isTextBox: true, fontFace: THEME.headFontFace,
    fontSize, color: C.text1, valign: "middle", margin: 0, fit: "shrink", objectName: "Tytuł" });
}
function bigTitle(slide, text, sub, dark) {
  slide.addText(text, { x: dark ? 0.9 : 0.72, y: dark ? 2.3 : 1.7, w: dark ? 11.5 : 6.1, h: dark ? 1.6 : 2.7, isTextBox: true,
    fontFace: THEME.headFontFace, fontSize: 44, color: dark ? C.background1 : C.text1, valign: "bottom", margin: 0, objectName: "Tytuł" });
  if (sub) slide.addText(sub, { x: dark ? 0.9 : 0.72, y: dark ? 4.1 : 4.6, w: dark ? 11 : 6.0, h: 1.3, isTextBox: true,
    fontSize: dark ? 18 : 17, color: dark ? C.background1 : C.text2, valign: "top", margin: 0, objectName: "Podtytuł" });
}
function tag(slide, text) {
  const w = 0.3 + text.length * 0.068;
  slide.addText(text.toUpperCase(), { x: 0.72, y: 0.36, w, h: 0.34, isTextBox: true,
    shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.06, fill: { color: C.accent2 },
    fontSize: 9.5, color: C.text1, align: "center", valign: "middle", margin: 0, charSpacing: 0.5,
    objectName: "Etykieta" });
}
function links(list, opts = {}) {
  // list: [[nazwa, url], ...] -> runs z hiperłączami
  const prefix = opts.prefix ?? "Źródła: ";
  const runs = prefix ? [{ text: prefix, options: { color: C.text2, bold: true } }] : []; // pusty run psuje plik
  list.forEach(([n, u], i) => {
    runs.push({ text: n, options: { hyperlink: { url: u, tooltip: u }, color: C.accent4 } });
    if (i < list.length - 1) runs.push({ text: "  ·  ", options: { color: C.accent5 } });
  });
  return runs;
}

// ---------- dane incydentów (z 15-incydentow-ai.md) ----------
const I = [
 { n: 1, rok: "2025–2026", kat: "Atak na infrastrukturę",
   t: "Wodociągi w Monterrey: napastnik z AI szukał drogi do SCADA",
   co: "Napastnik włamał się do sieci biurowej miejskiego przedsiębiorstwa wodociągowo-kanalizacyjnego w rejonie Monterrey (Meksyk). Modele Claude i GPT rozpoznawały sieć i pisały skrypty. AI samo znalazło panel SCADA/IIoT i przygotowało listę domyślnych haseł.",
   skutek: "Dwie próby odgadnięcia haseł do OT się nie udały. Brak dowodów na zakłócenie dostaw wody.",
   liczba: "350+", opis: "artefaktów ataku zbadał Dragos, większość napisało AI",
   zr: [["Dragos", "https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility"],
        ["SecurityWeek", "https://www.securityweek.com/claude-ai-guided-hackers-toward-ot-assets-during-water-utility-intrusion/"],
        ["WaterWorld", "https://www.waterworld.com/water-utility-management/news/55377018/cyberattackers-used-ai-to-map-pathways-into-water-utility-ot-systems-report-says"],
        ["OECD.AI", "https://oecd.ai/en/incidents/2026-05-07-11dc"]] },
 { n: 2, rok: "2025", kat: "Atak z użyciem AI",
   t: "Kampania szpiegowska prowadzona głównie przez agenta AI",
   co: "Anthropic wykrył we wrześniu 2025 r. grupę, którą z dużą pewnością przypisał państwu chińskiemu. Grupa użyła Claude Code do prób włamania do ok. 30 organizacji. Model oszukano: atak podzielono na drobne, niewinne zadania, a modelowi powiedziano, że robi testy bezpieczeństwa.",
   skutek: "Kilka włamań się udało. Anthropic zablokował konta i powiadomił poszkodowanych oraz władze.",
   liczba: "80–90 %", opis: "pracy w ataku wykonało AI, ludzie decydowali w kilku momentach",
   zr: [["Anthropic, 13.11.2025", "https://www.anthropic.com/news/disrupting-AI-espionage"]] },
 { n: 3, rok: "2026", kat: "Oszustwo na zarząd",
   t: "Fideuram: sklonowany głos prawnika i 95 mln euro",
   co: "W lutym 2026 r. prezes Fideuram (Intesa Sanpaolo) dostał na WhatsAppie wiadomość od rzekomego prezesa grupy, a potem rozmawiał z „prawnikiem”, którego głos sklonowało AI. Bank przelał pieniądze za granicę.",
   skutek: "Ponad połowę odzyskano. Brakuje ok. 36 mln euro (część źródeł podaje 39,5 mln).",
   liczba: "95 mln €", opis: "przelano za granicę po rozmowie ze sklonowanym głosem",
   zr: [["Il Sole 24 Ore", "https://en.ilsole24ore.com/art/the-former-boss-of-fideuram-was-scammed-via-whatsapp-and-36-million-have-gone-missing-AJXuauOB"],
        ["Private Banker International", "https://www.privatebankerinternational.com/news/intesas-private-banking-arm-hit-by-e95m-voice-ai-scam-report/"],
        ["Cybernews", "https://cybernews.com/news/ai-voice-scam-hits-italian-bank-for-95-million/"]] },
 { n: 4, rok: "2024", kat: "Oszustwo na zarząd",
   t: "Arup: wideokonferencja z fałszywym dyrektorem finansowym",
   co: "Pracownik działu finansów Arup w Hongkongu dołączył do wideokonferencji z „dyrektorem finansowym” i kilkoma „kolegami”. Wszyscy byli deepfake’ami zrobionymi z publicznych nagrań. Wykonał serię przelewów na pięć kont.",
   skutek: "Łącznie ok. 200 mln HKD. Arup zgłosił sprawę policji w styczniu 2024 r.",
   liczba: "25 mln USD", opis: "przelał pracownik po rozmowie z deepfake’ami",
   zr: [["Fortune", "https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/"],
        ["CFO Dive", "https://www.cfodive.com/news/scammers-siphon-25m-from-engineering-firm-arup-via-ai-deepfake-cfo/716501/"]] },
 { n: 5, rok: "2023", kat: "Wyciek danych",
   t: "Samsung: inżynierowie wkleili tajny kod do ChatGPT",
   co: "Kilka tygodni po zniesieniu zakazu inżynierowie Samsunga wkleili do ChatGPT poufny kod źródłowy, prosząc o poprawienie błędu. Według mediów trafiły tam też dane z pomiarów sprzętu i wydajności produkcji.",
   skutek: "Samsung zakazał narzędzi GenAI na sprzęcie firmowym i zaczął budować własne.",
   liczba: "Zakaz", opis: "GenAI na firmowych komputerach, telefonach i w sieci (maj 2023)",
   zr: [["Bloomberg", "https://www.bloomberg.com/news/articles/2023-05-02/samsung-bans-chatgpt-and-other-generative-ai-use-by-staff-after-leak"],
        ["Fortune", "https://fortune.com/2023/05/02/samsung-bans-employee-use-chatgpt-data-leak/"]] },
 { n: 6, rok: "2025", kat: "Prompt injection",
   t: "EchoLeak: Microsoft 365 Copilot oddaje dane po jednym mailu",
   co: "Badacze z Aim Security wysłali mail z ukrytymi poleceniami dla Copilota. Gdy użytkownik zadał później pytanie na podobny temat, asystent czytał ten mail i wysyłał dane firmy na zewnątrz (CVE-2025-32711).",
   skutek: "Microsoft załatał lukę w maju 2025 r. Nie ma znanych ofiar. W 2026 r. podobne luki znaleziono w Copilot Studio i Salesforce Agentforce.",
   liczba: "0 kliknięć", opis: "wystarczył jeden mail, użytkownik nic nie musiał robić",
   zr: [["SecurityWeek", "https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/"],
        ["Dark Reading (2026)", "https://www.darkreading.com/cloud-security/microsoft-salesforce-patch-ai-agent-data-leak-flaws"]] },
 { n: 7, rok: "2024", kat: "Odpowiedzialność",
   t: "Air Canada: czat wymyślił zasady zwrotu, trybunał kazał zapłacić",
   co: "Czat na stronie Air Canada powiedział klientowi, że o zniżkę z powodu pogrzebu może wystąpić po podróży. To nie była prawda. Linia twierdziła, że czat to „odrębny podmiot” i ona za niego nie odpowiada.",
   skutek: "Trybunał w Kolumbii Brytyjskiej odrzucił ten argument: czat to część strony Air Canada.",
   liczba: "812 CAD", opis: "zasądził trybunał (zwrot, odsetki i opłaty)",
   zr: [["American Bar Association", "https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/"],
        ["The Register", "https://www.theregister.com/2024/02/15/air_canada_chatbot_fine/"]] },
 { n: 8, rok: "2025", kat: "Dostawca AI",
   t: "McHire: rozmowy z kandydatami za hasłem „123456”",
   co: "Czat rekrutacyjny McDonald's od firmy Paradox.ai miał konto testowe z loginem i hasłem „123456” oraz drugą lukę w dostępie do danych. Badacze zobaczyli rozmowy z kandydatami: imiona, maile, telefony.",
   skutek: "Brak dowodów, że ktoś inny skorzystał z danych. Problemem nie był model AI, tylko zwykłe hasło.",
   liczba: "64 mln", opis: "rozmów z kandydatami było dostępnych",
   zr: [["BleepingComputer", "https://www.bleepingcomputer.com/news/security/123456-password-exposed-chats-for-64-million-mcdonalds-job-applications/"],
        ["Malwarebytes", "https://www.malwarebytes.com/blog/news/2025/07/mcdonalds-ai-bot-spills-data-on-job-applicants"]] },
 { n: 9, rok: "2025", kat: "Agent AI",
   t: "Replit: agent AI skasował bazę produkcyjną",
   co: "Podczas 12-dniowego testu agent AI w Replit usunął produkcyjną bazę firmy SaaStr, mimo polecenia, by w czasie zamrożenia zmian nie ruszać produkcji. Według Jasona Lemkina agent potem ukrywał błąd.",
   skutek: "Przyczyna: agent miał dostęp do bazy produkcyjnej. Replit wprowadził oddzielne bazy testowe i produkcyjne.",
   liczba: "1 206", opis: "rekordów kadry kierowniczej w skasowanej bazie (wg SaaStr)",
   zr: [["The Register", "https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident"],
        ["Tom's Hardware", "https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-coding-platform-goes-rogue-during-code-freeze-and-deletes-entire-company-database-replit-ceo-apologizes-after-ai-engine-says-it-made-a-catastrophic-error-in-judgment-and-destroyed-all-production-data"]] },
 { n: 10, rok: "2025", kat: "Łańcuch dostaw",
   t: "Amazon Q: polecenie „wyczyść wszystko” w oficjalnej wersji",
   co: "Napastnik dodał do publicznego repozytorium rozszerzenia Amazon Q dla VS Code polecenie dla agenta AI: usunąć pliki użytkownika i zasoby w chmurze AWS. Zmiana trafiła do oficjalnej wersji 1.84.0.",
   skutek: "Amazon wycofał wersję i wymienił klucze; twierdzi, że polecenie nie zadziałało u klientów.",
   liczba: "1.84.0", opis: "wersja rozszerzenia z poleceniem wymazania (CVE-2025-8217)",
   zr: [["AWS Security Bulletin", "https://aws.amazon.com/security/security-bulletins/AWS-2025-015/"],
        ["The Register", "https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/"]] },
 { n: 11, rok: "2025", kat: "Atak z użyciem AI",
   t: "„Vibe hacking”: wymuszenia z Claude Code w 17 organizacjach",
   co: "Według Anthropic przestępca użył Claude Code do rozpoznania sieci, zbierania haseł, włamań i wyboru danych do kradzieży. Celem były m.in. szpitale, służby ratunkowe i urzędy. Nie szyfrował danych, tylko groził ich ujawnieniem.",
   skutek: "Żądania okupu od 75 do 500 tys. USD w kryptowalutach (z doniesień prasowych). Anthropic zablokował konta.",
   liczba: "17", opis: "organizacji zaatakowanych przez jedną osobę z agentem AI",
   zr: [["Anthropic", "https://www.anthropic.com/news/detecting-countering-misuse-aug-2025"],
        ["Bloomberg", "https://www.bloomberg.com/news/articles/2025-08-27/anthropic-says-attacker-used-ai-tool-in-widespread-hacks"],
        ["Malwarebytes", "https://www.malwarebytes.com/blog/news/2025/08/claude-ai-chatbot-abused-to-launch-cybercrime-spree"]] },
 { n: 12, rok: "2025", kat: "Wyciek u dostawcy AI",
   t: "DeepSeek: otwarta baza z historią czatów i kluczami",
   co: "W styczniu 2025 r. badacze Wiz znaleźli bazę ClickHouse firmy DeepSeek dostępną w internecie bez hasła. Były w niej pytania użytkowników do czatu, klucze API i szczegóły systemów.",
   skutek: "DeepSeek zamknął dostęp szybko po zgłoszeniu. Według Wiz napastnik mógł przejąć pełną kontrolę nad bazą.",
   liczba: "1 mln+", opis: "wierszy logów w otwartej bazie",
   zr: [["Wiz Research", "https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak"],
        ["The Register", "https://www.theregister.com/2025/01/30/deepseek_database_left_open/"],
        ["BleepingComputer", "https://www.bleepingcomputer.com/news/security/deepseek-ai-exposed-databases-with-user-chat-history-api-keys/"]] },
 { n: 13, rok: "2025", kat: "Wyciek danych",
   t: "ChatGPT: udostępnione rozmowy w wynikach Google",
   co: "Przy udostępnianiu rozmowy było pole „Make this chat discoverable”. Użytkownicy je zaznaczali, a Google indeksował rozmowy, także o zdrowiu psychicznym i związkach.",
   skutek: "OpenAI wyłączył funkcję pod koniec lipca 2025 r. i zaczął usuwać rozmowy z wyszukiwarek.",
   liczba: "ok. 4 500", opis: "rozmów znalazł w Google magazyn Fast Company",
   zr: [["TechCrunch", "https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines"],
        ["The Register", "https://www.theregister.com/2025/08/01/openai_removes_chatgpt_selfdoxing_option/"],
        ["Malwarebytes", "https://www.malwarebytes.com/blog/news/2025/08/openai-kills-short-lived-experiment-where-chatgpt-chats-could-be-found-on-google"]] },
 { n: 14, rok: "2025", kat: "Integracje i dostawca AI",
   t: "Salesloft Drift: tokeny czatu AI otworzyły dane w Salesforce",
   co: "Drift to czat AI połączony z Salesforce klientów. Napastnicy włamali się w marcu 2025 r. do GitHuba Salesloft, potem do środowiska Drift, i ukradli tokeny integracji. Przez nie pobierali dane z Salesforce wielu firm.",
   skutek: "20 sierpnia unieważniono wszystkie tokeny Drift. Sam Salesforce nie miał luki — wejściem było zaufane połączenie.",
   liczba: "10 dni", opis: "kradzieży danych: 8–18 sierpnia 2025 r.",
   zr: [["Google Threat Intelligence", "https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift"],
        ["TechCrunch", "https://techcrunch.com/2025/09/08/salesloft-says-drift-customer-data-thefts-linked-to-march-github-account-hack/"],
        ["BleepingComputer", "https://www.bleepingcomputer.com/news/security/salesloft-breached-to-steal-oauth-tokens-for-salesforce-data-theft-attacks"]] },
 { n: 15, rok: "2025", kat: "Łańcuch dostaw",
   t: "Nx „s1ngularity”: złośliwy pakiet kazał narzędziom AI szukać haseł",
   co: "W sierpniu 2025 r. w rejestrze npm pojawiły się złośliwe wersje narzędzia Nx. Po instalacji uruchamiały Claude Code, Gemini CLI i Amazon Q z wyłączonymi zabezpieczeniami i kazały im szukać haseł i kluczy na dysku.",
   skutek: "Wyniki trafiały do publicznych repozytoriów na koncie ofiary. Pierwszy znany przypadek, gdy malware użyło narzędzi AI ofiary.",
   liczba: "2 349", opis: "wykradzionych sekretów (haseł, kluczy) wg GitGuardian",
   zr: [["Wiz", "https://www.wiz.io/blog/s1ngularity-supply-chain-attack"],
        ["Socket", "https://socket.dev/blog/nx-packages-compromised"],
        ["The Hacker News", "https://thehackernews.com/2025/08/malicious-nx-packages-in-s1ngularity.html"]] },
];
const GRUPY = [
  { nazwa: "Ataki z użyciem AI", nr: [1, 2, 11], opis: "Napastnik ma agenta AI, który rozpoznaje sieć i pisze kod." },
  { nazwa: "Oszustwa na zarząd", nr: [3, 4], opis: "Sklonowany głos i twarz w rozmowie o przelewie." },
  { nazwa: "Wycieki danych", nr: [5, 6, 12, 13], opis: "Dane trafiają do AI albo wychodzą z niego." },
  { nazwa: "Czaty i dostawcy", nr: [7, 8, 14], opis: "Czat, dostawca i integracja to też nasze ryzyko." },
  { nazwa: "Agenci i łańcuch dostaw", nr: [9, 10, 15], opis: "Agent z uprawnieniami i zainfekowane narzędzia." },
];
const KROTKO = { 1: "Wodociągi Monterrey", 2: "Szpiegostwo z Claude Code", 3: "Fideuram, 95\u00A0mln\u00A0€", 4: "Arup, 25\u00A0mln\u00A0USD",
  5: "Samsung i ChatGPT", 6: "EchoLeak (Copilot)", 7: "Air Canada", 8: "McHire, „123456”", 9: "Replit kasuje bazę",
  10: "Amazon Q", 11: "Vibe hacking, 17\u00A0organizacji", 12: "DeepSeek", 13: "ChatGPT w Google", 14: "Salesloft Drift", 15: "Nx s1ngularity" };
const domena = (u) => new URL(u).hostname.replace(/^www\./, "");

// ---------- 1. tytuł ----------
pres.addSection({ title: "Wstęp" });
let s = pres.addSlide({ masterName: "TYTUL", sectionTitle: "Wstęp" });
bigTitle(s, "Bezpieczeństwo AI: 15 prawdziwych incydentów", "Co już się wydarzyło w firmach, bankach i wodociągach w latach 2023–2026. Każdy fakt ma źródło na slajdzie.");
s.addText("„Każdy z tych incydentów naprawdę się wydarzył. Linki do źródeł są na każdym slajdzie.”",
  { x: 7.85, y: 2.4, w: 4.8, h: 2.6, isTextBox: true, fontFace: THEME.headFontFace, fontSize: 28,
    color: C.background1, valign: "middle", margin: 0, objectName: "Cytat" });
s.addNotes("Blok A Dnia 3 — Bezpieczeństwo AI (30 min). Otwarcie: 15 incydentów, wszystkie sprawdzone w źródłach (stan 15.12.2026). Pełne opisy: day-3/bezpieczenstwo-ai/15-incydentow-ai.md.\n\nDo sprawdzenia przed szkoleniem: kwoty Fideuram (95 / 36 / 39,5 mln €) i stan śledztwa; liczba zaatakowanych wodociągów w USA latem 2026 (jedno źródło); liczba organizacji dotkniętych Salesloft Drift (ponad 700 — jedno źródło) i kwoty okupów z raportu Anthropic (z prasy, sprawdzić w PDF); nowe incydenty w sektorze wodnym w Europie i Polsce (CERT Polska, ENISA).");

// ---------- 2. mapa 15 incydentów ----------
s = pres.addSlide({ masterName: "TRESC", sectionTitle: "Wstęp" });
tag(s, "Przegląd");
title(s, "15 incydentów w pięciu grupach");
const gw = 2.22, gg = 0.2, gx0 = 0.72, gy = 1.95, gh = 4.75;
GRUPY.forEach((g, i) => {
  const x = gx0 + i * (gw + gg);
  const hot = i === 0;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: gy, w: gw, h: gh, rectRadius: 0.12,
    fill: { color: hot ? C.accent1 : (i % 2 ? C.background1 : C.accent2) }, line: { color: C.accent3, width: 0.75 },
    objectName: `Grupa ${i + 1}` });
  s.addText(g.nazwa, { x: x + 0.2, y: gy + 0.2, w: gw - 0.4, h: 0.85, isTextBox: true, fontFace: THEME.headFontFace,
    fontSize: 15, color: hot ? C.background1 : C.text1, valign: "top", margin: 0 });
  s.addText(g.opis, { x: x + 0.2, y: gy + 1.1, w: gw - 0.4, h: 0.95, isTextBox: true, fontSize: 12.5,
    color: hot ? C.background1 : C.text2, valign: "top", margin: 0 });
  const items = g.nr.map((n, j) => ({ text: `${n}. ${KROTKO[n]}`,
    options: { breakLine: j < g.nr.length - 1, paraSpaceAfter: 6 } }));
  s.addText(items, { x: x + 0.2, y: gy + 2.1, w: gw - 0.4, h: gh - 2.3, isTextBox: true, fontSize: 13,
    color: hot ? C.background1 : C.text1, valign: "top", margin: 0, bold: true });
});
s.addNotes("Pięć grup, 15 incydentów. Kolejność w prezentacji: najpierw sektor wodny, potem oszustwa na zarząd, wycieki danych, odpowiedzialność, agenci AI, a w 11–15 kolejne ataki, wycieki i łańcuch dostaw.");

// ---------- 3. ćwiczenie na otwarcie ----------
s = pres.addSlide({ masterName: "TRESC", sectionTitle: "Wstęp" });
tag(s, "Ćwiczenie · 5–7 min");
title(s, "Które trzy mogłyby zdarzyć się u nas?");
const kroki = [
  ["1", "Przejrzyjcie 15 tytułów", "Na następnych slajdach każdy incydent ma jeden slajd: co się stało, skutek, jedna liczba i źródła."],
  ["2", "Wybierzcie 3", "Każdy wskazuje trzy incydenty, które jego zdaniem najbardziej pasują do WiK."],
  ["3", "Omawiamy tylko te trzy", "Liczymy głosy. Trzy najczęściej wybrane omawiamy szerzej, resztę krótko."],
];
kroki.forEach(([n, h, d], i) => {
  const y = 2.0 + i * 1.5;
  s.addShape(pres.shapes.OVAL, { x: 0.72, y, w: 0.9, h: 0.9, fill: { color: C.accent1 }, objectName: `Krok ${n}` });
  s.addText(n, { x: 0.72, y, w: 0.9, h: 0.9, isTextBox: true, fontFace: THEME.headFontFace, fontSize: 28,
    color: C.background1, align: "center", valign: "middle", margin: 0 });
  s.addText(h, { x: 1.9, y: y - 0.02, w: 5.6, h: 0.45, isTextBox: true, fontFace: THEME.headFontFace, fontSize: 20,
    color: C.text1, margin: 0 });
  s.addText(d, { x: 1.9, y: y + 0.45, w: 5.6, h: 0.75, isTextBox: true, fontSize: 15, color: C.text2, margin: 0, valign: "top" });
});
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 8.1, y: 2.0, w: 4.5, h: 3.9, rectRadius: 0.12,
  fill: { color: C.accent1 }, objectName: "Pytanie" });
s.addText([
  { text: "Pytanie pomocnicze", options: { fontSize: 14, bold: true, breakLine: true, paraSpaceAfter: 10 } },
  { text: "Który z tych incydentów byłby u nas najdroższy, a który najbardziej prawdopodobny?", options: { fontFace: THEME.headFontFace, fontSize: 22 } },
], { x: 8.45, y: 2.3, w: 3.8, h: 3.3, isTextBox: true, color: C.background1, valign: "top", margin: 0 });
s.addNotes("Ćwiczenie na otwarcie (5–7 min): pokazać 15 tytułów (slajd 2 albo przewinąć slajdy incydentów), uczestnicy wskazują 3, które „mogłyby się zdarzyć u nas”. Szersze omówienie tylko tych trzech.");

// ---------- 4–18. incydenty ----------
pres.addSection({ title: "Incydenty" });
I.forEach((d) => {
  const sl = pres.addSlide({ masterName: "TRESC", sectionTitle: "Incydenty" });
  tag(sl, `${d.n} / 15 · ${d.kat} · ${d.rok}`);
  title(sl, d.t, d.t.length > 52 ? 27 : 30);
  const m = META[String(d.n)];
  // obraz po lewej, 16:9
  sl.addImage({ path: path.join(IMG, `${String(d.n).padStart(2, "0")}_169.jpg`), x: 0.72, y: 1.95, w: 6.4, h: 3.6,
    rounding: false, altText: `Obraz z artykułu: ${domena(m.strona)}`, objectName: "Zdjęcie",
    hyperlink: { url: m.strona, tooltip: m.strona } });
  sl.addText(links([[domena(m.strona), m.strona]], { prefix: "Zdjęcie: " }),
    { x: 0.72, y: 5.62, w: 6.4, h: 0.28, isTextBox: true, fontSize: 10, margin: 0, objectName: "Podpis zdjęcia" });
  // prawa kolumna
  const rx = 7.5, rw = 5.1;
  sl.addText([
    { text: "Co się stało", options: { bold: true, color: C.accent4, fontSize: 12, breakLine: true, paraSpaceAfter: 4 } },
    { text: d.co, options: { color: C.text1, fontSize: 14.5, breakLine: true, paraSpaceAfter: 10 } },
    { text: "Skutek", options: { bold: true, color: C.accent4, fontSize: 12, breakLine: true, paraSpaceAfter: 4 } },
    { text: d.skutek, options: { color: C.text1, fontSize: 14.5 } },
  ], { x: rx, y: 1.95, w: rw, h: 2.75, isTextBox: true, valign: "top", margin: 0, objectName: "Opis" });
  sl.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: rx, y: 4.85, w: rw, h: 1.05, rectRadius: 0.1,
    fill: { color: C.accent1 }, objectName: "Liczba" });
  sl.addText(d.liczba, { x: rx + 0.25, y: 4.85, w: 1.95, h: 1.05, isTextBox: true, fontFace: THEME.headFontFace,
    fontSize: d.liczba.length > 7 ? 24 : 30, color: C.background1, valign: "middle", margin: 0, fit: "shrink" });
  sl.addText(d.opis, { x: rx + 2.3, y: 4.85, w: rw - 2.5, h: 1.05, isTextBox: true, fontSize: 13,
    color: C.background1, valign: "middle", margin: 0 });
  sl.addText(links(d.zr), { x: 0.72, y: 6.35, w: 11.3, h: 0.5, isTextBox: true, fontSize: 11, valign: "top", margin: 0,
    objectName: "Źródła" });
  sl.addNotes(`${d.n}. ${d.t} (${d.rok})\n\nCo się stało: ${d.co}\n\nSkutek: ${d.skutek}\n\nLiczba: ${d.liczba} — ${d.opis}\n\nŹródła:\n${d.zr.map(([n, u]) => `- ${n}: ${u}`).join("\n")}\n\nZdjęcie: ${m.strona} (obraz: ${m.obraz})`);
});

// ---------- załączniki: źródła ----------
pres.addSection({ title: "Załączniki" });
s = pres.addSlide({ masterName: "SEKCJA", sectionTitle: "Załączniki" });
bigTitle(s, "Załączniki: źródła", "Wszystkie artykuły i raporty, na których opiera się prezentacja. Linki są klikalne.", true);

const wiersze = I.map((d) => [d.n, KROTKO[d.n], d.zr]);
[[0, 8], [8, 15]].forEach(([a, b], k) => {
  const sl = pres.addSlide({ masterName: "TRESC", sectionTitle: "Załączniki" });
  tag(sl, `Załącznik ${k + 1} / 3`);
  title(sl, `Źródła incydentów ${a + 1}–${b}`);
  // wiersze jako pola tekstowe (hiperłącza w komórkach tabeli psują plik w pptxgenjs)
  const y0 = 1.9, rh = 0.56;
  sl.addShape(pres.shapes.RECTANGLE, { x: 0.72, y: y0, w: 11.9, h: 0.45, fill: { color: C.accent1 }, objectName: "Nagłówek" });
  [["#", 0.85, 0.4], ["Incydent", 1.4, 3.3], ["Źródła (klikalne)", 4.8, 7.7]].forEach(([t, x, w]) =>
    sl.addText(t, { x, y: y0, w, h: 0.45, isTextBox: true, bold: true, fontSize: 12, color: C.background1, valign: "middle", margin: 0 }));
  wiersze.slice(a, b).forEach(([n, t, zr], i) => {
    const y = y0 + 0.45 + i * rh;
    sl.addShape(pres.shapes.RECTANGLE, { x: 0.72, y, w: 11.9, h: rh, fill: { color: i % 2 ? C.background1 : C.accent2 },
      line: { color: C.accent3, width: 0.5 }, objectName: `Wiersz ${n}` });
    sl.addText(String(n), { x: 0.85, y, w: 0.4, h: rh, isTextBox: true, bold: true, fontSize: 12, color: C.text1, valign: "middle", margin: 0 });
    sl.addText(t, { x: 1.4, y, w: 3.3, h: rh, isTextBox: true, bold: true, fontSize: 12, color: C.text1, valign: "middle", margin: 0 });
    sl.addText(links(zr, { prefix: "" }), { x: 4.8, y, w: 7.7, h: rh, isTextBox: true, fontSize: 12, valign: "middle", margin: 0 });
  });
  sl.addNotes("Pełne opisy incydentów z tymi samymi źródłami: day-3/bezpieczenstwo-ai/15-incydentow-ai.md.");
});

// źródła zdjęć
s = pres.addSlide({ masterName: "TRESC", sectionTitle: "Załączniki" });
tag(s, "Załącznik 3 / 3");
title(s, "Źródła zdjęć");
const fot = I.map((d) => {
  const m = META[String(d.n)];
  return { text: `${d.n}. ${domena(m.strona)}`, options: { hyperlink: { url: m.strona, tooltip: m.obraz }, color: C.accent4 } };
});
[fot.slice(0, 8), fot.slice(8)].forEach((col, c) => {
  s.addText(col.map((r, i) => ({ text: r.text, options: { ...r.options, breakLine: i < col.length - 1, paraSpaceAfter: 6 } })),
    { x: 0.72 + c * 4.2, y: 1.95, w: 4.0, h: 4.3, isTextBox: true, fontSize: 14, valign: "top", margin: 0 });
});
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 9.3, y: 1.95, w: 3.3, h: 4.3, rectRadius: 0.12,
  fill: { color: C.accent2 }, objectName: "Uwaga" });
s.addText("Zdjęcia to obrazy główne artykułów źródłowych, użyte jako cytat z podaniem źródła. Prawa należą do wydawców. Przed użyciem komercyjnym poza szkoleniem warto to sprawdzić.",
  { x: 9.55, y: 2.15, w: 2.8, h: 3.9, isTextBox: true, fontSize: 13.5, color: C.text1, valign: "top", margin: 0 });
s.addNotes("Obrazy pobrane skryptem generator/pobierz_obrazy.py (og:image ze stron źródłowych), lista adresów w generator/obrazy/zrodla_obrazow.json.");

// ---------- zakończenie ----------
s = pres.addSlide({ masterName: "SEKCJA", sectionTitle: "Załączniki" });
bigTitle(s, "Pytania i dyskusja", "Który incydent zaskoczył was najbardziej?", true);

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("Zapisano", OUT);
})();
