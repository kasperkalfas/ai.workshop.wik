// Generator: Dzień 2, prezentacja C — „Prezentacja z AI: Gamma, Gemini i Claude Code” (styl Dnia 1).
// Instrukcja krok po kroku do zadania: ta sama prezentacja dla zarządu w trzech narzędziach.
// Dane do zadania: day-1/blok-E-pokaz-systemow-ai/materialy (notatka_dyspozytora.txt, awarie_2026.csv).
// Uruchomienie: NODE_PATH=<gen>/node_modules node build-C-prezentacje-z-ai.js [plik.pptx]
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "..", "day-2-wik-C-prezentacje-z-ai.pptx");

const BG = "FBF3ED", INK = "181818", CORAL = "F66A53", PINK = "FCD5CF",
  EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF", DARK = "B8483A", GREEN = "4E7D57", AMBER = "B9801A";
const HEAD = "Geologica SemiBold", BODY = "Karla", MONO = "Consolas";
const THEME = {
  name: "WiK Dzien 1", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG, accent1: CORAL, accent2: PINK, accent3: EDGE,
    accent4: DARK, accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: DARK },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
pres.title = "Prezentacja z AI: Gamma, Gemini i Claude Code";
const X = 0.72, W = 11.89;

pres.defineSlideMaster({
  title: "TYTUL", background: { color: BG },
  objects: [
    { rect: { x: 7.1, y: 0, w: 6.233, h: 7.5, fill: { color: CORAL } } },
    { placeholder: { options: { name: "title", type: "title", x: X, y: 2.3, w: 6.0, h: 1.9, fontFace: HEAD, fontSize: 40, color: INK, valign: "bottom", align: "left", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "TRESC", background: { color: BG },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});
pres.defineSlideMaster({
  title: "KORAL", background: { color: CORAL },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.8, w: W, h: 0.9, fontFace: HEAD, fontSize: 40, color: WHITE, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});

let SEC = "Wstęp";
function content(tag, title) {
  const s = pres.addSlide({ masterName: "TRESC", sectionTitle: SEC });
  const tw = 0.24 + tag.length * 0.082;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X, y: 0.53, w: tw, h: 0.27, fill: { color: PINK }, line: { color: PINK }, rectRadius: 0.06, objectName: "Etykieta" });
  s.addText(tag.toUpperCase(), { x: X, y: 0.53, w: tw, h: 0.27, fontFace: BODY, fontSize: 9, color: INK, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(title, { placeholder: "title" });
  return s;
}
function card(s, x, y, w, h, o = {}) {
  const fill = o.fill || PINK;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill },
    line: { color: o.line || (fill === CORAL || fill === DARK || fill === INK ? fill : EDGE), width: 0.75 }, rectRadius: o.r ?? 0.14, objectName: o.name || "Karta" });
}
function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({ x, y, w, h, fontFace: BODY, fontSize: 15, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 4 }, o));
}
function head(s, text, x, y, w, o = {}) {
  txt(s, text, x, y, w, o.h || 0.4, Object.assign({ fontFace: HEAD, fontSize: 19, color: INK }, o));
}
function bar(s, y, h, text, fill = CORAL) {
  card(s, X, y, W, h, { fill, r: 0.06 });
  txt(s, text, X + 0.3, y, W - 0.6, h, { color: WHITE, fontSize: 16, valign: "middle" });
}
function footnote(s, text) { txt(s, text, X, 6.92, W, 0.3, { fontSize: 10, color: MUTED }); }
function bullets(list, o = {}) { return list.map((t, j) => ({ text: t, options: Object.assign({ bullet: { indent: 16 }, breakLine: j < list.length - 1 }, o) })); }
function num(s, n, x, y, fill = CORAL) {
  s.addShape(pres.shapes.OVAL, { x, y, w: 0.42, h: 0.42, fill: { color: fill }, line: { color: fill }, objectName: "Numer" });
  s.addText(String(n), { x, y, w: 0.42, h: 0.42, fontFace: HEAD, fontSize: 15, color: WHITE, align: "center", valign: "middle", margin: 0, isTextBox: true });
}

