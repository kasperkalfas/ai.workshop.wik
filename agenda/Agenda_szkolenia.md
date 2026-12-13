# Agenda szkolenia

**Tytuł**: Szkolenie AI — Wodociągi i Kanalizacja, Opole
**Organizator**: Park Naukowo-Technologiczny w Opolu — dla Wodociągów i Kanalizacji w Opolu
**Prowadzący**: Kasper Kalfas (CloudKasper)
**Terminy**: do ustalenia z PNT — 3 dni, ok. 4 h dydaktyczne dziennie (łącznie ok. 12 h, z wyłączeniem przerw)
**Godziny**: propozycja 8:30–13:00 (4 h zajęć + 2 przerwy po 15 min); Dzień 1: 8:30–13:15 (przerwa 30 min o 9:30 + przerwa 15 min)
**Miejsce**: do ustalenia
**Uczestnicy**: do ustalenia (liczba osób, działy)

Status: wersja robocza na podstawie agendy od PNT z 13.10.2026, z dodanym blokiem o etyce AI
(prośba Tomasza Załężnego). Czasy Dnia 1 skrócone tak, żeby zmieścić się w 4 h — do potwierdzenia z PNT.

---

## Dzień 1 — Podstawy AI, etyka, dane i narzędzia GenAI

| Godzina | Blok | Czas |
|---|---|---|
| 8:30 – 9:00 | A. Przedstawienie i świadomość AI (PNT) | 30 min |
| 9:00 – 9:30 | B. Wstęp do AI: Machine Learning, GenAI, Tooling AI (cz. 1) | 30 min |
| 9:30 – 10:00 | Przerwa | 30 min |
| 10:00 – 10:45 | B. Wstęp do AI: Machine Learning, GenAI, Tooling AI (cz. 2) | 45 min |
| 10:45 – 11:15 | C. Etyka AI | 30 min |
| 11:15 – 12:00 | D. Dane jako fundament AI | 45 min |
| 12:00 – 12:15 | Przerwa | 15 min |
| 12:15 – 13:15 | E. Przedstawienie narzędzi GenAI | 60 min |

### Blok A (30 min) — Przedstawienie i świadomość AI
- Część prowadzona przez PNT.
- Przedstawienie prowadzącego i uczestników, oczekiwania wobec szkolenia.

### Blok B (75 min) — Wstęp do AI
- **Machine Learning** — jak model uczy się z danych; przykłady z wodociągów: predykcja awarii rur,
  wykrywanie wycieków, prognoza zapotrzebowania na wodę, optymalizacja pracy pomp, inspekcja kanałów.
- **GenAI** — sieci neuronowe, transformery, duże modele językowe (LLM), modele polskie (Bielik).
- **Tooling AI** — RAG (AI na własnych dokumentach), agenci AI, halucynacje, temperatura modelu,
  zasada weryfikacji wyników.

### Blok C (30 min) — Etyka AI
- Siedem wymagań godnej zaufania AI (rama UE) na przykładach z wodociągów: nadzór człowieka,
  niezawodność, prywatność, przejrzystość, sprawiedliwość, środowisko, rozliczalność.
- Kto odpowiada za decyzję przygotowaną przez AI — zasada „AI przygotowuje, człowiek decyduje".
- Zapowiedź wymogów prawnych (szczegóły w Dniu 2).
- Ćwiczenie w parach: „Czy to jest w porządku?" — ocena czterech sytuacji z użyciem AI.

### Blok D (45 min) — Dane jako fundament AI
- Zasada „Data First, AI Second" — AI nie naprawia złych danych, tylko szybciej je powiela.
- Rodzaje danych w firmie wodociągowej (sieć, taryfy, odczyty, telemetria SCADA, GIS, dokumenty)
  i ich przepływ między systemami.
- Jakość danych: kompletność, spójność, aktualność, dokładność; najczęstsze pułapki.
- **Zasady bezpiecznego użycia danych w narzędziach AI** — co wolno, a czego nie wolno wprowadzać.
- Ćwiczenie: znajdowanie błędów w tabeli odczytów wodomierzy — najpierw ręcznie, potem z AI.

### Blok E (60 min) — Przedstawienie narzędzi GenAI
- Mapa narzędzi w 7 kategoriach: czat, asystenci Microsoft 365, wyszukiwanie ze źródłami, praca na
  własnych dokumentach, obrazy, mowa, automatyzacja i agenci.
