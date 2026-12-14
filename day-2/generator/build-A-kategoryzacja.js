// Generator: Dzień 2, blok A — Kategoryzacja systemów AI + TELOS (styl Dnia 1)
// Treść na podstawie: M. Wiącek, „Mierzenie wartości biznesowej projektów AI” (Koźmiński, 7.02.2026),
// przykłady przeniesione na WiK Opole.
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "..", "day-2-wik-A-kategoryzacja-systemow-ai.pptx");

const BG = "FBF3ED", INK = "181818", CORAL = "F66A53", PINK = "FCD5CF",
  EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF", DARK = "B8483A";
const GREEN = "4E7D57", AMBER = "B9801A";
const HEAD = "Geologica SemiBold", BODY = "Karla";
const SRC = "Na podstawie: M. Wiącek, „Mierzenie wartości biznesowej projektów AI”, Akademia Leona Koźmińskiego, 2026. Przykłady WiK — własne.";

const THEME = {
  name: "WiK Dzien 1", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG, accent1: CORAL, accent2: PINK, accent3: EDGE,
    accent4: DARK, accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: DARK },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
pres.title = "Kategoryzacja systemów AI";
pres.author = "Kasper Kalfas";

const X = 0.72, W = 11.89;

pres.defineSlideMaster({
  title: "TYTUL", background: { color: BG },
  objects: [
    { rect: { x: 8.2, y: 0, w: 5.133, h: 7.5, fill: { color: CORAL }, line: { color: CORAL } } },
    { placeholder: { options: { name: "title", type: "title", x: X, y: 1.9, w: 7.1, h: 1.7, fontFace: HEAD, fontSize: 40, color: INK, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: X, y: 4.3, w: 7.0, h: 0.9, fontFace: BODY, fontSize: 17, color: MUTED, valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "quote", type: "body", x: 8.75, y: 2.6, w: 4.0, h: 2.3, fontFace: HEAD, fontSize: 26, color: WHITE, valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "Wodociągi i Kanalizacja w Opolu · Dzień 2", options: { x: X, y: 6.5, w: 7, h: 0.3, fontFace: BODY, fontSize: 11, color: MUTED, margin: 0 } } },
  ],
});
pres.defineSlideMaster({
  title: "TRESC", background: { color: BG },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});
pres.defineSlideMaster({
  title: "KORAL", background: { color: CORAL },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: WHITE, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});

// ---------- pomocnicze ----------
function content(tag, title, section) {
  const s = pres.addSlide({ masterName: "TRESC", sectionTitle: section });
  const tw = 0.24 + tag.length * 0.082;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X, y: 0.53, w: tw, h: 0.27, fill: { color: PINK }, line: { color: PINK }, rectRadius: 0.06, objectName: "Etykieta" });
  s.addText(tag.toUpperCase(), { x: X, y: 0.53, w: tw, h: 0.27, fontFace: BODY, fontSize: 9, color: INK, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(title, { placeholder: "title" });
  return s;
}
function card(s, x, y, w, h, o = {}) {
  const fill = o.fill || PINK;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill },
    line: { color: o.line || (fill === CORAL || fill === DARK ? fill : EDGE), width: 0.75 }, rectRadius: o.r ?? 0.14, objectName: o.name || "Karta" });
}
function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({ x, y, w, h, fontFace: BODY, fontSize: 15, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 4 }, o));
}
function head(s, text, x, y, w, o = {}) {
  txt(s, text, x, y, w, o.h || 0.4, Object.assign({ fontFace: HEAD, fontSize: 19, color: INK }, o));
}
function circleNum(s, n, x, y, d, bg, fg, fs = 18) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: bg }, line: { color: bg }, objectName: "Numer " + n });
  s.addText(String(n), { x, y, w: d, h: d, fontFace: HEAD, fontSize: fs, color: fg, align: "center", valign: "middle", margin: 0, isTextBox: true });
}
function pill(s, text, x, y, w, h, fill, fs = 11) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.08, objectName: "Poziom" });
  s.addText(text, { x, y, w, h, fontFace: HEAD, fontSize: fs, color: WHITE, align: "center", valign: "middle", margin: 0, isTextBox: true });
}
function footnote(s, text) { txt(s, text, X, 6.95, W, 0.3, { fontSize: 10, color: MUTED }); }
function bullets(items, o = {}) {
  return items.map((t, i) => ({ text: t, options: Object.assign({ bullet: { indent: 14 }, breakLine: i < items.length - 1 }, o) }));
}

// ---------- slajd obszaru: łatwe / trudne / niemal niemożliwe ----------
const LEVELS = [["Łatwe", GREEN], ["Trudne", AMBER], ["Niemal niemożliwe", DARK]];
function area(tag, title, rows, wik, algos, stars, maturity, notes) {
  const s = content(tag, title, "9 obszarów AI");
  const LW = 7.75, y0 = 1.72, rh = 1.3, gap = 0.12;
  rows.forEach((r, i) => {
    const y = y0 + i * (rh + gap);
    card(s, X, y, LW, rh, { fill: WHITE });
    pill(s, LEVELS[i][0], X + 0.22, y + (rh - 0.42) / 2, 1.62, 0.42, LEVELS[i][1], i === 2 ? 10.5 : 12);
    txt(s, [
      { text: r[0], options: { bold: true, fontSize: 15, breakLine: true } },
      { text: r[1], options: { fontSize: 13, color: MUTED } },
    ], X + 2.05, y + 0.1, LW - 2.3, rh - 0.2, { valign: "middle", paraSpaceAfter: 3 });
  });
  const RX = X + LW + 0.22, RW = W - LW - 0.22, rhAll = 3 * rh + 2 * gap;
  card(s, RX, y0, RW, rhAll, { fill: CORAL });
  head(s, "W WiK", RX + 0.3, y0 + 0.25, RW - 0.6, { color: WHITE, fontSize: 21 });
  txt(s, bullets(wik), RX + 0.3, y0 + 0.85, RW - 0.55, rhAll - 1.05, { color: WHITE, fontSize: 15, paraSpaceAfter: 10 });
  // dół: algorytmy + dojrzałość
  const by = y0 + rhAll + 0.22;
  txt(s, [
    { text: "Typowe algorytmy: ", options: { bold: true, color: INK } },
    { text: algos, options: { color: MUTED } },
  ], X, by, LW, 0.6, { fontSize: 12 });
  txt(s, "Dojrzałość", RX, by, 1.2, 0.3, { fontSize: 12, bold: true });
  for (let k = 0; k < 6; k++) {
    s.addShape(pres.shapes.OVAL, { x: RX + 1.25 + k * 0.3, y: by + 0.04, w: 0.21, h: 0.21,
      fill: { color: k < stars ? CORAL : BG }, line: { color: CORAL, width: 1 }, objectName: "Dojrzałość" });
  }
  txt(s, maturity, RX, by + 0.33, RW, 0.3, { fontSize: 11, color: MUTED });
  s.addNotes(notes);
  return s;
}

