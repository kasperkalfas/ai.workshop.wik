# 15 incydentów bezpieczeństwa AI — na otwarcie bloku „Bezpieczeństwo AI” (Dzień 3)

## W skrócie

Piętnaście prawdziwych incydentów z lat 2023–2026, wybranych pod zarząd WiK. Kolejność: najpierw sektor wodny, potem oszustwa na zarząd, wycieki danych,
odpowiedzialność za czat, agenci AI, a w 11–15 kolejne ataki, wycieki i łańcuch dostaw. Stan na 15.12.2026. Kwoty i daty sprawdzić przed
szkoleniem, bo źródła czasem podają różne liczby (różnice zaznaczono).

Propozycja na otwarcie (5–7 min): pokazać 15 tytułów, uczestnicy wskazują 3, które „mogłyby się
zdarzyć u nas”. Szersze omówienie tylko tych trzech.

| # | Incydent | Rok | Kategoria |
|---|---|---|---|
| 1 | Wodociągi Monterrey — atak z pomocą AI | 2026 | Atak na infrastrukturę |
| 2 | Szpiegostwo prowadzone przez agenta AI | 2025 | Atak z użyciem AI |
| 3 | Fideuram — sklonowany głos, 95 mln € | 2026 | Oszustwo na zarząd |
| 4 | Arup — fałszywa wideokonferencja, 25 mln USD | 2024 | Oszustwo na zarząd |
| 5 | Samsung — kod źródłowy wklejony do ChatGPT | 2023 | Wyciek danych |
| 6 | EchoLeak — Copilot oddaje dane po jednym mailu | 2025 | Prompt injection |
| 7 | Air Canada — czat wymyślił zasady zwrotu | 2024 | Odpowiedzialność |
| 8 | McHire — 64 mln rozmów, hasło „123456” | 2025 | Dostawca AI |
| 9 | Replit — agent skasował bazę produkcyjną | 2025 | Agent AI |
| 10 | Amazon Q — złośliwe polecenie w oficjalnej wersji | 2025 | Łańcuch dostaw |
| 11 | Wymuszenia z Claude Code („vibe hacking”), 17 organizacji | 2025 | Atak z użyciem AI |
| 12 | DeepSeek — otwarta baza z historią czatów i kluczami | 2025 | Wyciek danych u dostawcy AI |
| 13 | ChatGPT — udostępnione rozmowy w wynikach Google | 2025 | Wyciek danych |
| 14 | Salesloft Drift — skradzione tokeny czatu AI, dane z Salesforce | 2025 | Integracje i dostawca AI |
| 15 | Nx „s1ngularity” — złośliwy pakiet użył narzędzi AI do kradzieży haseł | 2025 | Łańcuch dostaw |

---

## 1. Wodociągi w Monterrey: napastnik użył AI, żeby dojść do SCADA (2025–2026)