- Jak wybrać narzędzie — gdzie są dane, czy mogą tam trafić, czy potrzebne są aktualne fakty.
- Dobre polecenie: formuła P.K.Z.O. (Persona, Kontekst, Zadanie, Ograniczenia).
- Demo na żywo i ćwiczenia: komunikat o przerwie w dostawie wody, odpowiedź na reklamację,
  uproszczenie instrukcji technicznej.

---

## Dzień 2 — Systemy AI, koszty, regulacje i porównanie narzędzi

| Godzina | Blok | Czas |
|---|---|---|
| 8:30 – 9:00 | A. Przedstawienie i kategoryzacja systemów AI | 30 min |
| 9:00 – 9:30 | B. Koszty oraz infrastruktura AI | 30 min |
| 9:30 – 9:45 | Przerwa | |
| 9:45 – 10:45 | C. Regulacje i AI Act — od technicznej strony | 60 min |
| 10:45 – 11:00 | Przerwa | |
| 11:00 – 13:00 | D. Jakie możliwości daje nam Copilot, a jakie Claude | 120 min |

### Blok A (30 min) — Przedstawienie i kategoryzacja systemów AI
- Rodzaje systemów AI: predykcyjne i generatywne, asystenci, agenci, systemy wbudowane w urządzenia.
- Kategorie ryzyka systemów AI — wprowadzenie do bloku o regulacjach.

### Blok B (30 min) — Koszty oraz infrastruktura AI
- Modele rozliczeń: abonament na użytkownika, płatność za użycie (API), licencje firmowe.
- Chmura czy model lokalny — koszty, wymagania sprzętowe, kontrola nad danymi.
- Na czym polega bezpieczne wdrożenie w firmie z infrastrukturą krytyczną.

### Blok C (60 min) — Regulacje i AI Act — od technicznej strony
- AI Act: harmonogram obowiązków, zakazane praktyki, obowiązek kompetencji AI pracowników.
- Systemy wysokiego ryzyka — AI w zarządzaniu dostawami wody jako infrastruktura krytyczna.
- Obowiązki użytkownika systemu AI: nadzór człowieka, rejestrowanie zdarzeń, przejrzystość wobec
  mieszkańców.
- Powiązania z RODO oraz wymogami cyberbezpieczeństwa dla podmiotów kluczowych.

### Blok D (120 min) — Jakie możliwości daje nam Copilot, a jakie Claude
- Microsoft Copilot (Microsoft 365) i Claude — czym się różnią, do czego mają dostęp, jak są licencjonowane.
- Te same zadania wykonane w obu narzędziach: praca na dokumentach, Excel, PowerPoint, poczta i spotkania.
- Kiedy które narzędzie wybrać — praktyczne zasady.

---

## Dzień 3 — Bezpieczeństwo, AI w praktyce i wdrożenie w organizacji

| Godzina | Blok | Czas |
|---|---|---|
| 8:30 – 9:00 | A. Bezpieczeństwo AI | 30 min |
| 9:00 – 10:30 | B. GenAI w praktyce | 90 min |
| 10:30 – 10:45 | Przerwa | |
| 10:45 – 11:45 | C. Burza mózgów: wdrożenie AI w organizacji (cz. 1) | 60 min |
| 11:45 – 12:00 | Przerwa | |
| 12:00 – 13:00 | C. Burza mózgów: ocena pomysłów wg TELOS (cz. 2) i podsumowanie | 60 min |

### Blok A (30 min) — Bezpieczeństwo AI
- Najważniejsze zagrożenia: wyciek danych, prompt injection, ataki na modele, zbyt szerokie
  uprawnienia agentów, „shadow AI" (narzędzia używane bez wiedzy firmy).
- Zasady bezpiecznej pracy z AI w firmie i elementy polityki korzystania z AI.

### Blok B (90 min) — GenAI w praktyce
- **Asystenci AI** — praca na dokumentach i bazie wiedzy firmy, powtarzalne zadania.
- **Tworzenie prezentacji z AI** — od danych do prezentacji z jasnym przekazem.
- **Data Science** — analiza danych z pomocą AI: od pytania, przez wykres, do wniosku.
- Ćwiczenia na danych fikcyjnych wzorowanych na pracy wodociągów.

### Blok C (120 min) — Burza mózgów: wdrożenie AI w organizacji
- Zbieranie pomysłów na wykorzystanie AI w działach WiK (eksploatacja sieci, obsługa klienta,
  finanse, administracja).
- Ocena pomysłów wg zasady **TELOS**: wykonalność techniczna, ekonomiczna, prawna, operacyjna
  i harmonogramowa.
- Wybór 2–3 pomysłów z najlepszą oceną i pierwsze kroki wdrożenia.
- Podsumowanie szkolenia, pytania, certyfikaty.