// =====================================================================
// 1. Tytuł
pres.addSection({ title: "Wstęp" });
let s = pres.addSlide({ masterName: "TYTUL", sectionTitle: "Wstęp" });
s.addText("Kategoryzacja systemów AI", { placeholder: "title" });
s.addText("9 obszarów zastosowań AI — co jest łatwe, co trudne, a czego nie obiecujemy. I jak szybko ocenić pomysł metodą TELOS.", { placeholder: "body" });
s.addText("„Nie pytaj, czy AI to umie. Pytaj, czy my to wdrożymy.”", { placeholder: "quote" });
s.addNotes("Blok A Dnia 2, 8:30–9:00 (30 min). Plan: tabela 9 obszarów 3 min, przegląd obszarów 1–9 ok. 12 min (po ok. 1 min na obszar, dłużej przy 3, 4 i 7 — najbliższe WiK), poziomy trudności i macierz 3 min, TELOS 10 min, ćwiczenie 2–5 min albo przeniesione do Dnia 3. Treść na podstawie wykładu dr Martyny Wiącek (Koźmiński, luty 2026), przykłady przeniesione z bankowości na wodociągi.");

// 2. Plan
s = content("Plan bloku", "Co zrobimy w 30 minut", "Wstęp");
[["9 obszarów AI", "Jedna tabela, która porządkuje „sztuczną inteligencję” na 9 rodzajów zadań.", "12 min"],
 ["Łatwe, trudne, niemożliwe", "W każdym obszarze są rzeczy gotowe do wdrożenia i takie, których nie warto obiecywać.", "6 min"],
 ["TELOS", "5 pytań, na które zarząd odpowiada, zanim wyda pieniądze na pomysł z AI.", "12 min"]].forEach((m, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.8, h = 3.9;
  card(s, x, y, w, h, i === 2 ? { fill: WHITE } : {});
  circleNum(s, i + 1, x + 0.3, y + 0.3, 0.55, CORAL, WHITE);
  txt(s, m[2], x + w - 1.3, y + 0.42, 1.0, 0.35, { fontSize: 13, color: MUTED, align: "right" });
  head(s, m[0], x + 0.3, y + 1.05, w - 0.6, { fontSize: 21, h: 0.85 });
  txt(s, m[1], x + 0.3, y + 2.0, w - 0.6, 1.7, { fontSize: 16 });
});
card(s, X, 5.95, W, 0.8, { fill: CORAL, r: 0.06 });
txt(s, "Cel: po tym bloku każdy pomysł z AI w WiK umiecie przypisać do obszaru i ocenić w 5 minut.", X + 0.3, 5.95, W - 0.6, 0.8, { color: WHITE, fontSize: 17, valign: "middle" });
s.addNotes("Jutro (Dzień 3) w burzy mózgów oceniamy własne pomysły WiK właśnie metodą TELOS — dziś uczymy się narzędzia.");

// 3. Tabela 9 obszarów
pres.addSection({ title: "9 obszarów AI" });
s = content("Mapa AI", "Kluczowe obszary zastosowań sztucznej inteligencji", "9 obszarów AI");
const th = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: CORAL }, fontFace: HEAD, fontSize: 13 } });
const AREAS = [
  ["Wizja komputerowa", "Computer Vision", "„Widzenie” przez maszyny — analiza obrazów, wideo i wzorców wizualnych.", "Kontrola jakości w produkcji, rozpoznawanie twarzy, analiza wideo, wykrywanie obiektów, OCR (czytanie dokumentów)."],
  ["Przetwarzanie języka", "NLP", "Rozumienie i przetwarzanie języka naturalnego — tekstu i mowy.", "Chatboty, analiza opinii klientów, tłumaczenia, klasyfikacja dokumentów, analiza rozmów call center."],
  ["AI generatywna", "Generative AI", "Tworzenie nowych treści: tekstu, obrazu, dźwięku, wideo lub kodu.", "Treści marketingowe, podsumowania raportów, grafika (DALL·E, Midjourney), asystenci pisania (ChatGPT, Copilot)."],
  ["Analityka predykcyjna", "Predictive Analytics", "Przewidywanie przyszłych zjawisk na podstawie danych historycznych.", "Prognozy sprzedaży i popytu, zapasy, prognozowanie awarii (predictive maintenance), planowanie budżetu."],
  ["Systemy rekomendacyjne", "Recommender Systems", "Personalizacja — przewidywanie, czego użytkownik chce lub potrzebuje.", "Rekomendacje produktów, filmów (Netflix), muzyki (Spotify), cross-selling i up-selling."],
  ["Analiza mowy i dźwięku", "Speech & Audio AI", "Rozpoznawanie, generowanie i interpretacja mowy i dźwięku.", "Asystenci głosowi, transkrypcje, analiza emocji w rozmowach, monitoring jakości obsługi."],
  ["Wykrywanie anomalii", "Anomaly Detection", "Wykrywanie odstępstw od normy w dużych zbiorach danych.", "Wykrywanie nadużyć (fraudów), awarii, błędów w procesach, cyberbezpieczeństwo."],
  ["Optymalizacja i decyzje", "Optimization & Decision", "Wspieranie decyzji przez modelowanie, symulacje i optymalizację zasobów.", "Optymalizacja tras, planowanie produkcji, dynamiczne ceny, zarządzanie personelem."],
  ["Uczenie ze wzmocnieniem", "Reinforcement Learning", "Nauka przez doświadczenie — model testuje strategie i dostaje nagrody lub kary.", "Autonomiczne pojazdy, roboty, dynamiczne strategie cenowe, gry i symulacje."],
];
const tbl = [[th("Obszar AI"), th("Co robi / cel technologii"), th("Typowe zastosowania biznesowe")]];
AREAS.forEach((a, i) => {
  const f = { fill: { color: i % 2 === 0 ? PINK : WHITE } };
  tbl.push([
    { text: [
      { text: `${i + 1}. ${a[0]}`, options: { bold: true, fontFace: HEAD, fontSize: 12.5, breakLine: true } },
      { text: a[1], options: { fontSize: 10.5, color: MUTED } }], options: f },
    { text: a[2], options: f },
    { text: a[3], options: f },
  ]);
});
s.addTable(tbl, { x: X, y: 1.62, w: W, colW: [3.05, 3.95, 4.89], rowH: [0.4].concat(Array(9).fill(0.545)), fontFace: BODY, fontSize: 12, color: INK, valign: "middle",
  margin: [0, 0.14, 0, 0.14], border: { type: "solid", pt: 1.5, color: BG } });
footnote(s, SRC);
s.addNotes("Tabela porządkuje pojęcie „AI” na 9 rodzajów zadań. Pytanie do sali: który obszar już jest w WiK, choćby w Excelu? (Zwykle: prognozy i wykrywanie anomalii w odczytach.) Kolejne slajdy: każdy obszar osobno, z przykładami z wodociągów.");