// Slajd „krok po kroku”: 6 kroków po lewej, karta z uwagami po prawej.
function steps(tag, title, list, side, notes, foot) {
  const s = content(tag, title);
  const lw = 7.45, y0 = 1.72, dy = 0.84;
  list.forEach((st, i) => {
    const y = y0 + i * dy;
    num(s, i + 1, X, y + 0.02);
    txt(s, st[0], X + 0.6, y, lw - 0.6, 0.32, { fontFace: HEAD, fontSize: 16 });
    txt(s, st[1], X + 0.6, y + 0.33, lw - 0.6, 0.48, { fontSize: 13, color: MUTED });
  });
  const sx = X + lw + 0.35, sw = W - lw - 0.35;
  card(s, sx, 1.72, sw, 4.95, { fill: side.fill || PINK });
  const c = side.fill === CORAL || side.fill === INK ? WHITE : INK;
  head(s, side.title, sx + 0.3, 1.95, sw - 0.6, { color: c, fontSize: 18 });
  txt(s, bullets(side.items), sx + 0.3, 2.5, sw - 0.6, 4.05, { color: c, fontSize: 13.5, paraSpaceAfter: 8 });
  if (foot) footnote(s, foot);
  s.addNotes(notes);
  return s;
}

// ---------- 1. Tytuł ----------
pres.addSection({ title: SEC });
let s = pres.addSlide({ masterName: "TYTUL", sectionTitle: SEC });
s.addText("Prezentacja z AI: Gamma, Gemini i Claude Code", { placeholder: "title" });
txt(s, "Jedna prezentacja dla zarządu, trzy narzędzia. Co każde robi dobrze, gdzie się myli i ile pracy zostaje człowiekowi.",
  X, 4.45, 6.0, 1.0, { fontSize: 17, color: MUTED });
txt(s, "Wodociągi i Kanalizacja w Opolu · Dzień 2", X, 6.75, 6.0, 0.3, { fontSize: 11, color: MUTED });
txt(s, "„AI robi szkic w minutę. Za każdą liczbę na slajdzie odpowiada człowiek.”", 7.75, 2.6, 4.9, 2.2,
  { fontFace: HEAD, fontSize: 26, color: WHITE, valign: "middle" });
s.addNotes("Blok o tworzeniu prezentacji z AI, przygotowanie do zadania. Część instruktażowa ok. 15 min (slajdy 2–9), potem zadanie w grupach (slajd 10–11) i omówienie (slajd 12). Uczestnicy znają historię awarii AW-2026-026 z pokazu w Dniu 1 — używamy tych samych danych. Przed zajęciami sprawdzić: dostęp do gamma.app (konto firmowe lub darmowe), konta Google z Gemini (najlepiej Workspace), Claude Code lub Cowork na co najmniej jednym laptopie w grupie.");

// ---------- 2. Zadanie ----------
s = content("Zadanie", "Zadanie: ta sama prezentacja w trzech narzędziach");
[["Dane", "Notatka dyspozytora o awarii AW-2026-026 i rejestr 106 awarii z 2026 r. (plik CSV)."],
 ["Polecenie", "Jedno dla wszystkich: 5 slajdów dla zarządu WiK o awariach sieci w 2026 roku."],
 ["Trzy grupy", "Grupa 1 — Gamma, grupa 2 — Gemini, grupa 3 — Claude Code. Ok. 20 minut na pracę."],
 ["Ocena", "Porównujemy wyniki na wspólnej karcie: liczby, czytelność, wygląd, czas i liczba poprawek."]].forEach((c, i) => {
  const w = 2.82, x = X + i * (w + 0.203), y = 1.75, h = 3.6;
  card(s, x, y, w, h, { fill: i === 3 ? CORAL : (i % 2 ? WHITE : PINK) });
  const col = i === 3 ? WHITE : INK;
  num(s, i + 1, x + 0.3, y + 0.3, i === 3 ? DARK : CORAL);
  head(s, c[0], x + 0.3, y + 0.95, w - 0.6, { fontSize: 20, color: col });
  txt(s, c[1], x + 0.3, y + 1.5, w - 0.6, 1.9, { fontSize: 15, color: col });
});
bar(s, 5.65, 0.9, "Cel nie brzmi „kto zrobi najładniej”, tylko: które narzędzie do jakiej pracy w WiK i ile poprawek zostaje człowiekowi.");
footnote(s, "Pliki: day-1/blok-E-pokaz-systemow-ai/materialy — notatka_dyspozytora.txt, awarie_2026.csv. Dane fikcyjne.");
s.addNotes("Podział na trzy grupy. Każda grupa dostaje te same dwa pliki i to samo polecenie (slajd 4). Grupa z Claude Code potrzebuje laptopa z zainstalowanym Claude Code albo aplikacji Claude z Cowork. Jeśli w WiK nie ma kont — prowadzący robi jedną z wersji na ekranie, a grupa ocenia. Ważne: nie wklejamy prawdziwych danych WiK; ćwiczymy na danych fikcyjnych.");

