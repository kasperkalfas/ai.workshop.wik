// Generator: Dzień 2, blok A — slajdy dodane po przeglądzie: „Kupić czy zbudować” i „Obszary 5 i 9”.
// Wstawiane do gotowej prezentacji przez PowerPoint (nie przebudowywać całości z build-A-kategoryzacja.js).
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "A-dodatki.pptx");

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

// =====================================================================
// A. Kupić czy zbudować
let s = content("Droga wdrożenia", "Kupić czy zbudować?", "Ocena pomysłu");
const OPTS = [
  ["1", "Kupić gotowe narzędzie", CORAL, WHITE,
    [["Przykłady", "Copilot, Claude, Gemini, Gamma"],
     ["Koszt", "ok. 60–110 zł / osoba / mies."],
     ["Czas", "dni lub tygodnie"],
     ["Kto", "IT konfiguruje, dział używa"]],
    "W WiK: odpowiedzi na reklamacje, notatki, komunikaty"],
  ["2", "Zbudować na platformie", PINK, INK,
    [["Przykłady", "Fabric, Databricks, API modeli"],
     ["Koszt", "chmura ok. 18 tys. zł / rok + ludzie"],
     ["Czas", "kilka miesięcy"],
     ["Kto", "inżynier danych, własny lub z firmy"]],
    "W WiK: hurtownia, prognoza zapotrzebowania, odczyty"],
  ["3", "Stworzyć własny model", WHITE, INK,
    [["Przykłady", "model uczony na danych WiK"],
     ["Koszt", "zespół i eksperymenty: setki tys. zł"],
     ["Czas", "rok i dłużej, efekt niepewny"],
     ["Kto", "partner: uczelnia lub start-up"]],
    "W WiK: nagrania CCTV kanałów, predykcja awarii rur"],
];
OPTS.forEach((o, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.68, h = 4.25, fg = o[3];
  card(s, x, y, w, h, { fill: o[2] });
  circleNum(s, o[0], x + 0.28, y + 0.28, 0.5, fg === WHITE ? WHITE : CORAL, fg === WHITE ? CORAL : WHITE, 16);
  head(s, o[1], x + 0.95, y + 0.26, w - 1.15, { color: fg, fontSize: 18, h: 0.55, valign: "middle" });
  o[4].forEach((r, k) => {
    const ry = y + 1.0 + k * 0.62;
    txt(s, [
      { text: r[0], options: { bold: true, fontSize: 12, color: fg === WHITE ? WHITE : MUTED, breakLine: true } },
      { text: r[1], options: { fontSize: 14, color: fg } },
    ], x + 0.28, ry, w - 0.5, 0.6, { paraSpaceAfter: 0 });
  });
  txt(s, o[5], x + 0.28, y + 3.55, w - 0.5, 0.62, { fontSize: 13, bold: true, color: fg === WHITE ? WHITE : DARK });
});
card(s, X, 6.13, W, 0.72, { fill: INK, r: 0.06 });
txt(s, "Zaczynamy od gotowego narzędzia. Budujemy, gdy nie wystarcza. Własny model tylko z partnerem.", X + 0.3, 6.13, W - 0.6, 0.72, { color: WHITE, fontSize: 16, valign: "middle" });
s.addNotes("To decyzja, którą zarząd podejmuje najczęściej — zanim zapyta o konkretny system. Im dalej w prawo, tym większa kontrola i dopasowanie, ale też wyższy koszt, dłuższy czas i większe ryzyko, że się nie uda. Koszty orientacyjne z bloku B: licencje od ok. 63 zł (Google Workspace z Gemini), przez ok. 72 zł netto (Claude Team) i ok. 78 zł (Copilot Business), do ok. 110 zł (Microsoft 365 Copilot, 30 USD) za osobę miesięcznie; hurtownia w chmurze (Fabric F4 albo Databricks, 1 TB) ok. 17–18 tys. zł rocznie, ale największym kosztem jest inżynier danych (ok. 250–300 tys. zł rocznie). Własny model to projekt R&D — patrz poziom „trudne”; można go współfinansować (NCBR, PARP, fundusze UE). Pytanie do sali: który z waszych pomysłów da się zrobić gotowym narzędziem? Zwykle większość. Przejście: w bloku B liczymy dokładnie, ile kosztuje każda z dróg.");

// =====================================================================
// B. Obszary 5 i 9 — razem
s = content("Obszary 5 i 9", "Obszary 5 i 9 — w WiK mało zastosowań", "9 obszarów AI");
const LOW = [
  ["5", "Systemy rekomendacyjne", "„Osoby podobne do Ciebie wybrały…” — Netflix, Spotify, sklepy internetowe.",
    ["WiK nie sprzedaje tysięcy produktów", "Sens ma tylko jako „podobne przypadki”: procedura z bazy wiedzy dla BOK, podobne awarie dla dyspozytora", "Lepiej jako funkcja asystenta AI niż osobny system"],
    "Część asystenta AI"],
  ["9", "Uczenie ze wzmocnieniem", "Model uczy się metodą prób i błędów: gry, roboty, symulacje.",
    ["Na prawdziwej sieci nie wolno uczyć się na błędach — błąd to przerwa w dostawie wody", "Możliwe tylko na cyfrowym modelu sieci, jako projekt badawczy z uczelnią"],
    "W WiK nie teraz"],
];
LOW.forEach((a, i) => {
  const w = 5.85, x = X + i * (w + 0.19), y = 1.68, h = 4.3;
  card(s, x, y, w, h, { fill: WHITE });
  circleNum(s, a[0], x + 0.3, y + 0.3, 0.55, CORAL, WHITE);
  head(s, a[1], x + 1.05, y + 0.3, w - 1.3, { fontSize: 21, h: 0.55, valign: "middle" });
  txt(s, a[2], x + 0.3, y + 1.08, w - 0.6, 0.7, { fontSize: 14, color: MUTED });
  txt(s, bullets(a[3]), x + 0.3, y + 1.85, w - 0.6, 1.75, { fontSize: 15, paraSpaceAfter: 8 });
  pill(s, a[4], x + 0.3, y + 3.65, 2.6, 0.42, i === 0 ? AMBER : DARK, 12);
});
card(s, X, 6.18, W, 0.68, { fill: CORAL, r: 0.06 });
txt(s, "Nie każdy obszar AI pasuje do każdej firmy. To też jest wynik oceny.", X + 0.3, 6.18, W - 0.6, 0.68, { color: WHITE, fontSize: 17, valign: "middle" });
s.addNotes("Dwa obszary, które w wodociągach mają najmniej zastosowań — dlatego razem, na jednym slajdzie. Rekomendacje to domena handlu; w WiK najwyżej „podobne przypadki” dla pracownika, i to raczej w ramach asystenta GenAI niż osobnego systemu. Uczenie ze wzmocnieniem uczy się na błędach — a błąd w dostawie wody to przerwa dla mieszkańców. Jeśli kiedykolwiek, to tylko na symulatorze sieci (cyfrowy bliźniak) i jako projekt badawczy z uczelnią.");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