// 4. 9 obszarów w WiK
s = content("Mapa AI w WiK", "9 obszarów na przykładach z wodociągów", "9 obszarów AI");
const WIK9 = [
  "Odczyt wodomierza ze zdjęcia, uszkodzenia na nagraniach CCTV kanałów",
  "Przydział maili i zgłoszeń klientów do właściwego działu",
  "Szkice odpowiedzi na reklamacje, komunikaty o przerwach w dostawie",
  "Prognoza zapotrzebowania na wodę, predykcja awarii rur",
  "Podpowiedź procedury z bazy wiedzy dla pracownika BOK",
  "Notatki ze spotkań, transkrypcje zgłoszeń telefonicznych",
  "Podejrzane odczyty wodomierzy, wycieki z nocnego przepływu",
  "Trasy ekip pogotowia, praca pomp pod taryfę energii",
  "Sterowanie uczone na symulatorze sieci — tylko R&D",
];
WIK9.forEach((t, i) => {
  const c = i % 3, r = Math.floor(i / 3), w = 3.83, h = 1.56, x = X + c * (w + 0.2), y = 1.68 + r * (h + 0.17);
  card(s, x, y, w, h, i === 8 ? { fill: WHITE } : {});
  circleNum(s, i + 1, x + 0.22, y + 0.22, 0.46, CORAL, WHITE, 15);
  head(s, AREAS[i][0], x + 0.82, y + 0.24, w - 1.0, { fontSize: 15, h: 0.42, valign: "middle" });
  txt(s, t, x + 0.22, y + 0.8, w - 0.44, 0.7, { fontSize: 13.5 });
});
s.addNotes("Najwięcej wartości dla WiK: 4 (prognozy), 7 (anomalie), 3 (GenAI w obsłudze klienta), 1 (CCTV kanałów). Najmniej: 5 (rekomendacje) i 9 (uczenie ze wzmocnieniem). Uwaga: przykłady związane ze sterowaniem siecią to dane wrażliwe (SCADA) — w ćwiczeniach ich nie używamy.");

// 5. Trzy poziomy trudności
s = content("Jak czytać", "W każdym obszarze: łatwe, trudne, niemal niemożliwe", "9 obszarów AI");
[["Łatwe", GREEN, "Działamy", ["Dane są i mają dobrą jakość", "Technologia znana i sprawdzona", "Proces mierzalny, wartość jasna", "→ PoC lub MVP, potem wdrożenie"]],
 ["Trudne", AMBER, "Projekt R&D", ["Brak danych albo słaba jakość", "Brak gotowego rozwiązania", "Niepewny efekt biznesowy", "→ mały eksperyment, hipoteza, partnerzy (uczelnie, start-upy), dotacje"]],
 ["Niemal niemożliwe", DARK, "Nie obiecujemy", ["AI nie rozumie przyczyn ani intencji", "Nie przewidzi „czarnych łabędzi”", "Nie działa bez danych i bez nadzoru", "→ wracamy do tematu za kilka miesięcy"]]].forEach((m, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.75, h = 4.0;
  card(s, x, y, w, h, { fill: WHITE });
  pill(s, m[0], x + 0.3, y + 0.3, i === 2 ? 2.2 : 1.4, 0.42, m[1], 12);
  head(s, m[2], x + 0.3, y + 0.95, w - 0.6, { fontSize: 22 });
  txt(s, bullets(m[3]), x + 0.3, y + 1.55, w - 0.55, 2.3, { fontSize: 15, paraSpaceAfter: 8 });
});
card(s, X, 5.98, W, 0.8, { fill: CORAL, r: 0.06 });
txt(s, "Ten sam obszar bywa łatwy albo niemożliwy — decyduje zadanie i dane, nie nazwa technologii.", X + 0.3, 5.98, W - 0.6, 0.8, { color: WHITE, fontSize: 17, valign: "middle" });
s.addNotes("Kiedy projekt AI to R&D: nie wiadomo, czy zadziała; powstaje coś nowego, a nie konfiguracja gotowego narzędzia; pracujemy metodą hipoteza → eksperyment → wnioski; wynikiem jest wiedza i prototyp. Projekty R&D można współfinansować (NCBR, PARP, fundusze UE). Wynik negatywny też dokumentujemy — uczymy się szybciej.");

// 6–14. Obszary 1–9
area("Obszar 1 z 9", "1. Wizja komputerowa (Computer Vision)",
  [["Wykrywanie obiektów, klasyfikacja zdjęć, OCR", "Gotowe modele (np. YOLO) i dobre biblioteki."],
   ["Rozróżnianie podobnych wad w trudnych warunkach", "Potrzeba wielu własnych zdjęć i douczenia modelu."],
   ["Zrozumienie przyczyny: dlaczego coś się dzieje", "AI widzi wzorce pikseli, nie rozumie kontekstu."]],
  ["Odczyt stanu wodomierza ze zdjęcia (OCR)", "Pęknięcia, osady i korzenie na nagraniach CCTV kanałów — trudne, potrzeba tysięcy oznaczonych klatek", "Zdjęcie nie powie, dlaczego rura pękła"],
  "CNN, YOLO, Faster R-CNN, Vision Transformers (ViT)", 6, "bardzo dojrzała technologia",
  "Najbardziej dojrzały obszar. W WiK: inspekcje CCTV kanalizacji to gotowy przypadek — firmy sprzedają już takie systemy. Pytanie do sali: ile godzin nagrań CCTV ogląda dziś człowiek?");
area("Obszar 2 z 9", "2. Przetwarzanie języka (NLP)",
  [["Klasyfikacja tekstu, analiza nastroju, słowa kluczowe", "Gotowe modele językowe (BERT, GPT)."],
   ["Wyciąganie danych z długich tekstów, kontekst rozmowy", "Trzeba dopasować model do języka i branży."],
   ["Prawdziwe rozumienie intencji, ironii i emocji", "Modele liczą statystykę słów, nie znaczenie."]],
  ["Przydział maili: awaria, rachunek, przyłącze", "Dane z protokołów awarii i umów do tabeli — trudne", "„Świetnie, że znowu nie ma wody!” — model może to uznać za pochwałę"],
  "Transformers (BERT, GPT, T5), LSTM, CRF", 5, "dojrzała, ale szybko się rozwija",
  "Przykład z ironią pochodzi z bankowości („Świetnie, że znowu zablokowaliście mi kartę!”) — u nas brzmi tak samo. Wniosek: analizę nastroju reklamacji trzeba sprawdzać na próbce.");