// ---------- 3. Trzy narzędzia ----------
SEC = "Narzędzia";
pres.addSection({ title: SEC });
s = content("Narzędzia", "Trzy narzędzia, trzy różne wyniki");
[["Gamma", "gamma.app", "Gotowa, zaprojektowana prezentacja z tekstu w ok. minutę: układ, kolory, grafiki.",
  "Link, PowerPoint, PDF", "Szybki szkic na spotkanie, gdy liczy się wygląd.", PINK],
 ["Gemini", "gemini.google.com → Canvas", "Slajdy w oknie czatu, potem eksport do Prezentacji Google na Dysku.",
  "Prezentacje Google → PowerPoint", "Firmy pracujące w Google Workspace.", WHITE],
 ["Claude Code", "terminal albo Cowork w aplikacji Claude", "Agent pisze program, który z danych buduje plik .pptx — w szablonie firmy, z wykresami.",
  "Plik PowerPoint (.pptx)", "Raporty powtarzane co miesiąc z tych samych danych.", CORAL]].forEach((t, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.72, h = 4.95;
  card(s, x, y, w, h, { fill: t[5] });
  const c = t[5] === CORAL ? WHITE : INK, m = t[5] === CORAL ? WHITE : MUTED;
  head(s, t[0], x + 0.3, y + 0.28, w - 0.6, { fontSize: 26, color: c, h: 0.5 });
  txt(s, t[1], x + 0.3, y + 0.85, w - 0.6, 0.3, { fontSize: 12.5, color: m });
  txt(s, t[2], x + 0.3, y + 1.35, w - 0.6, 1.3, { fontSize: 15, color: c });
  txt(s, "Wynik", x + 0.3, y + 2.75, w - 0.6, 0.3, { fontSize: 12, color: m, bold: true });
  txt(s, t[3], x + 0.3, y + 3.05, w - 0.6, 0.45, { fontFace: HEAD, fontSize: 16, color: t[5] === CORAL ? WHITE : CORAL });
  txt(s, "Najlepsze do", x + 0.3, y + 3.75, w - 0.6, 0.3, { fontSize: 12, color: m, bold: true });
  txt(s, t[4], x + 0.3, y + 4.05, w - 0.6, 0.8, { fontSize: 14, color: c });
});
s.addNotes("Gamma: narzędzie zrobione wyłącznie do prezentacji — najładniejszy wynik w najkrótszym czasie, płacimy kredytami (blok B). Gemini: Canvas w aplikacji Gemini tworzy slajdy z motywem i obrazami, a przycisk eksportu zapisuje je jako plik Prezentacji Google na Dysku; w Google Slides jest też osobna funkcja Gemini „Pomóż mi utworzyć prezentację”. Claude Code: nie projektuje slajdów „na oko” — pisze skrypt (biblioteka pptxgenjs, skill pptx), który buduje plik; dzięki temu ten sam raport można odtworzyć w przyszłym miesiącu z nowymi danymi. Osoby bez terminala mogą użyć Cowork w aplikacji Claude (Dzień 1).");

