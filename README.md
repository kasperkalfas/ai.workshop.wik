# Workshop Opole WiK — szkolenie AI dla Wodociągów i Kanalizacji w Opolu

## W skrócie

Materiały do trzydniowego szkolenia AI dla Wodociągów i Kanalizacji w Opolu, organizowanego przez
Park Naukowo-Technologiczny w Opolu. Szkolenie obejmuje podstawy AI, etykę, dane, narzędzia GenAI,
koszty, prezentacje z AI, GenAI w praktyce, bezpieczeństwo, AI Act oraz burzę mózgów o wdrożeniu AI.
Najważniejsza zasada: **wszystkie dane w ćwiczeniach są wymyślone**.

| | |
|---|---|
| **Prowadzący** | Kasper Kalfas (CloudKasper) |
| **Zamawiający** | Park Naukowo-Technologiczny w Opolu (PNT) |
| **Klient** | Wodociągi i Kanalizacja w Opolu (WiK) |
| **Terminy** | do ustalenia — 3 dni, ok. 4 h dziennie |
| **Miejsce** | do ustalenia |
| **Agenda** | [niżej](#agenda) |

## Agenda

Wersja robocza na podstawie agendy od PNT z 13.10.2026, z dodanym blokiem o etyce AI. Godziny są
propozycją. Dzień 1 trwa 8:30–13:15 (przerwa 30 min o 9:30), Dzień 2 8:30–13:30, Dzień 3
8:30–12:30. Czasy do potwierdzenia z PNT.

### Dzień 1 — Podstawy AI, etyka, dane i narzędzia GenAI

| Godzina | Blok |
|---|---|
| 8:30 – 9:00 | A. Przedstawienie i świadomość AI (PNT) |
| 9:00 – 9:30 | B. Wstęp do AI, cz. 1 |
| 9:30 – 10:00 | Przerwa (30 min) |
| 10:00 – 10:45 | B. Wstęp do AI, cz. 2 |
| 10:45 – 11:15 | C. Etyka AI |
| 11:15 – 12:00 | D. Dane jako fundament AI |
| 12:00 – 12:15 | Przerwa |
| 12:15 – 13:15 | E. Przedstawienie narzędzi GenAI |

**A. Przedstawienie i świadomość AI (30 min)**
- Część prowadzona przez PNT (kto prowadzi, do ustalenia).
- Przedstawienie prowadzącego i uczestników, oczekiwania wobec szkolenia.
- Szkolenie jako realizacja obowiązku kompetencji w zakresie AI (art. 4 AI Act, od lutego 2025).

**B. Wstęp do AI: Machine Learning, GenAI, Tooling (75 min)**
- Machine Learning: jak model uczy się z danych; uczenie maszynowe w wodociągach (predykcja awarii
  rur, wycieki z nocnego przepływu, prognoza zapotrzebowania, praca pomp, inspekcja kanałów).
- GenAI: sieci neuronowe, transformery, duże modele językowe (LLM).
- Tooling AI: RAG (AI na własnych dokumentach), agenci AI (przykład: agent awaryjny), halucynacje,
  zasada weryfikacji wyników.

**C. Etyka AI (30 min)**
- Historie: Kosiński, rekrutacja, COMPAS, afera zasiłkowa w Holandii, uprzedzenia GenAI.
- Wytyczne UE: 3 filary, 4 zasady, 7 wymagań godnej zaufania AI na przykładach WiK, lista ALTAI.
- AI Act w skrócie: piramida ryzyka, zakazy, dostawy wody jako wysokie ryzyko (szczegóły w Dniu 3).
- Zasada „AI przygotowuje, człowiek decyduje”; 5 kroków dla WiK.
- Ćwiczenie „Czy to jest w porządku?” (klucz w notatkach).

**D. Dane jako fundament AI (45 min)**
- „Data First, AI Second”: AI nie naprawia złych danych, tylko szybciej je powiela.
- Dane w firmie wodociągowej (sieć, odczyty, taryfy, SCADA, GIS, dokumenty) i ich przepływ.
- Jakość danych: kompletność, spójność, aktualność, dokładność.
- Co wolno, a czego nie wolno wprowadzać do narzędzi AI (zależy od umowy, do ustalenia).
- Ćwiczenie: tabela 10 odczytów wodomierzy z 8 błędami, najpierw ręcznie, potem z AI.

**E. Przedstawienie narzędzi GenAI (60 min)**
- Mapa narzędzi w 7 kategoriach; jak wybrać narzędzie (gdzie są dane, czy mogą tam trafić).
- Dobre polecenie: P.K.Z.O. (Persona, Kontekst, Zadanie, Ograniczenia).
- Pokaz 9 systemów AI na wspólnej historii awarii AW-2026-026 i tym samym pytaniu kontrolnym.
- Ćwiczenia: komunikat o przerwie w dostawie, odpowiedź na reklamację, uproszczenie instrukcji.

### Dzień 2 — Systemy AI, koszty, prezentacje z AI i GenAI w praktyce

| Godzina | Blok |
|---|---|
| 8:30 – 9:00 | A. Kategoryzacja systemów AI |
| 9:00 – 9:30 | B. Koszty oraz infrastruktura AI |
| 9:30 – 9:45 | Przerwa |
| 9:45 – 10:45 | C. Prezentacje z AI — ta sama prezentacja w trzech narzędziach |
| 10:45 – 11:00 | Przerwa |
| 11:00 – 12:15 | D. GenAI w praktyce, cz. 1 |
| 12:15 – 12:30 | Przerwa |
| 12:30 – 13:30 | D. GenAI w praktyce, cz. 2 |

Na otwarcie dnia: krótkie podsumowanie Dnia 1.

**A. Kategoryzacja systemów AI (30 min)**
- Mapa 9 obszarów zastosowań AI w WiK; poziomy: łatwe, trudne, niemal niemożliwe.
- Macierz wartość × wykonalność; „Kupić czy zbudować?” (gotowe narzędzie, platforma, własny model).
- TELOS (skala 0–5): wykonalność techniczna, ekonomiczna, prawna, operacyjna, harmonogramowa;
  2 przykłady WiK (asystent reklamacji, agent sterujący pompami) i ćwiczenie. TELOS wraca w Dniu 3.

**B. Koszty oraz infrastruktura AI (30 min)**
- 3 sposoby płacenia: abonament, licencja firmowa, API (tokeny).
- Cennik 5 systemów (Gemini, Claude Code, MS Copilot, Gamma, Perplexity); 50 licencji Copilot vs
  Claude; miks narzędzi dla WiK (ok. 79 tys. zł rocznie).
- Hurtownia danych dla 5 systemów (Fabric vs Databricks).
- Sprzęt i energia: dlaczego GPU, dlaczego serwer z AI jest drogi, dane decydują o miejscu AI
  (chmura, hybryda, serwer), zużycie prądu i wody.
- Własny czat AI: trzy drogi (serwer, karta w chmurze, API), architektura, wybór modelu, koszty.

**C. Prezentacje z AI (60 min)**
- Ta sama prezentacja o awariach sieci w trzech narzędziach: Gamma, Gemini Canvas → Prezentacje
  Google, Claude Code ze skillem pptx.
- Porównanie, pułapki, karta oceny 0–2 pkt × 5 kryteriów, sprawdzenie liczb z kluczem.

**D. GenAI w praktyce: asystenci AI, Data Science (135 min)**
- Asystenci AI na dokumentach i bazie wiedzy firmy; tokeny i okno kontekstu.
- Prywatny czat BOK WiK na Databricks: prompt bez bazy wiedzy zmyśla, z bazą wiedzy odpowiada;
  trace'y i eval (pokaz 30 min, ćwiczenie 15 min, zadanie „trace to czarna skrzynka”).
- Data Science: hurtownia WiK (bronze → silver → gold), dashboardy AI/BI i Genie, pytania
  do danych językiem naturalnym.

### Dzień 3 — Bezpieczeństwo, AI Act i wdrożenie w organizacji

AI Act przeniesiony z Dnia 2, GenAI w praktyce przeniesione do Dnia 2.

| Godzina | Blok |
|---|---|
| 8:30 – 9:00 | A. Bezpieczeństwo AI |
| 9:00 – 10:00 | B. Regulacje i AI Act — od technicznej strony |
| 10:00 – 10:15 | Przerwa |
| 10:15 – 11:15 | C. Burza mózgów (TELOS), cz. 1 |
| 11:15 – 11:30 | Przerwa |
| 11:30 – 12:30 | C. Burza mózgów (TELOS), cz. 2 |

Na otwarcie dnia (10–15 min, kosztem bloku A): podsumowanie Dnia 2 i rozgrzewka (3 pytania).

**A. Bezpieczeństwo AI (30 min)**
- 15 incydentów AI z lat 2023–2026 w 5 grupach (wyciek danych, deepfake, prompt injection,
  agenci z za szerokimi uprawnieniami, łańcuch dostaw).
- Ćwiczenie „Które 3 mogą zdarzyć się u nas?”.
- Zasady bezpiecznej pracy z AI w firmie z infrastrukturą krytyczną; powiązanie
  z cyberbezpieczeństwem; ćwiczenia nie dotykają danych o sieci i SCADA.

**B. Regulacje i AI Act od technicznej strony (60 min)**
- 4 kroki: czy to system AI → jaka jest nasza rola (dostawca czy podmiot stosujący) → kategoria
  ryzyka → wymagania.
- Praktyki zakazane i systemy wysokiego ryzyka; dostawy wody jako infrastruktura krytyczna
  (załącznik III pkt 2) i wyłączenia z art. 6 ust. 3.
- Wymagania dla wysokiego ryzyka: zarządzanie ryzykiem, dane, dokumentacja, rejestry zdarzeń,
  nadzór człowieka, cyberbezpieczeństwo.
- Obowiązki podmiotu stosującego (WiK): instrukcja obsługi, przeszkolony nadzór, rejestry przez co
  najmniej 6 miesięcy, informacja dla pracowników, zgłaszanie incydentów; kompetencje (art. 4).
- Ćwiczenie: klasyfikacja pomysłów z WiK według AI Act.
- Do sprawdzenia przed szkoleniem: omnibus cyfrowy (terminy wysokiego ryzyka), wytyczne KE do
  art. 6, polska ustawa o systemach AI.

**C. Burza mózgów: wdrożenie AI w organizacji (120 min)**
- Otwarcie: pokaz „Przewidywanie awarii pomp WiK” na Databricks (30 min), potem jego ocena TELOS.
- Zbieranie pomysłów w działach WiK (eksploatacja sieci, produkcja wody, obsługa klienta,
  finanse, administracja); lista pomysłów startowych, żeby nie zaczynać od pustej kartki.
- Ocena pomysłów wg TELOS na karcie oceny; flagi przy L (AI Act) i O (zmiana w organizacji).
- Wybór 2–3 najlepszych pomysłów i pierwsze kroki wdrożenia.
- Podsumowanie szkolenia, pytania, certyfikaty.

## Materiały

### Dzień 1 — gotowe

| Plik | Blok |
|---|---|
| [day-1/day-1-wik-A-B-wstep-do-ai.pptx](day-1/day-1-wik-A-B-wstep-do-ai.pptx) | Świadomość AI i wstęp do AI |
| [day-1/day-1-wik-etyka-ai-w-ue.pptx](day-1/day-1-wik-etyka-ai-w-ue.pptx) | Etyka AI w UE (z ćwiczeniem) |
| [day-1/day-1-wik-D-dane-jako-fundament.pptx](day-1/day-1-wik-D-dane-jako-fundament.pptx) | Dane jako fundament AI (z ćwiczeniem) |
| [day-1/day-1-wik-E-narzedzia-genai.pptx](day-1/day-1-wik-E-narzedzia-genai.pptx) | Narzędzia GenAI (demo i ćwiczenia) |
| [day-1/blok-E-pokaz-systemow-ai/](day-1/blok-E-pokaz-systemow-ai/README.md) | Scenariusz pokazu 9 systemów AI do bloku E |
| [day-1/day1-claude.pptx](day-1/day1-claude.pptx) | Claude Czat: P.K.Z.O., analiza dokumentów, Artifacts |
| [day-1/claude-zadania/](day-1/claude-zadania/README.md) | 8 zadań w Claude Czat (praca własna) |

### Dzień 2

| Materiał | Blok |
|---|---|
| [day-2/day-2-wik-podsumowanie-dnia-1.pptx](day-2/day-2-wik-podsumowanie-dnia-1.pptx) | Otwarcie dnia: podsumowanie Dnia 1 |
| [day-2/day-2-wik-A-kategoryzacja-systemow-ai.pptx](day-2/day-2-wik-A-kategoryzacja-systemow-ai.pptx) | A. Kategoryzacja systemów AI |
| [day-2/day-2-wik-B-koszty-i-infrastruktura.pptx](day-2/day-2-wik-B-koszty-i-infrastruktura.pptx) | B. Koszty oraz infrastruktura AI |
| [day-2/day-2-wik-C-prezentacje-z-ai.pptx](day-2/day-2-wik-C-prezentacje-z-ai.pptx), [day-2/cwiczenie-prezentacje-z-ai/](day-2/cwiczenie-prezentacje-z-ai/README.md) | C. Prezentacje z AI (ćwiczenie w trzech narzędziach) |
| [day-2/eval-i-prywatny-czat-databricks/](day-2/eval-i-prywatny-czat-databricks/README.md) | D. GenAI w praktyce: prywatny czat BOK WiK na Databricks, trace'y i eval (pokaz i ćwiczenie) |
| [day-2/hurtownia-wik/](day-2/hurtownia-wik/README.md) | Pokazowa hurtownia WiK w Databricks: dashboardy i Genie |