area("Obszar 3 z 9", "3. AI generatywna (Generative AI)",
  [["Proste teksty, grafiki, streszczenia", "Gotowe narzędzia i API: Copilot, Claude, Gemini, ChatGPT."],
   ["Spójność faktów, stylu i kontekstu", "Trzeba pilnować halucynacji: dobre polecenia, dokumenty źródłowe."],
   ["Pełna prawda i zrozumienie intencji użytkownika", "Model nie zna realnego świata — człowiek sprawdza wynik."]],
  ["Szkice odpowiedzi na reklamacje i komunikatów o przerwach", "Odpowiedzi zgodne z taryfą i regulaminem — tylko z dokumentami źródłowymi", "Pismo do klienta zawsze zatwierdza pracownik"],
  "Transformers (GPT, Claude, Gemini), modele dyfuzyjne, VAE, GAN", 4, "szybko dojrzewa, jakość nierówna",
  "Najmłodszy obszar, ale najszybciej trafia do firm — to te narzędzia z Dnia 1. Łatwe: tekst do poprawy przez człowieka. Trudne: tekst, który ma być w 100% zgodny z regulaminem. Po południu (blok D) porównujemy Copilota i Claude właśnie na takich zadaniach.");
area("Obszar 4 z 9", "4. Analityka predykcyjna i prognozy",
  [["Prognozy zużycia, popytu, sprzedaży, odejść klientów", "Standardowe modele ML, łatwe do wdrożenia w Excelu lub BI."],
   ["Prognozy przy silnej sezonowości lub zmiennych danych", "Potrzeba dobrej historii; duża zmienność = niska trafność."],
   ["Skutki zdarzeń losowych: pandemia, wojna, powódź", "AI nie przewidzi „czarnych łabędzi”."]],
  ["Prognoza zapotrzebowania na wodę (pogoda, dzień tygodnia, święta)", "Predykcja awarii rur: wiek, materiał, grunt, historia", "Powodzi takiej jak w 1997 r. model nie przewidzi"],
  "regresja, XGBoost, ARIMA, Prophet, LSTM, Random Forest", 6, "najbardziej dojrzała dziedzina AI w biznesie",
  "Najbardziej dojrzała i najbliższa WiK. W Dniu 1 robiliśmy prognozę kosztów 8 działów — to jest właśnie ten obszar. Predykcja awarii rur wymaga dobrej historii awarii powiązanej z GIS — często to dane są problemem, nie model.");
area("Obszar 5 z 9", "5. Systemy rekomendacyjne",
  [["„Osoby podobne do Ciebie wybrały…”", "Wystarczy historia wyborów lub ocen."],
   ["Personalizacja na żywo, brak danych na start", "Potrzeba wielu użytkowników i danych o zachowaniu."],
   ["Zrozumienie motywacji i emocji użytkownika", "System nie wie, dlaczego ktoś coś wybiera."]],
  ["Mało zastosowań — WiK nie sprzedaje tysięcy produktów", "Podpowiedź procedury lub artykułu z bazy wiedzy dla pracownika BOK", "Podobne awarie z przeszłości dla dyspozytora"],
  "filtrowanie kolaboracyjne, faktoryzacja macierzy, deep learning, RL", 5, "szeroko stosowana, dojrzała",
  "Uczciwie: to obszar handlu (Netflix, Spotify, sklepy). W WiK sens ma tylko jako „podobne przypadki” dla pracownika — i to raczej w ramach asystenta GenAI niż osobnego systemu.");
area("Obszar 6 z 9", "6. Analiza mowy i dźwięku",
  [["Rozpoznawanie mowy, transkrypcje, czytanie na głos", "Gotowe API: Whisper, Google, Azure."],
   ["Emocje i kontekst rozmowy, kilka języków", "Potrzeba nagrań; hałas w tle obniża jakość."],
   ["Sarkazm, ironia i intencja z tonu głosu", "Brak prawdziwego rozumienia emocji."]],
  ["Notatki ze spotkań i transkrypcje zgłoszeń telefonicznych", "Zgłoszenie z ulicy, w hałasie, od zdenerwowanej osoby — trudne", "Nasłuch wycieków z czujników akustycznych to też analiza dźwięku"],
  "RNN, CNN, Transformers (Whisper, Wav2Vec), HMM", 4, "rozwinięta, słabsza dla języków innych niż angielski",
  "Transkrypcja po polsku działa dziś dobrze (Teams, Copilot). Nagrywanie rozmów z klientami wymaga informacji dla klienta i podstawy prawnej (RODO). Akustyczne wykrywanie wycieków to łączenie obszaru 6 i 7.");
area("Obszar 7 z 9", "7. Wykrywanie anomalii",
  [["Błędy w danych, nadużycia, awarie sprzętu", "Działa, gdy wiadomo, jak wygląda „normalnie”."],
   ["Anomalie w bardzo zmiennych systemach", "Potrzeba modeli, które uczą się kontekstu."],
   ["Anomalie w zupełnie nowej sytuacji bez danych", "Bez definicji normy nie ma punktu odniesienia."]],
  ["Podejrzane odczyty: cofnięty licznik, skoki, same szacunki", "Wycieki z nocnego przepływu minimalnego w strefach", "Upał, święta, nowe osiedle zmieniają „normę” — trudne"],
  "Isolation Forest, autoenkodery, One-Class SVM, karty kontrolne", 5, "stabilna, powszechnie stosowana",
  "Drugi po prognozach obszar o dużej wartości dla WiK. Nocny przepływ minimalny to klasyczna metoda — AI pomaga ustalić normę dla każdej strefy osobno. Ćwiczenie z Dnia 1 (10 odczytów z 8 błędami) to ręczna wersja tego zadania.");
area("Obszar 8 z 9", "8. Optymalizacja i systemy decyzyjne",
  [["Trasy, harmonogramy, przydział zasobów", "Klasyczne metody, znane od dekad."],
   ["Zmienne warunki, kilka sprzecznych celów", "Często nie ma jednego najlepszego rozwiązania."],
   ["Decyzje w chaosie lub bez danych", "Model traci sens przy nieprzewidywalnych zmianach."]],
  ["Trasy ekip pogotowia i inkasentów, grafiki dyżurów", "Praca pomp pod taryfę energii przy zachowaniu ciśnienia — trudne", "Zarządzanie kryzysowe w czasie powodzi zostaje przy ludziach"],
  "programowanie liniowe, algorytmy genetyczne, RL, solvery ograniczeń", 5, "stosowana w logistyce, finansach, produkcji",
  "Harmonogram pomp to typowy problem z kilkoma sprzecznymi celami: koszt energii, ciśnienie w sieci, poziom w zbiornikach, jakość wody. Tu AI podpowiada, a decyzję podejmuje dyspozytor.");
area("Obszar 9 z 9", "9. Uczenie ze wzmocnieniem",
  [["Gry, symulacje, środowiska testowe", "Dobre do nauki i eksperymentów."],
   ["Ceny, zasoby, procesy w czasie rzeczywistym", "Potrzeba symulatora i długiego treningu."],
   ["Uczenie bez możliwości bezpiecznego eksperymentu", "W realnym świecie próby i błędy kosztują."]],
  ["Uczenie sterowania na cyfrowym modelu sieci — projekt R&D", "Na prawdziwej sieci nie wolno uczyć się metodą prób i błędów", "Wniosek: w WiK nie teraz"],
  "Q-learning, DQN, PPO, AlphaZero, multi-agent RL", 3, "zaawansowana, trudna w praktyce biznesowej",
  "RL uczy się na błędach — a błąd w dostawie wody to przerwa dla mieszkańców. Jeśli kiedykolwiek, to tylko na symulatorze sieci (cyfrowy bliźniak) i jako projekt badawczy z uczelnią.");