// ---------- 4. Polecenie ----------
s = content("Polecenie", "Polecenie startowe — to samo w każdym narzędziu");
card(s, X, 1.72, 7.6, 4.95, { fill: INK, r: 0.1 });
txt(s, [
  { text: "Przygotuj 5 slajdów dla zarządu przedsiębiorstwa wodociągowego.", options: { breakLine: true } },
  { text: "Temat: awarie sieci wodociągowej w 2026 r.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Dane: tylko z załączonych plików — notatka dyspozytora", options: { breakLine: true } },
  { text: "o awarii AW-2026-026 i rejestr awarii awarie_2026.csv.", options: { breakLine: true } },
  { text: "Nie dodawaj liczb, których nie ma w plikach.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Slajdy: 1) tytuł, 2) awarie według stref i miesięcy,", options: { breakLine: true } },
  { text: "3) awaria AW-2026-026 na osi czasu, 4) wnioski,", options: { breakLine: true } },
  { text: "5) trzy decyzje dla zarządu.", options: { breakLine: true } },
  { text: " ", options: { breakLine: true } },
  { text: "Tytuł każdego slajdu to wniosek z liczbą.", options: { breakLine: true } },
  { text: "Styl: spokojny, biało-niebieski, bez zdjęć stockowych.", options: { breakLine: true } },
  { text: "Język: polski.", options: {} },
], X + 0.35, 1.95, 6.9, 4.55, { fontFace: MONO, fontSize: 13.5, color: WHITE, paraSpaceAfter: 0 });
const PK = [["Odbiorca", "zarząd — mało tekstu, decyzje"], ["Źródło danych", "tylko z plików, zakaz dopisywania"],
  ["Struktura", "liczba i kolejność slajdów"], ["Tytuły", "wniosek z liczbą, nie temat"], ["Styl", "kolory, bez zdjęć stockowych"]];
PK.forEach((p, i) => {
  const x = X + 7.9, y = 1.72 + i * 1.0, w = 3.99;
  card(s, x, y, w, 0.88, { fill: i % 2 ? WHITE : PINK });
  txt(s, p[0], x + 0.25, y + 0.1, w - 0.5, 0.32, { fontFace: HEAD, fontSize: 15 });
  txt(s, p[1], x + 0.25, y + 0.45, w - 0.5, 0.35, { fontSize: 13, color: MUTED });
});
s.addNotes("To samo polecenie we wszystkich narzędziach — inaczej nie porównamy wyników. Pięć elementów dobrego polecenia do prezentacji: odbiorca, źródło danych, struktura, tytuły-wnioski, styl (rozwinięcie P.K.Z.O. z Dnia 1). Zdanie „Nie dodawaj liczb, których nie ma w plikach” jest najważniejsze — narzędzia do prezentacji lubią dopisywać statystyki i ikony z wymyślonymi procentami. Dla Claude Code można dopisać: „Wykresy jako natywne wykresy PowerPointa, zbuduj je z pliku CSV”.");

// ---------- 5. Gamma ----------
SEC = "Krok po kroku";
pres.addSection({ title: SEC });
steps("Gamma · krok po kroku", "Gamma: od polecenia do pliku PowerPoint", [
  ["Zaloguj się na gamma.app", "Konto firmowe (plan Business) albo darmowe — 400 kredytów na start."],
  ["Utwórz nowy → Wklej tekst", "Wklej polecenie i treść notatki. Plik CSV: opcja importu pliku."],
  ["Ustaw format", "Prezentacja, 16:9, 5 kart, język polski."],
  ["Popraw konspekt przed generowaniem", "Konspekt to spis slajdów. Poprawka tutaj nie zużywa kredytów na slajdy."],
  ["Wybierz motyw i generuj", "Po ok. minucie gotowe slajdy. Poprawki: „Edytuj z AI” na karcie lub ręcznie."],
  ["Eksportuj", "Menu „…” → Eksportuj → PowerPoint albo PDF. Albo wyślij link."],
], { title: "Na co uważać", items: [
  "Sprawdź każdą liczbę z notatką i CSV — Gamma lubi dopisać statystyki i ikony.",
  "Gamma liczy na kartach, nie slajdach: po eksporcie do PowerPointa układ może się przesunąć.",
  "Każde generowanie i poprawka AI zużywa kredyty.",
  "Darmowy plan: logo Gamma na slajdach. Dane firmy tylko w planie Business.",
] }, "Gamma krok po kroku. Nazwy przycisków w interfejsie angielskim: Create new → Paste in text (lub Import file), w ustawieniach: Presentation, 16:9, liczba kart. Konspekt (outline) można edytować przed generowaniem — to najtańszy moment na zmiany. Po wygenerowaniu: na karcie przycisk „Edit with AI”, motyw w Themes. Eksport: menu „…” → Export → PowerPoint / PDF / PNG; wersja darmowa z logo Gamma. Typowy błąd w tym zadaniu: wykres z CSV jako statyczny obrazek lub ze zmyślonymi wartościami — porównać z kluczem w notatkach slajdu 11. Ceny planów: blok B (Business 40 USD / os. / mies.).",
"Nazwy przycisków mogą się różnić w zależności od wersji językowej — interfejs Gamma jest głównie po angielsku. Stan na grudzień 2026.");