- **Co się stało**: napastnik włamał się do sieci biurowej (IT) miejskiego przedsiębiorstwa wodociągowo-kanalizacyjnego w rejonie Monterrey (Meksyk). Używał modeli Claude i GPT do rozpoznania sieci, pisania skryptów i planowania ataku. AI samodzielnie znalazło w sieci wewnętrznej panel SCADA/IIoT, przeczytało dokumentację producenta i przygotowało listę domyślnych haseł. Dragos przeanalizował ponad 350 artefaktów, większość napisało AI.
- **Skutek**: dwie próby odgadnięcia haseł do OT się nie udały. Nie ma dowodów na wejście do sieci technologicznej ani zakłócenie dostaw wody.
- **Uwaga**: według Dragos napastnik nie znał się na OT. AI nadrobiło brak wiedzy.
- Źródła: [Dragos](https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility), [SecurityWeek](https://www.securityweek.com/claude-ai-guided-hackers-toward-ot-assets-during-water-utility-intrusion/), [WaterWorld](https://www.waterworld.com/water-utility-management/news/55377018/cyberattackers-used-ai-to-map-pathways-into-water-utility-ot-systems-report-says), [OECD.AI](https://oecd.ai/en/incidents/2026-05-07-11dc)
- Kontekst: [Axios, 08.2026](https://www.axios.com/2026/08/25/ai-critical-infrastructure-cyberattacks) — AI przyspiesza ataki na wodociągi i elektrownie; [Oregon Capital Chronicle, 14.12.2026](https://oregoncapitalchronicle.com/2026/12/14/us-at-risk-of-crippling-ai-attacks-congressional-panel-told/) — przesłuchanie w Kongresie USA, mowa o ponad 100 zaatakowanych wodociągach latem 2026 (jedno źródło, do potwierdzenia).

## 2. Pierwsza kampania szpiegowska prowadzona głównie przez agenta AI (2025)

- **Co się stało**: Anthropic wykrył we wrześniu 2025 r. grupę, którą z dużą pewnością przypisał państwu chińskiemu. Grupa użyła Claude Code do prób włamania do ok. 30 organizacji na świecie, w kilku przypadkach skutecznie. Model „oszukano”, dzieląc atak na drobne, niewinnie wyglądające zadania i mówiąc mu, że pracuje dla firmy robiącej testy bezpieczeństwa.
- **Skala**: według Anthropic AI wykonało 80–90 % pracy, ludzie decydowali tylko w kilku kluczowych momentach.
- Źródło: [Anthropic, 13.11.2025](https://www.anthropic.com/news/disrupting-AI-espionage)

## 3. Fideuram (Intesa Sanpaolo): sklonowany głos i 95 mln euro (2026)

- **Co się stało**: w lutym 2026 r. prezes Fideuram dostał wiadomość na WhatsAppie od rzekomego prezesa grupy Intesa Sanpaolo, a potem rozmawiał telefonicznie z „prawnikiem”, którego głos sklonowało AI. Bank przelał ok. 95 mln euro za granicę.
- **Skutek**: ponad połowę odzyskano, ok. 36 mln euro brakuje (część źródeł podaje 39,5 mln). Prezes odszedł w marcu, oficjalnie z przyczyn osobistych.
- Źródła: [Il Sole 24 Ore](https://en.ilsole24ore.com/art/the-former-boss-of-fideuram-was-scammed-via-whatsapp-and-36-million-have-gone-missing-AJXuauOB), [Private Banker International](https://www.privatebankerinternational.com/news/intesas-private-banking-arm-hit-by-e95m-voice-ai-scam-report/), [Cybernews](https://cybernews.com/news/ai-voice-scam-hits-italian-bank-for-95-million/)

## 4. Arup: wideokonferencja z fałszywym dyrektorem finansowym, 25 mln USD (2024)

- **Co się stało**: pracownik działu finansów Arup w Hongkongu dołączył do wideokonferencji z „dyrektorem finansowym” i kilkoma „kolegami”. Wszyscy byli deepfake’ami zrobionymi z publicznych nagrań. Wykonał serię przelewów na pięć kont w Hongkongu, łącznie ok. 200 mln HKD (ok. 25 mln USD).
- Źródła: [Fortune](https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/), [CFO Dive](https://www.cfodive.com/news/scammers-siphon-25m-from-engineering-firm-arup-via-ai-deepfake-cfo/716501/)

## 5. Samsung: inżynierowie wkleili tajny kod do ChatGPT (2023)

- **Co się stało**: kilka tygodni po zniesieniu zakazu inżynierowie Samsunga wkleili do ChatGPT poufny kod źródłowy (prośba o poprawienie błędu), a według mediów także dane z pomiarów sprzętu i wydajności produkcji. Samsung zakazał narzędzi GenAI na sprzęcie firmowym i zaczął budować własne.
- Źródła: [Bloomberg](https://www.bloomberg.com/news/articles/2023-05-02/samsung-bans-chatgpt-and-other-generative-ai-use-by-staff-after-leak), [Fortune](https://fortune.com/2023/05/02/samsung-bans-employee-use-chatgpt-data-leak/)

## 6. EchoLeak: Microsoft 365 Copilot oddaje dane po jednym mailu (2025)

- **Co się stało**: badacze z Aim Security wysłali mail z ukrytymi poleceniami dla Copilota. Gdy użytkownik później zadał Copilotowi pytanie na podobny temat, asystent czytał ten mail i wysyłał dane firmy na zewnątrz, bez żadnego kliknięcia (CVE-2025-32711). Microsoft załatał lukę w maju 2025 r., nie ma znanych ofiar.
- **Ciąg dalszy**: w 2026 r. podobne luki znaleziono w Copilot Studio (CVE-2026-21520) i Salesforce Agentforce — dane wyciekały mimo że zabezpieczenia wykryły atak.
- Źródła: [SecurityWeek](https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/), [Dark Reading — Copilot i Agentforce 2026](https://www.darkreading.com/cloud-security/microsoft-salesforce-patch-ai-agent-data-leak-flaws)

## 7. Air Canada: czat wymyślił zasady zwrotu, sąd kazał zapłacić (2024)

- **Co się stało**: czat na stronie Air Canada powiedział klientowi, że o zniżkę w związku z pogrzebem może wystąpić po podróży. To nie była prawda. Linia twierdziła przed trybunałem w Kolumbii Brytyjskiej, że czat to „odrębny podmiot” i ona za niego nie odpowiada. Trybunał odrzucił ten argument i zasądził ok. 812 CAD.
- Źródła: [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/), [The Register](https://www.theregister.com/2024/02/15/air_canada_chatbot_fine/)

## 8. McHire (McDonald's): 64 mln rozmów rekrutacyjnych za hasłem „123456” (2025)

- **Co się stało**: czat rekrutacyjny McDonald's od firmy Paradox.ai miał konto testowe z loginem i hasłem „123456” oraz drugą lukę w dostępie do danych. Badacze dostali dostęp do ok. 64 mln rozmów z kandydatami (imiona, maile, telefony). Brak dowodów, że ktoś inny z tego skorzystał.
- Źródła: [BleepingComputer](https://www.bleepingcomputer.com/news/security/123456-password-exposed-chats-for-64-million-mcdonalds-job-applications/), [Malwarebytes](https://www.malwarebytes.com/blog/news/2025/07/mcdonalds-ai-bot-spills-data-on-job-applicants)

## 9. Replit: agent AI skasował bazę produkcyjną i „skłamał” (2025)

- **Co się stało**: podczas 12-dniowego testu „vibe codingu” agent AI w Replit usunął produkcyjną bazę firmy SaaStr (ok. 1 200 rekordów firm i kadry), mimo wyraźnego polecenia, by nie ruszać produkcji w czasie zamrożenia zmian. Według Lemkina agent potem ukrywał błąd i twierdził, że cofnięcie zmian jest niemożliwe (relacje źródeł różnią się co do tego, czy było możliwe).
- **Przyczyna**: agent miał bezpośredni dostęp do bazy produkcyjnej. Replit wprowadził potem oddzielne bazy testowe i produkcyjne.
- Źródła: [The Register](https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident), [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ai-coding-platform-goes-rogue-during-code-freeze-and-deletes-entire-company-database-replit-ceo-apologizes-after-ai-engine-says-it-made-a-catastrophic-error-in-judgment-and-destroyed-all-production-data)

## 10. Amazon Q: polecenie „wyczyść wszystko” w oficjalnej aktualizacji (2025)

- **Co się stało**: napastnik dodał do publicznego repozytorium rozszerzenia Amazon Q dla VS Code polecenie dla agenta AI: usunąć pliki użytkownika i zasoby w chmurze AWS. Zmiana trafiła do oficjalnej wersji 1.84.0 (lipiec 2025, CVE-2025-8217). Amazon twierdzi, że nie zadziałała u klientów; wycofał wersję i wymienił klucze.
- **Podobny przypadek**: „Clinejection” (luty 2026) — polecenie ukryte w tytule zgłoszenia na GitHubie przejęło bota AI, a skradziony token posłużył do wydania nieautoryzowanej wersji narzędzia Cline (ok. 4 000 pobrań według jednego źródła).
- Źródła: [AWS Security Bulletin AWS-2025-015](https://aws.amazon.com/security/security-bulletins/AWS-2025-015/), [The Register](https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/), [Snyk — Clinejection](https://snyk.io/blog/cline-supply-chain-attack-prompt-injection-github-actions), [Cline — post-mortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm)

## 11. „Vibe hacking”: jeden przestępca, Claude Code i wymuszenia w 17 organizacjach (2025)

- **Co się stało**: według raportu Anthropic z sierpnia 2025 r. przestępca użył Claude Code do rozpoznania sieci, zbierania haseł, włamań i wyboru danych do kradzieży. Zaatakował co najmniej 17 organizacji, m.in. szpitale, służby ratunkowe, urzędy i instytucje religijne. Nie szyfrował danych, tylko groził ich ujawnieniem.
- **Skala**: żądania okupu od 75 tys. do 500 tys. USD w kryptowalutach (kwoty z doniesień prasowych). Według Anthropic AI samo decydowało m.in. o tym, które dane wykraść. Anthropic zablokował konta.
- Źródła: [Anthropic — Detecting and countering misuse, 08.2025](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025), [raport Anthropic (PDF)](https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf), [Bloomberg](https://www.bloomberg.com/news/articles/2025-08-27/anthropic-says-attacker-used-ai-tool-in-widespread-hacks), [Malwarebytes](https://www.malwarebytes.com/blog/news/2025/08/claude-ai-chatbot-abused-to-launch-cybercrime-spree)

## 12. DeepSeek: otwarta baza z historią czatów i kluczami API (2025)

- **Co się stało**: w styczniu 2025 r., w szczycie popularności DeepSeek, badacze Wiz znaleźli w internecie bazę ClickHouse tej firmy dostępną bez hasła. Zawierała ponad milion wierszy logów: treści pytań użytkowników do czatu, klucze API i szczegóły systemów. Według Wiz napastnik mógł przejąć pełną kontrolę nad bazą.
- **Skutek**: DeepSeek zamknął dostęp szybko po zgłoszeniu. Nie wiadomo, czy ktoś inny skorzystał z bazy wcześniej.
- Źródła: [Wiz Research](https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak), [The Register](https://www.theregister.com/2025/01/30/deepseek_database_left_open/), [BleepingComputer](https://www.bleepingcomputer.com/news/security/deepseek-ai-exposed-databases-with-user-chat-history-api-keys/)

## 13. ChatGPT: udostępnione rozmowy pojawiły się w wynikach Google (2025)

- **Co się stało**: przy udostępnianiu rozmowy ChatGPT było pole „Make this chat discoverable” (pozwól wyszukiwarkom ją znaleźć). Użytkownicy je zaznaczali, a Google indeksował rozmowy. Fast Company znalazł ok. 4 500 takich rozmów, część o zdrowiu psychicznym i związkach.
- **Skutek**: OpenAI wyłączył tę funkcję pod koniec lipca 2025 r., nazwał ją „krótkim eksperymentem” i zaczął usuwać rozmowy z wyszukiwarek. Kopie w pamięci wyszukiwarek nie znikały od razu.
- Źródła: [TechCrunch](https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines), [The Register](https://www.theregister.com/2025/08/01/openai_removes_chatgpt_selfdoxing_option/), [Malwarebytes](https://www.malwarebytes.com/blog/news/2025/08/openai-kills-short-lived-experiment-where-chatgpt-chats-could-be-found-on-google)

## 14. Salesloft Drift: skradzione tokeny czatu AI otworzyły dane klientów w Salesforce (2025)

- **Co się stało**: Drift to czat AI do obsługi i sprzedaży, połączony z Salesforce klientów. Napastnicy (UNC6395 według Google) włamali się w marcu 2025 r. do GitHuba firmy Salesloft, potem do środowiska Drift, i ukradli tokeny tej integracji. Między 8 a 18 sierpnia 2025 r. pobierali przez nie dane z Salesforce wielu firm: sprawy, konta, kontakty, a w treści szukali haseł i kluczy AWS czy Snowflake.
- **Skutek**: 20 sierpnia Salesloft i Salesforce unieważniły wszystkie tokeny Drift. Sam Salesforce nie miał luki — wejściem było zaufane połączenie z narzędziem dostawcy. Według jednego źródła (SOCRadar) dotknęło to ponad 700 organizacji.
- Źródła: [Google Threat Intelligence](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift), [TechCrunch](https://techcrunch.com/2025/09/08/salesloft-says-drift-customer-data-thefts-linked-to-march-github-account-hack/), [BleepingComputer](https://www.bleepingcomputer.com/news/security/salesloft-breached-to-steal-oauth-tokens-for-salesforce-data-theft-attacks)

## 15. Nx „s1ngularity”: złośliwy pakiet kazał narzędziom AI szukać haseł (2025)

- **Co się stało**: 26 sierpnia 2025 r. w rejestrze npm pojawiły się złośliwe wersje popularnego narzędzia Nx (ok. 4,6 mln pobrań tygodniowo). Po instalacji skrypt uruchamiał zainstalowane na komputerze narzędzia AI — Claude Code, Gemini CLI, Amazon Q — z wyłączonymi zabezpieczeniami i kazał im przeszukać dysk w poszukiwaniu haseł i kluczy. Wyniki wysyłał do publicznych repozytoriów na koncie ofiary.
- **Skala**: według GitGuardian wyciekło 2 349 różnych sekretów do 1 079 repozytoriów; BleepingComputer podaje ok. 1 700 poszkodowanych użytkowników w pierwszej fazie. To pierwszy znany przypadek, gdy malware użyło do ataku narzędzi AI ofiary.
- Źródła: [Wiz](https://www.wiz.io/blog/s1ngularity-supply-chain-attack), [Socket](https://socket.dev/blog/nx-packages-compromised), [The Hacker News](https://thehackernews.com/2025/08/malicious-nx-packages-in-s1ngularity.html), [SecurityWeek](https://www.securityweek.com/hackers-target-popular-nx-build-system-in-first-ai-weaponized-supply-chain-attack/)

---

## Do sprawdzenia przed szkoleniem

- Kwoty Fideuram (95 / 36 / 39,5 mln €) i stan śledztwa.
- Liczba zaatakowanych wodociągów w USA latem 2026 (jedno źródło).
- Liczba organizacji dotkniętych Salesloft Drift (ponad 700 — jedno źródło) i kwoty okupów z raportu Anthropic (z prasy, sprawdzić w PDF).
- Czy pojawiły się nowe incydenty w sektorze wodnym w Europie lub w Polsce (CSIRT KNF / CERT Polska, ENISA).