// 15. Agenci AI
area("Poza listą", "Dodatkowo: agenci AI",
  [["Asystenci wyszukiwania, agenci FAQ, agenci raportów", "Gotowe modele i integracje mocno obniżają próg wejścia."],
   ["Kilku agentów naraz, długie planowanie, pamięć", "Halucynacje i niestabilne zachowanie w czasie."],
   ["Pełna autonomia w krytycznych decyzjach bez człowieka", "Brak gwarancji poprawności i możliwości audytu."]],
  ["Agent awaryjny z Dnia 1: zbiera dane i pisze komunikat", "Agent z pamięcią całej historii dyspozytorni — trudne", "Agent sam zamyka zasuwy bez dyspozytora — nie"],
  "LLM (GPT, Claude, Gemini, LLaMA), ReAct, LangGraph, narzędzia + pamięć (RAG)", 4, "szybko się rozwija, jeszcze niestabilna",
  "Agenci łączą obszary 2, 3 i 8: rozumieją tekst, piszą i wykonują kroki w systemach. Granica dla WiK: agent może przygotować działanie, ale w sprawach bezpieczeństwa dostaw zatwierdza człowiek — to wymóg nadzoru człowieka z AI Act (blok C).");

// 16. Macierz wartość × wykonalność
pres.addSection({ title: "Ocena pomysłu" });
s = content("Priorytety", "Wartość biznesowa × wykonalność techniczna", "Ocena pomysłu");
const LBW = 1.55, QW = (W - LBW - 0.2) / 2, QX1 = X + LBW + 0.1, QX2 = QX1 + QW + 0.1;
txt(s, "Wysoka wykonalność techniczna", QX1, 1.65, QW, 0.4, { fontFace: HEAD, fontSize: 14, align: "center", valign: "middle" });
txt(s, "Niska wykonalność techniczna", QX2, 1.65, QW, 0.4, { fontFace: HEAD, fontSize: 14, align: "center", valign: "middle" });
txt(s, "Wysoka wartość", X, 2.15, LBW, 2.0, { fontFace: HEAD, fontSize: 15, valign: "middle" });
txt(s, "Niska wartość", X, 4.3, LBW, 2.0, { fontFace: HEAD, fontSize: 15, valign: "middle" });
[[QX1, 2.15, CORAL, WHITE, "Priorytet — realizuj", "Szybkie korzyści, mierzalny wpływ, dojrzała technologia.", "WiK: prognoza zapotrzebowania na wodę"],
 [QX2, 2.15, PINK, INK, "Rozważ R&D lub partnera", "Duży potencjał, ale wymaga eksperymentów albo dostawcy.", "WiK: predykcja awarii rur w całej sieci"],
 [QX1, 4.3, WHITE, INK, "Ćwiczenie lub PoC", "Do nauki i testów, bez dużych nakładów.", "WiK: przydział maili do działów"],
 [QX2, 4.3, WHITE, INK, "Odrzuć albo przeformułuj", "Niski zwrot i trudne wdrożenie — szkoda zasobów.", "WiK: autonomiczny agent sterujący siecią"]].forEach((q) => {
  card(s, q[0], q[1], QW, 2.0, { fill: q[2] });
  head(s, q[4], q[0] + 0.3, q[1] + 0.22, QW - 0.6, { color: q[3], fontSize: 19 });
  txt(s, q[5], q[0] + 0.3, q[1] + 0.75, QW - 0.6, 0.6, { color: q[3], fontSize: 15 });
  txt(s, q[6], q[0] + 0.3, q[1] + 1.42, QW - 0.6, 0.4, { color: q[3] === WHITE ? WHITE : DARK, fontSize: 15, bold: true });
});
txt(s, "To punkt wyjścia do mapy drogowej AI: szybkie korzyści wdrażamy od razu, trudne planujemy, nieopłacalne odrzucamy.", X, 6.48, W, 0.4, { fontSize: 15, color: MUTED });
s.addNotes("Trzy pytania przed oceną: czy mamy dane? czy mamy ludzi i kompetencje? jak szybko zobaczymy efekt? Kryteria: koszt, ryzyko, wartość. Macierz daje szybki podział, ale jest zgrubna — dokładniej oceniamy metodą TELOS (następne slajdy).");

// 17. TELOS — przegląd
pres.addSection({ title: "TELOS" });
s = content("TELOS", "TELOS — 5 pytań, zanim wydamy pieniądze", "TELOS");
const TELOS = [
  ["T", "Techniczna", "Technical", "Czy mamy technologię, dane, infrastrukturę i ludzi, żeby to zrobić?"],
  ["E", "Ekonomiczna", "Economic", "Czy to się opłaca? Koszty kontra korzyści, zwrot inwestycji."],
  ["L", "Prawna", "Legal", "Czy to zgodne z prawem: AI Act, RODO, licencje, przepisy branżowe?"],
  ["O", "Operacyjna", "Operational", "Czy firma to wdroży i utrzyma? Czy ludzie będą chcieli i umieli z tego korzystać?"],
  ["S", "Harmonogram", "Schedule", "Czy zdążymy w rozsądnym czasie przy naszych zasobach i innych projektach?"],
];
TELOS.forEach((t, i) => {
  const w = (W - 4 * 0.18) / 5, x = X + i * (w + 0.18), y = 1.72, h = 4.15;
  card(s, x, y, w, h, { fill: i % 2 ? WHITE : PINK });
  circleNum(s, t[0], x + 0.25, y + 0.28, 0.8, CORAL, WHITE, 30);
  head(s, t[1], x + 0.25, y + 1.3, w - 0.45, { fontSize: 16 });
  txt(s, t[2] + " feasibility", x + 0.25, y + 1.72, w - 0.45, 0.3, { fontSize: 11.5, color: MUTED });
  txt(s, t[3], x + 0.25, y + 2.15, w - 0.45, 1.9, { fontSize: 15 });
});
card(s, X, 6.05, W, 0.72, { fill: CORAL, r: 0.06 });
txt(s, "Każdą literę oceniamy w skali 0–5 i dopisujemy jedno zdanie uzasadnienia. Wynik: średnia i najsłabsze ogniwo.", X + 0.3, 6.05, W - 0.6, 0.72, { color: WHITE, fontSize: 16, valign: "middle" });
footnote(s, SRC);
s.addNotes("TELOS to klasyczna analiza wykonalności (feasibility study) zastosowana do projektów AI. Nazwa = pierwsze litery 5 wymiarów. Siła metody: zmusza do spojrzenia nie tylko na technologię — większość projektów AI upada na E, L lub O, nie na T. Jutro w Dniu 3 oceniamy w ten sposób własne pomysły WiK.");