// ---------- 6. Gemini ----------
steps("Gemini · krok po kroku", "Gemini: Canvas i eksport do Prezentacji Google", [
  ["Otwórz gemini.google.com", "Konto firmowe Workspace: dane nie służą do trenowania."],
  ["Narzędzia → Canvas", "Canvas to okno obok czatu, w którym Gemini buduje dokument lub slajdy."],
  ["Dodaj pliki i wklej polecenie", "Przycisk „+” → notatka i plik CSV, potem polecenie startowe."],
  ["Przejrzyj slajdy w podglądzie", "Gemini dobiera motyw i obrazy. Poprawki piszesz w czacie: „Na slajdzie 2…”."],
  ["Eksportuj do Prezentacji", "Przycisk w prawym górnym rogu podglądu — plik trafia na Twój Dysk Google."],
  ["Dokończ w Prezentacjach Google", "Ręczne poprawki, potem Plik → Pobierz → Microsoft PowerPoint (.pptx)."],
], { title: "Na co uważać", fill: WHITE, items: [
  "Konto prywatne: rozmowy mogą czytać ludzie, a Google uczy na nich modele. Do danych WiK tylko konto firmowe.",
  "Wykresy z CSV sprawdź — Gemini potrafi zaokrąglić lub pominąć miesiąc.",
  "Eksport z kontem Gemini Enterprise wymaga licencji Workspace i podłączonego Dysku.",
  "W Prezentacjach Google jest też osobna funkcja Gemini: „Pomóż mi utworzyć prezentację”.",
] }, "Gemini krok po kroku. Canvas uruchamia się z menu narzędzi pod polem polecenia. Eksport do Prezentacji Google zapisuje plik na Dysku; dalsze poprawki ręcznie lub panelem Gemini w Prezentacjach. Pobranie jako .pptx: Plik → Pobierz → Microsoft PowerPoint. Jeśli WiK pracuje w Microsoft 365 — Gemini wymaga osobnego konta Google; to argument za Copilotem w PowerPoincie (blok D). Konta prywatne: wg warunków Google rozmowy mogą trafiać do recenzentów — na zajęciach używamy wyłącznie danych fikcyjnych.",
"Według dokumentacji Google (Canvas w Gemini, Gemini Enterprise), stan na grudzień 2026 — interfejs zmienia się często.");

// ---------- 7. Claude Code ----------
s = steps("Claude Code · krok po kroku", "Claude Code: plik PowerPoint zbudowany z danych", [
  ["Przygotuj folder", "Folder z notatką, plikiem CSV i szablonem WiK (.potx), jeśli jest."],
  ["Uruchom Claude Code w tym folderze", "W terminalu: claude. Bez terminala: Cowork w aplikacji Claude."],
  ["Wklej polecenie i dopisz wymagania", "„Użyj skilla pptx. Wykresy natywne z pliku CSV. Styl jak w szablonie WiK.”"],
  ["Zatwierdzaj kroki", "Claude pyta o zgodę na zapis plików i polecenia. Czytaj, zanim klikniesz."],
  ["Odbierz plik .pptx", "Claude buduje plik, sam ogląda slajdy i poprawia nakładające się elementy."],
  ["Poprawiaj zdaniami", "„Slajd 2: wykres słupkowy według stref.” Powstaje nowa wersja pliku."],
], { title: "Dlaczego warto", fill: CORAL, items: [
  "Wykresy to prawdziwe wykresy PowerPointa — można je edytować.",
  "Najwierniejszy wygląd firmowy: działa na szablonie .potx.",
  "Program zostaje w folderze: w przyszłym miesiącu ten sam raport z nowymi danymi w minutę.",
  "Najwolniejszy start (kilka minut) i wymaga planu Pro, Max lub Team.",
] }, "Claude Code krok po kroku. Skill pptx (wbudowany w aplikacje Claude i dostępny dla Claude Code) prowadzi model przez budowę pliku: pisze skrypt w bibliotece pptxgenjs, generuje .pptx, waliduje go i ogląda wyrenderowane slajdy. Tak powstały materiały tego szkolenia. Dla menedżerów kluczowa jest powtarzalność: skrypt zostaje w folderze, w następnym miesiącu wystarczy podmienić CSV. Osoby bez terminala: Cowork w aplikacji Claude na komputerze — ten sam agent, okno zamiast terminala. Claude Czat też umie utworzyć plik .pptx, ale bez dostępu do folderu i bez łatwego powtarzania. Uprawnienia: Claude Code pyta o zgodę na zapis plików i uruchamianie poleceń — w firmie ustala to dział IT.",
"Claude Code: plan Pro / Max lub Team (blok B). Stan na grudzień 2026.");