// 18–22. Litery TELOS
const LETTERS = [
  { l: "T", name: "Techniczna", en: "Technical feasibility", q: "Czy projekt jest możliwy technicznie w naszej organizacji?",
    f: ["dostępność technologii: modele AI, infrastruktura IT, API, integracje", "kompetencje zespołu: mamy ludzi czy kupujemy usługę?", "jakość i ilość danych — czy są i czy są przygotowane", "ryzyka techniczne: bezpieczeństwo, zgodność z obecnymi systemami", "skalowalność i wydajność"],
    who: "IT, architekt systemów, Data Science", wik: "Czy dane z bilingu, GIS i historii awarii są dostępne i czyste? Czy da się to zrobić bez dotykania systemów sterowania (SCADA)?",
    sc: "1 = brak danych lub technologii  ·  5 = gotowe narzędzie, dane są na miejscu" },
  { l: "E", name: "Ekonomiczna", en: "Economic feasibility", q: "Czy projekt ma sens finansowy?",
    f: ["koszty wdrożenia: licencje, sprzęt, integracje, szkolenia, obsługa prawna", "oszczędności albo przychody, które przyniesie", "zwrot z inwestycji (ROI) i okres zwrotu", "koszt zaniechania: co tracimy, jeśli tego nie zrobimy", "budżet dostępny w organizacji"],
    who: "finanse, controlling, właściciel procesu", wik: "Ile godzin pracy oszczędzamy miesięcznie i ile to złotych? Czy koszt mieści się w planie na 2027 r.? Ile kosztują straty wody, jeśli nic nie zrobimy?",
    sc: "1 = koszty wyraźnie większe niż korzyści  ·  5 = zwrot w mniej niż rok" },
  { l: "L", name: "Prawna", en: "Legal feasibility", q: "Czy projekt jest zgodny z regulacjami i prawem?",
    f: ["przepisy branżowe i AI Act, RODO", "prawa autorskie, licencje na oprogramowanie i dane", "wymogi etyczne i compliance", "ryzyka prawne: kto odpowiada za błąd AI", "potrzebne zgody, np. regulatora"],
    who: "prawnik, compliance, inspektor ochrony danych", wik: "Czy system wpływa na bezpieczeństwo dostaw wody (wysokie ryzyko w AI Act)? Czy przetwarza dane klientów? Czy dotyczy go ustawa o krajowym systemie cyberbezpieczeństwa?",
    sc: "1 = zakazane albo nie do obrony  ·  5 = brak barier prawnych" },
  { l: "O", name: "Operacyjna", en: "Operational feasibility", q: "Czy organizacja potrafi to wdrożyć i utrzymać?",
    f: ["dopasowanie do procesów w firmie", "gotowość i kultura: czy ludzie przyjmą zmianę", "szkolenia i faktyczne używanie przez pracowników", "utrzymanie: wsparcie, monitoring, nadzór nad AI", "współpraca działów: IT, HR, compliance"],
    who: "kierownik działu, HR, zarządzanie zmianą", wik: "Kto w dziale będzie z tego korzystał na co dzień? Kto sprawdza jakość wyników i kto reaguje, gdy AI się pomyli?",
    sc: "1 = nikt nie chce albo nie umie korzystać  ·  5 = proces gotowy, ludzie czekają" },
  { l: "S", name: "Harmonogram", en: "Schedule feasibility", q: "Czy projekt da się zrealizować w czasie?",
    f: ["realny harmonogram: analiza, PoC, wdrożenie", "zależności od innych projektów i kolejka w IT", "dostępność ludzi w danym czasie", "presja przepisów: terminy wejścia w życie", "ryzyko opóźnień i jego koszt"],
    who: "kierownik projektu, PMO", wik: "Czy zdążymy przed sezonem letnim? Czy IT nie jest zajęte innym dużym wdrożeniem? Jakie terminy AI Act nas obowiązują?",
    sc: "1 = terminy nierealne  ·  5 = PoC w 2–3 miesiące, ludzie dostępni" },
];
LETTERS.forEach((L, i) => {
  s = content("TELOS · " + L.l, L.l + " — " + L.name, "TELOS");
  card(s, X, 1.72, 2.5, 2.5, { fill: CORAL, r: 0.2 });
  txt(s, L.l, X, 1.72, 2.5, 2.5, { fontFace: HEAD, fontSize: 120, color: WHITE, align: "center", valign: "middle" });
  head(s, L.name, X, 4.4, 2.5, { fontSize: 20 });
  txt(s, L.en, X, 4.82, 2.5, 0.35, { fontSize: 13, color: MUTED });
  const MX = X + 2.85, MW = 5.25;
  head(s, L.q, MX, 1.72, W - 2.85, { fontSize: 21, h: 0.5 });
  card(s, MX, 2.42, MW, 3.7, { fill: WHITE });
  txt(s, "Co sprawdzamy", MX + 0.3, 2.62, MW - 0.6, 0.35, { fontFace: HEAD, fontSize: 15, color: DARK });
  txt(s, bullets(L.f), MX + 0.3, 3.05, MW - 0.55, 2.95, { fontSize: 15, paraSpaceAfter: 7 });
  const RX = MX + MW + 0.22, RW = X + W - RX;
  card(s, RX, 2.42, RW, 1.2);
  txt(s, "Kto ocenia", RX + 0.3, 2.58, RW - 0.6, 0.3, { fontFace: HEAD, fontSize: 14, color: DARK });
  txt(s, L.who, RX + 0.3, 2.92, RW - 0.6, 0.6, { fontSize: 15 });
  card(s, RX, 3.77, RW, 2.35, { fill: CORAL });
  txt(s, "Pytamy w WiK", RX + 0.3, 3.95, RW - 0.6, 0.3, { fontFace: HEAD, fontSize: 14, color: WHITE });
  txt(s, L.wik, RX + 0.3, 4.3, RW - 0.55, 1.75, { fontSize: 14.5, color: WHITE });
  txt(s, [{ text: "Skala: ", options: { bold: true, color: INK } }, { text: L.sc, options: { color: MUTED } }], X, 6.4, W, 0.35, { fontSize: 14 });
  s.addNotes(["T: Najczęstszy błąd — ocena T bez sprawdzenia danych. Model jest zwykle dostępny; dane rzadko są gotowe.",
    "E: Liczymy też koszty ukryte z bloku B (integracje, szkolenia, utrzymanie). Koszt zaniechania: np. straty wody, nadgodziny BOK.",
    "L: W WiK ta litera waży najwięcej. Dostawy wody to infrastruktura krytyczna: system AI będący elementem bezpieczeństwa = wysokie ryzyko w AI Act (szczegóły w bloku C, 9:30). Dochodzą RODO i cyberbezpieczeństwo (KSC/NIS2).",
    "O: Tu upada najwięcej projektów — narzędzie działa, ale nikt z niego nie korzysta albo nikt nie pilnuje jakości. Potrzebny właściciel w dziale.",
    "S: Realny plan dla pierwszego projektu AI: PoC 2–3 miesiące, pilotaż ok. 6 miesięcy. Uwaga na kolejki w IT i terminy przepisów."][i]);
});

// 23. Skala i wynik
s = content("TELOS · wynik", "Jak liczymy wynik TELOS", "TELOS");
card(s, X, 1.72, W, 1.1, { fill: WHITE });
txt(s, [
  { text: "TELOS  =  ( T + E + L + O + S )  /  5", options: { fontFace: HEAD, fontSize: 30, color: INK } },
], X, 1.72, W, 1.1, { align: "center", valign: "middle" });
const BANDS = [["0,0–1,0", "Niewykonalny", "czerwona flaga", DARK], ["1,1–2,0", "Mało wykonalny", "", CORAL],
  ["2,1–3,0", "Umiarkowanie", "wykonalny", "D9A79F"], ["3,1–4,0", "Wykonalny", "", "8FB394"], ["4,1–5,0", "Bardzo", "wykonalny", GREEN]];
BANDS.forEach((b, i) => {
  const w = (W - 4 * 0.08) / 5, x = X + i * (w + 0.08);
  s.addShape(pres.shapes.RECTANGLE, { x, y: 3.1, w, h: 0.85, fill: { color: b[3] }, line: { color: b[3] }, objectName: "Przedział" });
  txt(s, b[0], x, 3.1, w, 0.85, { fontFace: HEAD, fontSize: 20, color: i === 2 ? INK : WHITE, align: "center", valign: "middle" });
  txt(s, [{ text: b[1], options: { breakLine: !!b[2] } }].concat(b[2] ? [{ text: b[2] }] : []), x, 4.05, w, 0.65, { fontSize: 15, align: "center", fontFace: HEAD, paraSpaceAfter: 0 });
});
[["Wagi", "Ustalcie przed oceną, czy któraś litera liczy się bardziej. W WiK: L (infrastruktura krytyczna)."],
 ["Najsłabsze ogniwo", "Jedna ocena ≤ 1,0 to czerwona flaga — nawet przy dobrej średniej."],
 ["Ułamki", "4,2 zamiast 4 pozwala odróżnić podobne projekty. Nie zawsze ma sens."]].forEach((c, i) => {
  const w = 3.83, x = X + i * (w + 0.2);
  card(s, x, 4.95, w, 1.75, i === 1 ? { fill: CORAL } : {});
  head(s, c[0], x + 0.3, 5.12, w - 0.6, { fontSize: 17, color: i === 1 ? WHITE : INK });
  txt(s, c[1], x + 0.3, 5.55, w - 0.6, 1.1, { fontSize: 14, color: i === 1 ? WHITE : INK });
});
footnote(s, SRC);
s.addNotes("Skala z wykładu M. Wiącek. Zasada „najsłabszego ogniwa” to praktyczne uzupełnienie: projekt z L = 0,5 nie stanie się wykonalny dzięki świetnej ekonomii. Wagi: np. w banku Legal, w projekcie badawczym Technical; w WiK proponuję podwójną wagę L dla systemów związanych z siecią.");

// 24. Jak przeprowadzić ocenę
s = content("TELOS · w praktyce", "Jak przeprowadzić ocenę TELOS w WiK", "TELOS");
[["Dobierz oceniających", "T — IT, E — finanse, L — prawnik, O — kierownik działu, S — kierownik projektu."],
 ["Oceniajcie niezależnie", "2–3 zespoły oceniają osobno, potem średnia. Jedna grupa nie zdominuje wyniku."],
 ["Ustalcie skalę", "Przed oceną: co znaczy „3”, a co „4”? Np. 3 = możliwe, ale z ryzykiem."],
 ["Uzasadniajcie", "Do każdej liczby 1–2 zdania: „brak historii awarii w GIS”, „potrzebna integracja z ERP”."],
 ["Pokażcie wyniki", "Oceny i uzasadnienia dostępne dla całego zespołu — to buduje zaufanie do decyzji."],
 ["Oceńcie ponownie", "Po pilotażu lub MVP: czy wykonalność się poprawiła, np. po uporządkowaniu danych?"]].forEach((c, i) => {
  const col = i % 3, row = Math.floor(i / 3), w = 3.83, h = 2.3, x = X + col * (w + 0.2), y = 1.72 + row * (h + 0.2);
  card(s, x, y, w, h, row === 1 ? { fill: WHITE } : {});
  circleNum(s, i + 1, x + 0.28, y + 0.28, 0.5, CORAL, WHITE, 16);
  head(s, c[0], x + 0.95, y + 0.3, w - 1.15, { fontSize: 18, h: 0.45, valign: "middle" });
  txt(s, c[1], x + 0.28, y + 0.98, w - 0.55, 1.25, { fontSize: 15 });
});
s.addNotes("Najważniejsze dla zarządu: TELOS nie jest arkuszem dla jednej osoby. Ocena prawna bez prawnika albo operacyjna bez kierownika działu jest zgadywaniem. Kalibracja skali przed oceną zajmuje 5 minut i oszczędza godzinę sporów.");