// ---------- 8. Porównanie ----------
SEC = "Porównanie";
pres.addSection({ title: SEC });
s = content("Porównanie", "Które narzędzie do czego");
const hdr = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: CORAL }, fontFace: HEAD, fontSize: 14 } });
const cell = (t, i, o = {}) => ({ text: t, options: Object.assign({ fill: { color: i % 2 ? WHITE : PINK }, fontSize: 13 }, o) });
const ROWS = [
  ["Pierwsza wersja", "ok. 1 min", "1–2 min", "3–10 min"],
  ["Wygląd od razu", "bardzo dobry", "dobry", "zależy od szablonu"],
  ["Szablon WiK", "własny motyw (Pro, Business)", "motyw w Prezentacjach Google", "pełny szablon .potx"],
  ["Wykresy z danych", "proste, często obrazki", "proste", "natywne, do edycji"],
  ["Wynik", "link, PPTX, PDF", "Prezentacje Google → PPTX", "plik PPTX"],
  ["Następny miesiąc", "od nowa", "od nowa", "ten sam skrypt, nowe dane"],
  ["Koszt licencji / os. / mies.", "Business 40 USD", "w Workspace: 63 zł", "Team od 20 USD"],
];
s.addTable([[hdr(""), hdr("Gamma"), hdr("Gemini"), hdr("Claude Code")],
  ...ROWS.map((r, i) => [cell(r[0], i, { bold: true }), cell(r[1], i), cell(r[2], i), cell(r[3], i)])],
  { x: X, y: 1.72, w: W, colW: [2.9, 3.0, 3.0, 2.99], rowH: 0.5, fontFace: BODY, color: INK, valign: "middle", border: { type: "solid", pt: 0.75, color: EDGE }, margin: [0, 0.15, 0, 0.15] });
bar(s, 6.0, 0.7, "Szkic na spotkanie: Gamma · firma w Google: Gemini · raport co miesiąc z danych: Claude Code");
footnote(s, "Czasy — szacunek, zależą od długości polecenia i danych. Ceny netto, rozliczenie roczne, stan na grudzień 2026 (blok B).");
s.addNotes("Tabelę można odsłonić dopiero po zadaniu — wtedy grupy same sprawdzą, czy się zgadzają. Czasy to szacunek; po zadaniu wpisać czasy zmierzone przez grupy. Koszty z bloku B: Gamma Business 40 USD, Google Workspace Business Standard 63 zł (Gemini w pakiecie), Claude Team Standard 20 USD (Claude Code w cenie). Microsoft 365 Copilot w PowerPoincie — porównanie w bloku D.");

// ---------- 9. Pułapki ----------
s = content("Pułapki", "Pięć pułapek prezentacji z AI");
[["Zmyślone liczby", "Ikony z „+35%” i statystyki, których nie ma w danych. Najczęstszy błąd."],
 ["Ładne, ale puste", "Tytuły-tematy zamiast wniosków. Zarząd nie wie, czego się od niego oczekuje."],
 ["Dane na zewnątrz", "Plik trafia do dostawcy. Konta prywatne i darmowe — tylko dane publiczne lub fikcyjne."],
 ["Obrazy z AI", "Grafiki udające zdjęcia z naszej sieci. Na slajdach dla rady — tylko prawdziwe lub wyraźnie opisane."],
 ["Eksport rozjeżdża układ", "Po przejściu do PowerPointa sprawdź każdy slajd: czcionki, wykresy, ucięte teksty."]].forEach((p, i) => {
  const col = i % 3, row = Math.floor(i / 3), w = 3.83, h = 2.3;
  const x = X + col * (w + 0.2), y = 1.72 + row * (h + 0.25);
  card(s, x, y, w, h, { fill: i === 0 ? CORAL : (i % 2 ? WHITE : PINK) });
  const c = i === 0 ? WHITE : INK;
  num(s, i + 1, x + 0.28, y + 0.28, i === 0 ? DARK : CORAL);
  head(s, p[0], x + 0.85, y + 0.28, w - 1.1, { fontSize: 18, color: c, h: 0.45 });
  txt(s, p[1], x + 0.28, y + 0.95, w - 0.56, 1.25, { fontSize: 14.5, color: c });
});
const lx = X + 2 * (3.83 + 0.2), ly = 1.72 + 2.3 + 0.25;
card(s, lx, ly, 3.83, 2.3, { fill: INK });
head(s, "Zasada", lx + 0.28, ly + 0.28, 3.27, { fontSize: 18, color: WHITE });
txt(s, "Przed pokazaniem zarządowi ktoś z imienia i nazwiska sprawdza każdą liczbę ze źródłem.", lx + 0.28, ly + 0.85, 3.27, 1.3, { fontSize: 14.5, color: WHITE });
s.addNotes("Pułapki do omówienia po zadaniu, na przykładach z wyników grup. Zasada „ktoś z imienia i nazwiska sprawdza” łączy się z etyką (Dzień 1: nadzór człowieka) i z AI Act (blok C: przejrzystość, oznaczanie treści generowanych przez AI). Dane SCADA i o sieci nie trafiają do narzędzi AI w chmurze — także w ćwiczeniach.");

// ---------- 10. Karta oceny ----------
SEC = "Zadanie";
pres.addSection({ title: SEC });
s = content("Zadanie · ocena", "Karta oceny: wypełnia każda grupa");
const KR = [
  ["Liczby zgodne z danymi", "Każda liczba ma źródło w notatce lub CSV. Żadnej dopisanej."],
  ["Tytuły to wnioski", "Z tytułu wiadomo, co z tego wynika, np. „Północ: najwięcej awarii, 32 z 106”."],
  ["Czytelność dla zarządu", "Mało tekstu, jeden wniosek na slajd, decyzje na końcu."],
  ["Wygląd", "Spójny, spokojny, bez stockowych zdjęć. Pasuje do WiK."],
  ["Poprawki i czas", "Ile poprawek było potrzebnych do wersji, którą pokażemy zarządowi?"],
];
s.addTable([[hdr("Kryterium"), hdr("Co sprawdzamy"), hdr("0–2 pkt")],
  ...KR.map((r, i) => [cell(r[0], i, { bold: true, fontSize: 14 }), cell(r[1], i, { fontSize: 14 }), cell("", i)])],
  { x: X, y: 1.72, w: W, colW: [3.2, 7.19, 1.5], rowH: 0.7, fontFace: BODY, color: INK, valign: "middle", border: { type: "solid", pt: 0.75, color: EDGE }, margin: [0, 0.15, 0, 0.15] });
bar(s, 6.1, 0.65, "0 — nie spełnia · 1 — częściowo · 2 — w pełni. Maksymalnie 10 punktów.");
s.addNotes("Każda grupa ocenia swój wynik, potem zamieniamy się i oceniamy wynik innej grupy — ostrzej wychodzi kontrola liczb. Kryterium „Liczby zgodne z danymi” waży najwięcej w dyskusji: jedna zmyślona liczba na slajdzie dla zarządu dyskwalifikuje prezentację. Klucz liczb na kolejnym slajdzie (w notatkach).");