// 25–26. Przykłady
function example(tag, title, scores, avg, verdict, good, lesson, notes) {
  s = content(tag, title, "TELOS");
  const LW = 8.15;
  scores.forEach((r, i) => {
    const y = 1.72 + i * 0.93;
    card(s, X, y, LW, 0.82, { fill: WHITE });
    circleNum(s, r[0], X + 0.18, y + 0.16, 0.5, r[1] <= 1 ? DARK : CORAL, WHITE, 17);
    txt(s, r[2], X + 0.85, y + 0.06, 4.45, 0.7, { fontSize: 13.5, valign: "middle" });
    const bx = X + 5.45, bw = 1.9;
    s.addShape(pres.shapes.RECTANGLE, { x: bx, y: y + 0.31, w: bw, h: 0.2, fill: { color: BG }, line: { color: EDGE, width: 0.5 }, objectName: "Skala" });
    s.addShape(pres.shapes.RECTANGLE, { x: bx, y: y + 0.31, w: bw * r[1] / 5, h: 0.2, fill: { color: r[1] <= 1 ? DARK : r[1] < 3 ? CORAL : GREEN }, line: { type: "none" }, objectName: "Ocena" });
    txt(s, r[1].toFixed(1).replace(".", ","), bx + bw + 0.1, y + 0.06, 0.6, 0.7, { fontFace: HEAD, fontSize: 17, valign: "middle", align: "right", color: r[1] <= 1 ? DARK : INK });
  });
  const RX = X + LW + 0.22, RW = W - LW - 0.22;
  card(s, RX, 1.72, RW, 2.35, { fill: good ? GREEN : DARK });
  txt(s, "Wynik TELOS", RX + 0.3, 1.9, RW - 0.6, 0.3, { fontSize: 14, color: WHITE });
  txt(s, avg, RX + 0.3, 2.2, RW - 0.6, 1.0, { fontFace: HEAD, fontSize: 54, color: WHITE });
  txt(s, verdict, RX + 0.3, 3.25, RW - 0.6, 0.7, { fontFace: HEAD, fontSize: 17, color: WHITE });
  card(s, RX, 4.22, RW, 2.3);
  txt(s, good ? "Co dalej" : "Przeformułuj", RX + 0.3, 4.4, RW - 0.6, 0.3, { fontFace: HEAD, fontSize: 15, color: DARK });
  txt(s, lesson, RX + 0.3, 4.75, RW - 0.55, 1.7, { fontSize: 14 });
  txt(s, "Oceny przykładowe — do dyskusji, nie z analizy WiK.", X, 6.55, W, 0.3, { fontSize: 11, color: MUTED });
  s.addNotes(notes);
}
example("Przykład 1", "Asystent AI do odpowiedzi na reklamacje",
  [["T", 4.2, "Copilot lub Claude dostępne; regulamin, taryfa i wzory pism są w dokumentach"],
   ["E", 3.8, "Krótszy czas odpowiedzi w BOK; koszt: licencje dla ok. 10 osób"],
   ["L", 3.6, "Dane klientów (RODO); każdą odpowiedź zatwierdza pracownik"],
   ["O", 3.9, "BOK jest przeciążony i chce zmiany; potrzebne szkolenie i wzory"],
   ["S", 4.3, "Pilotaż w 2–3 miesiące, bez integracji z systemami"]],
  "3,96", "Wykonalny — kandydat na pierwszy pilotaż", true,
  "Pilotaż w BOK na 2–3 miesiące. Mierzymy czas odpowiedzi i liczbę poprawek. Po pilotażu oceniamy TELOS ponownie.",
  "Suma 19,8 / 5 = 3,96. Odpowiednik przykładu z wykładu (chatbot w banku, 3,86). Najsłabsza litera: L — dlatego zasada, że człowiek zatwierdza każdą odpowiedź, i umowa powierzenia danych z dostawcą.");
example("Przykład 2", "Agent AI, który sam steruje pompami i zasuwami",
  [["T", 2.4, "Wymaga danych SCADA, symulatora sieci i integracji ze sterowaniem"],
   ["E", 3.2, "Realna oszczędność energii, ale wysoki koszt integracji i testów"],
   ["L", 0.8, "Element bezpieczeństwa infrastruktury krytycznej: wysokie ryzyko w AI Act, KSC"],
   ["O", 1.5, "Dyspozytorzy muszą zachować kontrolę; brak procedur nadzoru nad AI"],
   ["S", 1.4, "Długie analizy ryzyka, testy, ocena zgodności — wiele miesięcy"]],
  "1,86", "Mało wykonalny i czerwona flaga przy L", false,
  "AI proponuje harmonogram pomp, dyspozytor zatwierdza. Poprawia się L, O i S — a oszczędność energii zostaje.",
  "Suma 9,3 / 5 = 1,86. Odpowiednik przykładu z wykładu (scoring kredytowy z mediów społecznościowych, 1,98, czerwona flaga przy Legal 0,5). Lekcja: zła ocena nie zabija pomysłu — zmusza do jego przeformułowania. Tak jak w przykładzie z siecią aptek: najpierw rekomendacja + decyzja człowieka, automatyzacja dopiero gdy rekomendacje są trafne.");

// 27. Ćwiczenie
s = content("Ćwiczenie · 5 min", "Oceńcie jeden pomysł metodą TELOS", "TELOS");
[["A", "Wykrywanie podejrzanych odczytów wodomierzy", "cofnięty licznik, skoki zużycia, wiele szacunków z rzędu"],
 ["B", "Predykcja awarii rur", "wiek, materiał, grunt i historia awarii z GIS"],
 ["C", "Czat na stronie WiK z przekazaniem do człowieka", "pytania o rachunki, przerwy w dostawie, przyłącza"]].forEach((p, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.72, h = 2.35;
  card(s, x, y, w, h, { fill: i === 1 ? WHITE : PINK });
  circleNum(s, p[0], x + 0.28, y + 0.28, 0.55, CORAL, WHITE, 18);
  head(s, p[1], x + 0.28, y + 0.98, w - 0.55, { fontSize: 17, h: 0.65 });
  txt(s, p[2], x + 0.28, y + 1.65, w - 0.55, 0.6, { fontSize: 13.5, color: MUTED });
});
card(s, X, 4.3, W, 2.05, { fill: CORAL });
head(s, "Jak pracujemy", X + 0.35, 4.48, 5, { color: WHITE, fontSize: 19 });
txt(s, bullets(["Grupy 3–4 osoby, każda grupa wybiera jeden pomysł.", "Każda litera T, E, L, O, S: ocena 0–5 i jedno zdanie uzasadnienia.", "Policzcie średnią i wskażcie najsłabszą literę. Co trzeba zmienić, żeby ją podnieść?"]),
  X + 0.35, 4.98, W - 0.7, 1.6, { color: WHITE, fontSize: 16, paraSpaceAfter: 8 });
s.addNotes("Jeśli brakuje czasu — przenieść do Dnia 3 jako rozgrzewkę przed burzą mózgów. Orientacyjne oceny (do dyskusji): A ok. 3,8–4,2 (dane z bilingu są, technologia dojrzała; L: dane klientów — RODO; najsłabsze O: kto wyjaśnia z klientem?). B ok. 2,8–3,3 (najsłabsze T: historia awarii rzadko jest pełna i powiązana z GIS; często R&D lub partner). C ok. 3,0–3,6 (najsłabsze L i O: odpowiedzi muszą być zgodne z regulaminem, potrzebna droga do człowieka i informacja, że rozmawia się z AI — obowiązek przejrzystości z AI Act).");

// 28. Zapamiętaj
pres.addSection({ title: "Podsumowanie" });
s = pres.addSlide({ masterName: "KORAL", sectionTitle: "Podsumowanie" });
s.addText("Zapamiętaj", { placeholder: "title" });
["AI to 9 obszarów zadań. Pytamy o konkretne zadanie i dane, nie o „AI w ogóle”.",
 "W każdym obszarze są rzeczy łatwe (wdrażamy), trudne (eksperyment R&D) i niemal niemożliwe (nie obiecujemy).",
 "TELOS: 5 ocen od 0 do 5 z uzasadnieniem. Jedna ocena ≤ 1 to czerwona flaga — przeformułuj pomysł."].forEach((t, i) => {
  const y = 2.08 + i * 1.39;
  circleNum(s, i + 1, X, y, 0.62, WHITE, CORAL);
  txt(s, t, X + 1.0, y - 0.1, 10.8, 0.82, { color: WHITE, fontSize: 19, valign: "middle" });
});
s.addNotes("Przejście do bloku B (koszty): litera E w TELOS — ile to naprawdę kosztuje.");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