// ---------- 11. Klucz ----------
s = content("Zadanie · klucz", "Klucz: liczby, które powinny być na slajdach");
[["106", "awarii od 1 stycznia do 28 listopada 2026"], ["32", "awarie w strefie Północ — najwięcej"],
 ["16", "awarii w styczniu — najwięcej w miesiącu"], ["2 917", "odbiorców bez wody przy AW-2026-026"]].forEach((k, i) => {
  const w = 2.82, x = X + i * (w + 0.203), y = 1.75, h = 2.2;
  card(s, x, y, w, h, { fill: i === 3 ? CORAL : (i % 2 ? WHITE : PINK) });
  const c = i === 3 ? WHITE : INK;
  txt(s, k[0], x + 0.3, y + 0.3, w - 0.6, 0.85, { fontFace: HEAD, fontSize: 40, color: i === 3 ? WHITE : CORAL });
  txt(s, k[1], x + 0.3, y + 1.25, w - 0.6, 0.85, { fontSize: 14.5, color: c });
});
card(s, X, 4.2, W, 1.65, { fill: WHITE });
head(s, "Strefy i typy awarii", X + 0.3, 4.38, 5, { fontSize: 17 });
txt(s, bullets([
  "Strefy: Północ 32, Południe 25, Zachód 22, Wschód 19, Centrum 8",
  "Typy: przyłącze 39, rura rozdzielcza 31, hydrant 16, zasuwa 16, rura magistralna 4",
]), X + 0.3, 4.85, W - 0.6, 0.95, { fontSize: 14.5 });
bar(s, 6.1, 0.65, "AW-2026-026: magistrala DN300 na Fabrycznej, 16,4 h naprawy. Liczby spoza tej listy — do sprawdzenia.");
footnote(s, "Źródło: awarie_2026.csv i notatka_dyspozytora.txt (dane fikcyjne, generator generuj_awarie.py z Dnia 1).");
s.addNotes("Klucz liczony z pliku awarie_2026.csv: 106 awarii (1.01–28.11.2026), łącznie 22 629 odbiorców bez wody i 437,3 h napraw. Miesiące: I 16, II 14, III 11, IV 9, V 7, VI 6, VII 6, VIII 7, IX 8, X 10, XI 12 — wyraźna sezonowość zimowa (mróz, rozmarzanie gruntu). AW-2026-026: 23.02.2026, Wschód, ul. Fabryczna, rura magistralna PE DN300, 16,4 h, 2 917 odbiorców. Uwaga: notatka dyspozytora podaje „ok. 2900 odbiorców” i godziny 4:20–20:10 — jeśli narzędzie pisze 2 900 albo ok. 16 h, to zgodne; jeśli 3 500 albo 24 h — zmyślone. Pytanie kontrolne z Dnia 1 (Północ, marzec 2026 = 3 awarie, 4,2 h) można zadać grupom jako test, czy narzędzie naprawdę czyta CSV. Ten slajd można ukryć i pokazać dopiero przy omówieniu.");

// ---------- 12. Zapamiętaj ----------
s = pres.addSlide({ masterName: "KORAL", sectionTitle: SEC });
s.addText("Zapamiętaj", { placeholder: "title" });
[["AI robi szkic, człowiek podpisuje", "Za każdą liczbę na slajdzie odpowiada osoba, która go pokazuje."],
 ["Polecenie decyduje o wyniku", "Odbiorca, źródło danych, struktura, tytuły-wnioski, styl."],
 ["Narzędzie do zadania", "Gamma — szybki szkic. Gemini — firma w Google. Claude Code — powtarzalny raport z danych."]].forEach((z, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 2.2, h = 3.6;
  card(s, x, y, w, h, { fill: WHITE, line: WHITE });
  num(s, i + 1, x + 0.3, y + 0.3, CORAL);
  head(s, z[0], x + 0.3, y + 0.95, w - 0.6, { fontSize: 20, h: 0.9 });
  txt(s, z[1], x + 0.3, y + 1.95, w - 0.6, 1.5, { fontSize: 15.5, color: MUTED });
});
txt(s, "Wodociągi i Kanalizacja w Opolu · Dzień 2", X, 6.75, 7, 0.3, { fontSize: 11, color: WHITE });
s.addNotes("Zamknięcie. Pytanie do sali: które prezentacje w WiK powtarzają się co miesiąc lub co kwartał (raport dla rady nadzorczej, zestawienie awarii, wykonanie budżetu)? To kandydaci do automatyzacji jak w Claude Code. Jednorazowe prezentacje na spotkanie — Gamma lub Copilot w PowerPoincie (blok D).");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
