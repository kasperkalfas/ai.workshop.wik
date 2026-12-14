// Generator: Dzień 2, blok B — Koszty i infrastruktura AI (styl Dnia 1)
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "day-2-wik-B-koszty-i-infrastruktura.pptx");

// Paleta Dnia 1
const BG = "FBF3ED", INK = "181818", CORAL = "F66A53", PINK = "FCD5CF",
  EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF";
const HEAD = "Geologica SemiBold", BODY = "Karla";

const THEME = {
  name: "WiK Dzien 1",
  headFontFace: HEAD, bodyFontFace: BODY,
  colors: {
    dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG,
    accent1: CORAL, accent2: PINK, accent3: EDGE, accent4: "B8483A",
    accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: "B8483A",
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
pres.title = "Koszty i infrastruktura AI";
pres.author = "Kasper Kalfas";

const X = 0.72, W = 11.89, R = X + W; // marginesy jak w Dniu 1

pres.defineSlideMaster({
  title: "TYTUL",
  background: { color: BG },
  objects: [
    { rect: { x: 8.2, y: 0, w: 5.133, h: 7.5, fill: { color: CORAL }, line: { color: CORAL } } },
    { placeholder: { options: { name: "title", type: "title", x: X, y: 1.9, w: 7.1, h: 1.7, fontFace: HEAD, fontSize: 40, color: INK, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: X, y: 4.3, w: 7.0, h: 0.9, fontFace: BODY, fontSize: 17, color: MUTED, valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "quote", type: "body", x: 8.75, y: 2.6, w: 4.0, h: 2.3, fontFace: HEAD, fontSize: 26, color: WHITE, valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "Wodociągi i Kanalizacja w Opolu · Dzień 2", options: { x: X, y: 6.5, w: 7, h: 0.3, fontFace: BODY, fontSize: 11, color: MUTED, margin: 0 } } },
  ],
});
pres.defineSlideMaster({
  title: "TRESC",
  background: { color: BG },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "KORAL",
  background: { color: CORAL },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: WHITE, valign: "middle", align: "left", margin: 0 }, text: "" } },
  ],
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
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, fill: { color: fill }, line: { color: o.line || (fill === CORAL ? CORAL : EDGE), width: 0.75 },
    rectRadius: o.r ?? 0.14, objectName: o.name || "Karta",
  });
}
function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({ x, y, w, h, fontFace: BODY, fontSize: 15, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 4 }, o));
}
function head(s, text, x, y, w, o = {}) {
  txt(s, text, x, y, w, o.h || 0.4, Object.assign({ fontFace: HEAD, fontSize: 19, color: INK }, o));
}
function circleNum(s, n, x, y, d, bg, fg) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: bg }, line: { color: bg }, objectName: "Numer " + n });
  s.addText(String(n), { x, y, w: d, h: d, fontFace: HEAD, fontSize: 18, color: fg, align: "center", valign: "middle", margin: 0, isTextBox: true });
}
function footnote(s, text) {
  txt(s, text || "Ceny netto w USD, rozliczenie roczne, stan na grudzień 2026 — sprawdzić przed decyzją. Kurs: 1 USD = 3,70 zł.",
    X, 6.92, W, 0.3, { fontSize: 10, color: MUTED });
}
function arrow(s, x1, y1, x2, y2) {
  s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001, h: Math.abs(y2 - y1) || 0.001,
    flipV: y2 < y1, line: { color: CORAL, width: 2, endArrowType: "triangle" }, objectName: "Strzałka" });
}

// ---------- 1. Tytuł ----------
pres.addSection({ title: "Wstęp" });
let s = pres.addSlide({ masterName: "TYTUL", sectionTitle: "Wstęp" });
s.addText("Koszty i infrastruktura AI", { placeholder: "title" });
s.addText("Ile płacimy za narzędzia, za tokeny i za hurtownię danych — i czego nie widać na fakturze.", { placeholder: "body" });
s.addText("„Licencja to tylko wierzch góry lodowej.”", { placeholder: "quote" });
s.addNotes("Blok B Dnia 2, 30 min: modele płacenia 3 min, cennik 5 systemów 10 min, przykład WiK 5 min, hurtownia danych 6 min, ukryte koszty i ćwiczenie 6 min. Ceny podajemy netto w USD (tak publikują dostawcy), przeliczone po kursie 3,70 zł. Wszystkie ceny sprawdzić tydzień przed szkoleniem — zmieniają się kilka razy w roku.");

// ---------- 2. Trzy sposoby płacenia ----------
pres.addSection({ title: "Jak się płaci" });
s = content("Podstawa", "Za AI płacimy na trzy sposoby", "Jak się płaci");
const models = [
  ["Licencja na osobę", "Stała kwota miesięcznie za każdego użytkownika. Przewidywalna, łatwa do zabudżetowania.", "Copilot, Claude Team, Gamma, Perplexity"],
  ["Płatność za użycie", "Płacimy za każdy token (kawałek tekstu) lub obraz. Tanio na start, rośnie razem ze skalą.", "API Claude, Gemini, Nano Banana"],
  ["Pojemność w chmurze", "Płacimy za moc obliczeniową i miejsce na dane — także wtedy, gdy nikt nie pracuje.", "Microsoft Fabric, Azure Databricks"],
];
models.forEach((m, i) => {
  const x = X + i * (3.83 + 0.2), w = 3.83, y = 1.8, h = 3.9;
  card(s, x, y, w, h, i === 2 ? { fill: WHITE } : {});
  circleNum(s, i + 1, x + 0.3, y + 0.3, 0.55, CORAL, WHITE);
  head(s, m[0], x + 0.3, y + 1.05, w - 0.6, { fontSize: 20 });
  txt(s, m[1], x + 0.3, y + 1.6, w - 0.6, 1.4, { fontSize: 15 });
  txt(s, m[2], x + 0.3, y + 3.0, w - 0.6, 0.7, { fontSize: 13, color: MUTED });
});
card(s, X, 5.95, W, 0.8, { fill: CORAL, r: 0.06 });
txt(s, "W praktyce firma płaci na wszystkie trzy sposoby naraz — i każdy wymaga innego sposobu kontroli kosztów.", X + 0.3, 5.95, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
s.addNotes("Najważniejsza różnica dla zarządu: licencja jest przewidywalna, płatność za użycie nie. Pytanie do sali: który z tych kosztów najtrudniej zaplanować w budżecie? (Odpowiedź: płatność za użycie — dlatego ustawia się limity wydatków.)");

// ---------- 3. Cennik 5 systemów ----------
pres.addSection({ title: "Cennik narzędzi" });
s = content("Cennik", "5 systemów AI — ile kosztuje miejsce dla pracownika", "Cennik narzędzi");
const th = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: CORAL }, fontFace: HEAD, fontSize: 14 } });
const rows = [
  ["Gemini / Nano Banana", "Google Workspace Business Standard", "14 USD", "Gemini w Gmailu i Dokumentach, generowanie obrazów"],
  ["Claude Code", "Claude Team: Standard / Premium", "20 / 100 USD", "Czat, Claude Code, Cowork; Premium ma 5× większy limit"],
  ["Microsoft Copilot", "Microsoft 365 Copilot Business", "21 USD", "Copilot w Wordzie, Excelu, Outlooku i Teams"],
  ["Gamma", "Team / Business", "20 / 40 USD", "Prezentacje i strony z AI, pula kredytów na osobę"],
  ["Perplexity", "Enterprise Pro", "ok. 34–40 USD", "Wyszukiwanie ze źródłami, bez trenowania na danych firmy"],
];
const tbl = [[th("System"), th("Plan dla firmy"), th("Cena / os. / mies."), th("Co daje")]];
rows.forEach((r, i) => {
  const f = { fill: { color: i % 2 === 0 ? PINK : WHITE } };
  tbl.push([
    { text: r[0], options: Object.assign({ bold: true, fontFace: HEAD }, f) },
    { text: r[1], options: f },
    { text: r[2], options: Object.assign({ bold: true, fontFace: HEAD, color: "B8483A" }, f) },
    { text: r[3], options: f },
  ]);
});
s.addTable(tbl, { x: X, y: 1.75, w: W, colW: [2.55, 3.3, 2.04, 4.0], rowH: 0.78, fontFace: BODY, fontSize: 14, color: INK, valign: "middle",
  margin: [0, 0.18, 0, 0.18], border: { type: "solid", pt: 1.5, color: BG } });
footnote(s);
s.addNotes("Ceny listowe dla firm, rozliczenie roczne (miesięczne jest droższe o ok. 20%). Gemini ma sens, gdy firma pracuje w Google Workspace — WiK najpewniej pracuje w Microsoft 365, wtedy Gemini to osobny zakup (Gemini Enterprise ok. 21–30 USD). Copilot Business: promocyjnie 18 USD do 31.12.2026, dla firm do 300 osób. Perplexity: 40 USD miesięcznie albo 400 USD rocznie za miejsce. Do sprawdzenia: jakie licencje M365 ma WiK.");

// ---------- 4. Gemini / Nano Banana ----------
s = content("System 1", "Gemini i Nano Banana — licencja albo API", "Cennik narzędzi");
card(s, X, 1.8, 3.75, 3.7);
head(s, "Licencja w pakiecie", X + 0.3, 2.05, 3.2);
txt(s, [
  { text: "Google Workspace Business Standard: 14 USD/os. — Gemini jest w cenie pakietu.", options: { breakLine: true } },
  { text: "Firma w Microsoft 365: Gemini Enterprise ok. 21–30 USD/os." },
], X + 0.3, 2.6, 3.15, 2.7, { paraSpaceAfter: 10 });
card(s, X + 3.95, 1.8, 3.75, 3.7, { fill: WHITE });
head(s, "API — płacimy za obraz", X + 4.25, 2.05, 3.2);
txt(s, "ok. 0,04 USD", X + 4.25, 2.6, 3.2, 0.6, { fontFace: HEAD, fontSize: 30, color: CORAL });
txt(s, "za obraz Nano Banana", X + 4.25, 3.2, 3.2, 0.35, { fontSize: 14, color: MUTED });
txt(s, "0,13–0,24 USD", X + 4.25, 3.75, 3.2, 0.6, { fontFace: HEAD, fontSize: 30, color: CORAL });
txt(s, "za obraz Nano Banana Pro (2K–4K)", X + 4.25, 4.35, 3.2, 0.35, { fontSize: 14, color: MUTED });
card(s, X + 7.9, 1.8, 3.99, 3.7, { fill: CORAL });
head(s, "Pułapka", X + 8.2, 2.05, 3.4, { color: WHITE, fontSize: 22 });
txt(s, "Google AI Pro za 19,99 USD to plan prywatny. Pracownik, który kupi go „na siebie”, wkleja dane firmy do konta poza kontrolą WiK.", X + 8.2, 2.65, 3.4, 2.6, { color: WHITE, fontSize: 16 });
txt(s, "Przykład: 200 grafik miesięcznie do komunikatów o przerwach w dostawie to ok. 8–50 USD miesięcznie przez API.", X, 5.85, W, 0.6, { fontSize: 16, color: MUTED });
footnote(s);
s.addNotes("Nano Banana to model obrazów Google (Gemini Image). Przez API płaci się za wygenerowany obraz — ceny orientacyjne, zależą od rozdzielczości. Wniosek dla zarządu: do kilkuset grafik miesięcznie API kosztuje mniej niż jedna licencja. Ważniejsze od ceny: zakaz używania prywatnych planów do danych firmy.");

// ---------- 5. Claude Code ----------
s = content("System 2", "Claude Code — miejsce w planie albo tokeny", "Cennik narzędzi");
const cc = [
  ["20 USD", "Team Standard", "Czat, Claude Code i Cowork dla każdej osoby. Wystarczy do codziennej pracy."],
  ["100 USD", "Team Premium", "Ok. 5× większy limit. Dla osób, które cały dzień pracują z Claude Code."],
  ["150–250 USD", "API dla programisty", "Średni miesięczny koszt tokenów na aktywnego programistę. Bez limitu — chyba że go ustawimy."],
];
cc.forEach((c, i) => {
  const x = X + i * 4.03, w = 3.83;
  card(s, x, 1.8, w, 3.2, i === 2 ? { fill: WHITE } : {});
  txt(s, c[0], x + 0.3, 2.05, w - 0.6, 0.8, { fontFace: HEAD, fontSize: 30, color: CORAL });
  head(s, c[1], x + 0.3, 2.9, w - 0.6);
  txt(s, c[2], x + 0.3, 3.4, w - 0.6, 1.5, { fontSize: 15 });
});
card(s, X, 5.3, W, 1.3, { fill: CORAL, r: 0.06 });
txt(s, [
  { text: "Dla kogo w WiK: ", options: { bold: true } },
  { text: "dział IT, analitycy, osoby automatyzujące raporty i zestawienia. Zarząd i biuro nie potrzebują Claude Code — wystarczy im czat." },
], X + 0.3, 5.3, W - 0.6, 1.3, { color: WHITE, fontSize: 16, valign: "middle" });
footnote(s, "Ceny netto w USD za osobę miesięcznie, rozliczenie roczne (miesięczne: 25 / 125 USD). Plan Team: min. 2 miejsca. Stan na grudzień 2026.");
s.addNotes("Claude Code jest w obu typach miejsc planu Team; Premium różni się limitem użycia. Koszt przez API: dane Anthropic, ok. 13 USD dziennie na aktywnego programistę, 90% użytkowników poniżej 30 USD dziennie. W API ustawia się limit wydatków dla przestrzeni roboczej — bez niego rachunek zależy od tego, ile agent zrobi. Więcej o tym w bloku D (Copilot vs Claude).");

// ---------- 6. Microsoft Copilot ----------
s = content("System 3", "Microsoft Copilot — trzy poziomy", "Cennik narzędzi");
const cp = [
  ["0 USD", "Copilot Chat", "W cenie Microsoft 365. Czat z internetem i z plikami wgranymi ręcznie. Nie widzi skrzynki ani SharePointu.", 2.6],
  ["21 USD", "Copilot Business", "Do 300 osób. Copilot w Wordzie, Excelu, Outlooku i Teams — widzi maile i pliki w ramach uprawnień.", 3.3],
  ["30 USD", "Microsoft 365 Copilot", "Dla firm na planach E3 / E5 (powyżej 300 osób). Te same funkcje, więcej narzędzi administracyjnych.", 4.0],
];
cp.forEach((c, i) => {
  const x = X + i * 4.03, w = 3.83, h = c[3], y = 5.6 - h;
  card(s, x, y, w, h, i === 1 ? { fill: CORAL } : (i === 2 ? { fill: WHITE } : {}));
  const fg = i === 1 ? WHITE : INK;
  txt(s, c[0], x + 0.3, y + 0.2, w - 0.6, 0.7, { fontFace: HEAD, fontSize: 32, color: i === 1 ? WHITE : CORAL });
  head(s, c[1], x + 0.3, y + 0.9, w - 0.6, { color: fg });
  txt(s, c[2], x + 0.3, y + 1.35, w - 0.6, h - 1.45, { fontSize: 14, color: fg });
});
txt(s, "Najpierw sprawdzamy, jaką licencję Microsoft 365 ma WiK — od tego zależy, który poziom w ogóle można kupić.", X, 5.85, W, 0.6, { fontSize: 16, color: MUTED });
footnote(s, "Ceny netto w USD za osobę miesięcznie, rozliczenie roczne. Copilot Business w promocji 18 USD do 31.12.2026. Stan na grudzień 2026.");
s.addNotes("Copilot Chat jest dostępny bez dopłaty dla kont firmowych M365 — warto go włączyć jako pierwszy krok, zanim kupi się płatne licencje. Copilot Business to oferta dla firm do 300 użytkowników na planach Business. Od lipca 2026 Microsoft podniósł ceny pakietów M365, więc porównujemy ceny łącznie z pakietem. Szczegółowe porównanie funkcji z Claude — blok D.");

// ---------- 7. Gamma + Perplexity ----------
s = content("Systemy 4 i 5", "Gamma i Perplexity — tylko dla kilku osób", "Cennik narzędzi");
[["Gamma", "20 USD", "Team, za osobę miesięcznie (Business: 40 USD)", "Prezentacje, raporty i strony z jednego polecenia. Płacimy kredytami — każda generacja zużywa pulę.", "Dla: komunikacja, sekretariat zarządu, osoby przygotowujące prezentacje dla rady nadzorczej."],
 ["Perplexity", "ok. 34–40 USD", "Enterprise Pro, za osobę miesięcznie (400 USD rocznie)", "Wyszukiwanie w internecie z podanymi źródłami. Dane firmy nie służą do trenowania modeli.", "Dla: osoby śledzące przepisy, przetargi, ceny energii i chemikaliów."]].forEach((g, i) => {
  const x = X + i * 6.045, w = 5.845;
  card(s, x, 1.8, w, 4.1, i === 1 ? { fill: WHITE } : {});
  head(s, g[0], x + 0.35, 2.05, w - 0.7, { fontSize: 22 });
  txt(s, g[1], x + 0.35, 2.6, w - 0.7, 0.75, { fontFace: HEAD, fontSize: 36, color: CORAL });
  txt(s, g[2], x + 0.35, 3.35, w - 0.7, 0.35, { fontSize: 13, color: MUTED });
  txt(s, g[3], x + 0.35, 3.85, w - 0.7, 0.9, { fontSize: 15 });
  txt(s, g[4], x + 0.35, 4.85, w - 0.7, 0.9, { fontSize: 15, bold: true });
});
txt(s, "Zasada: narzędzie specjalistyczne kupujemy dla 3–5 osób na próbę i po 3 miesiącach sprawdzamy, czy jest używane.", X, 6.1, W, 0.6, { fontSize: 16, color: MUTED });
footnote(s);
s.addNotes("Gamma: plany Team i Business mają wspólną pulę kredytów, centralne rozliczenie i administrację. Perplexity Enterprise Pro: 40 USD miesięcznie lub 400 USD rocznie za miejsce; Enterprise Max ok. 325 USD — dla WiK niepotrzebny. Pytanie do sali: kto w WiK robi najwięcej prezentacji, a kto najwięcej szuka w internecie?");

// ---------- 8. API i tokeny ----------
pres.addSection({ title: "API i tokeny" });
s = content("API i tokeny", "Ile kosztuje praca AI liczona w tokenach", "API i tokeny");
card(s, X, 1.8, 5.5, 4.0, { fill: WHITE });
head(s, "Cena za 1 mln tokenów (Claude)", X + 0.3, 2.0, 5.0);
const pt = [[{ text: "Model", options: { bold: true, fontFace: HEAD } }, { text: "Wejście", options: { bold: true, fontFace: HEAD } }, { text: "Wyjście", options: { bold: true, fontFace: HEAD } }],
  ["Haiku 5.5 — szybki", "0,10 USD", "0,50 USD"],
  ["Sonnet 5.5 — codzienny", "2 USD", "10 USD"],
  ["Opus 5.5 — najmocniejszy", "4 USD", "20 USD"]];
s.addTable(pt, { x: X + 0.3, y: 2.55, w: 4.9, colW: [2.5, 1.2, 1.2], rowH: 0.5, fontFace: BODY, fontSize: 14, color: INK, valign: "middle", margin: [0, 0.08, 0, 0.08],
  border: [{ type: "none" }, { type: "none" }, { type: "solid", pt: 0.75, color: EDGE }, { type: "none" }] });
txt(s, "1 strona A4 po polsku ≈ 1 000–1 500 tokenów. Wyjście (to, co pisze AI) jest kilka razy droższe niż wejście.", X + 0.3, 4.75, 4.9, 0.9, { fontSize: 14, color: MUTED });
card(s, X + 5.7, 1.8, 6.19, 4.0);
head(s, "1 000 protokołów awarii → tabela", X + 6.0, 2.0, 5.6);
txt(s, "Każdy protokół: 1 500 tokenów wejścia, 300 tokenów streszczenia", X + 6.0, 2.45, 5.6, 0.35, { fontSize: 14, color: MUTED });
[["0,30 USD", "Haiku"], ["6 USD", "Sonnet"], ["12 USD", "Opus"]].forEach((v, i) => {
  const x = X + 6.0 + i * 1.9;
  txt(s, v[0], x, 3.15, 1.85, 0.7, { fontFace: HEAD, fontSize: 24, color: CORAL });
  txt(s, v[1], x, 3.85, 1.85, 0.35, { fontSize: 15 });
});
txt(s, "Za całą partię, nie za protokół.", X + 6.0, 4.75, 5.6, 0.5, { fontSize: 15, bold: true });
card(s, X, 6.0, W, 0.8, { fill: CORAL, r: 0.06 });
txt(s, "Pojedyncze zadanie kosztuje grosze. Rachunek rośnie przez skalę, agentów pracujących w pętli i brak limitu wydatków.", X + 0.3, 6.0, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
s.addNotes("Wyliczenie: 1 000 × 1 500 = 1,5 mln tokenów wejścia, 1 000 × 300 = 0,3 mln wyjścia. Sonnet: 1,5 × 2 + 0,3 × 10 = 6 USD. Haiku: 0,15 + 0,15 = 0,30 USD. Opus: 6 + 6 = 12 USD. Przetwarzanie wsadowe (batch) jest o połowę tańsze. Wniosek: przy API nie liczymy kosztu zadania, tylko ustawiamy limity i monitorujemy zużycie. Ceny API Anthropic, stan na listopad 2026.");

// ---------- 9. 50 licencji — wykres ----------
pres.addSection({ title: "Przykład WiK" });
s = content("Przykład WiK", "50 licencji na rok — Copilot czy Claude?", "Przykład WiK");
const labels = ["Claude Team Standard (50 × 20 USD)", "Copilot Business (50 × 21 USD)", "Microsoft 365 Copilot (50 × 30 USD)", "Claude Team: 40 Standard + 10 Premium"];
s.addChart(pres.charts.BAR, [{ name: "tys. zł rocznie", labels, values: [44, 47, 67, 80] }], {
  x: X, y: 1.7, w: 7.6, h: 4.6, barDir: "bar", chartColors: [CORAL], barGapWidthPct: 60,
  showValue: true, dataLabelPosition: "outEnd", dataLabelFontFace: "+mn-lt", dataLabelFontSize: 14, dataLabelColor: INK,
  catAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 13, catAxisLabelColor: INK, catAxisLineShow: false,
  valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false,
  showTitle: true, title: "Koszt roczny w tys. zł netto", titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: MUTED, catAxisOrientation: "maxMin",
});
card(s, X + 7.9, 1.8, 3.99, 4.4, { fill: CORAL });
head(s, "Co z tego wynika", X + 8.2, 2.05, 3.4, { color: WHITE, fontSize: 21 });
txt(s, [
  { text: "Na poziomie podstawowym ceny są prawie równe — ok. 45 tys. zł rocznie.", options: { breakLine: true } },
  { text: "Różnicę robią miejsca dla zaawansowanych użytkowników i to, czy WiK ma już Microsoft 365.", options: { breakLine: true } },
  { text: "Rzadko opłaca się kupić wszystko wszystkim." },
], X + 8.2, 2.65, 3.4, 3.4, { color: WHITE, fontSize: 15, paraSpaceAfter: 10 });
footnote(s);
s.addNotes("Wyliczenia: 50 × 20 × 12 = 12 000 USD ≈ 44 tys. zł; 50 × 21 × 12 = 12 600 USD ≈ 47 tys. zł; 50 × 30 × 12 = 18 000 USD ≈ 67 tys. zł; 40 × 20 × 12 + 10 × 100 × 12 = 21 600 USD ≈ 80 tys. zł. Copilot wymaga licencji Microsoft 365 (koszt pakietu nie jest tu wliczony — WiK najpewniej już go płaci). Claude Team wymaga tylko kont firmowych.");

// ---------- 10. Realny miks ----------
s = content("Przykład WiK", "Rozsądny miks dla WiK — licencje pod role", "Przykład WiK");
const mx = [
  ["Kadra i biuro", "Microsoft Copilot Business", "50 os.", "12 600 USD"],
  ["IT i analitycy", "Claude Team: 8 Standard + 2 Premium", "10 os.", "4 320 USD"],
  ["Komunikacja", "Gamma Team", "5 os.", "1 200 USD"],
  ["Prawo, zakupy, energia", "Perplexity Enterprise Pro", "5 os.", "2 000 USD"],
  ["Grafiki do komunikatów", "Nano Banana przez API", "ok. 200 / mies.", "100 USD"],
];
const mt = [[th("Kto"), th("Narzędzie"), th("Ile"), th("Rocznie")]];
mx.forEach((r, i) => {
  const f = { fill: { color: i % 2 === 0 ? PINK : WHITE } };
  mt.push([{ text: r[0], options: Object.assign({ bold: true, fontFace: HEAD }, f) }, { text: r[1], options: f }, { text: r[2], options: f }, { text: r[3], options: Object.assign({ align: "right" }, f) }]);
});
s.addTable(mt, { x: X, y: 1.75, w: 8.3, colW: [2.3, 3.2, 1.3, 1.5], rowH: 0.66, fontFace: BODY, fontSize: 14, color: INK, valign: "middle",
  margin: [0, 0.15, 0, 0.15], border: { type: "solid", pt: 1.5, color: BG } });
card(s, X + 8.5, 1.75, 3.39, 3.96, { fill: CORAL });
txt(s, "Razem rocznie", X + 8.8, 2.0, 3.0, 0.4, { color: WHITE, fontSize: 16 });
txt(s, "ok. 75 tys. zł", X + 8.8, 2.45, 3.0, 0.8, { fontFace: HEAD, fontSize: 34, color: WHITE });
txt(s, "20 220 USD netto", X + 8.8, 3.25, 3.0, 0.4, { color: WHITE, fontSize: 15 });
txt(s, "ok. 125 zł na osobę miesięcznie", X + 8.8, 4.0, 3.0, 0.9, { fontFace: HEAD, fontSize: 18, color: WHITE });
txt(s, "Wszyscy dostają jedno główne narzędzie. Narzędzia specjalistyczne — tylko tam, gdzie oszczędzają godziny pracy.", X, 6.0, W, 0.6, { fontSize: 16, color: MUTED });
footnote(s);
s.addNotes("Wyliczenia: Copilot Business 50 × 21 × 12 = 12 600; Claude 8 × 20 × 12 + 2 × 100 × 12 = 1 920 + 2 400 = 4 320; Gamma 5 × 20 × 12 = 1 200; Perplexity 5 × 400 = 2 000; Nano Banana ok. 200 obrazów × 0,04 USD × 12 ≈ 100. Razem 20 220 USD ≈ 74,8 tys. zł, na 50 osób ok. 1 500 zł rocznie = 125 zł miesięcznie. To przykład do dyskusji, nie rekomendacja zakupowa — liczby osób dopasować do WiK.");

// ---------- 11. Hurtownia — schemat ----------
pres.addSection({ title: "Hurtownia danych" });
s = content("Infrastruktura", "Hurtownia danych w chmurze: 5 systemów, 2 TB", "Hurtownia danych");
const src = ["System rozliczeń z klientami", "ERP — finanse i kadry", "GIS — mapa sieci", "Zlecenia i awarie", "Odczyty wodomierzy"];
src.forEach((t, i) => {
  const y = 1.75 + i * 0.86;
  card(s, X, y, 3.4, 0.68, { fill: WHITE, r: 0.1 });
  txt(s, t, X + 0.2, y, 3.0, 0.68, { fontSize: 15, valign: "middle" });
  arrow(s, X + 3.45, y + 0.34, X + 4.55, 3.89);
});
card(s, X + 4.6, 2.65, 2.9, 2.48, { fill: CORAL });
txt(s, "Hurtownia danych", X + 4.8, 2.85, 2.5, 0.45, { fontFace: HEAD, fontSize: 19, color: WHITE });
txt(s, "2 TB", X + 4.8, 3.35, 2.5, 0.85, { fontFace: HEAD, fontSize: 44, color: WHITE });
txt(s, "ładowanie raz na dobę, historia z 10 lat", X + 4.8, 4.25, 2.5, 0.7, { fontSize: 14, color: WHITE });
const dst = [["Raporty Power BI", "dla zarządu i rady nadzorczej"], ["Pytania do danych", "asystent AI odpowiada na podstawie hurtowni"], ["Modele ML", "np. predykcja awarii rur"]];
dst.forEach((d, i) => {
  const y = 1.85 + i * 1.45;
  arrow(s, X + 7.55, 3.89, X + 8.45, y + 0.55);
  card(s, X + 8.5, y, 3.39, 1.15);
  head(s, d[0], X + 8.7, y + 0.15, 3.0, { fontSize: 17 });
  txt(s, d[1], X + 8.7, y + 0.55, 3.0, 0.55, { fontSize: 14 });
});
txt(s, "AI jest tak dobre, jak dane pod nim. Hurtownia to fundament — omawiany w Dniu 1 w bloku o danych.", X, 6.25, W, 0.5, { fontSize: 16, color: MUTED });
s.addNotes("Scenariusz przykładowy, systemy dobrane pod typowe wodociągi. Świadomie bez SCADA i telemetrii sieci — te dane wymagają osobnych zabezpieczeń (cyberbezpieczeństwo, Dzień 3). 2 TB to sporo dla danych biurowych: większość objętości to zwykle odczyty wodomierzy i historia zleceń. Na kolejnym slajdzie: ile to kosztuje w dwóch najczęstszych platformach Microsoft/Azure.");

// ---------- 12. Fabric vs Databricks — koszty ----------
s = content("Infrastruktura", "Fabric czy Databricks — rachunek miesięczny", "Hurtownia danych");
const plat = [
  ["Microsoft Fabric", [["Pojemność F8, rezerwacja na rok", "625 USD"], ["Miejsce na dane OneLake, 2 TB", "47 USD"], ["Power BI Pro dla 30 odbiorców", "420 USD"]], "ok. 1 090 USD", "≈ 4,0 tys. zł / mies. · ok. 48 tys. zł / rok"],
  ["Azure Databricks", [["Ładowanie danych z 5 systemów", "135 USD"], ["SQL do raportów, 8 h × 22 dni", "493 USD"], ["Miejsce na dane, 2 TB", "46 USD"], ["Power BI Pro dla 30 odbiorców", "420 USD"], ["Sieć, monitoring, klucze", "50 USD"]], "ok. 1 145 USD", "≈ 4,2 tys. zł / mies. · ok. 51 tys. zł / rok"],
];
plat.forEach((p, i) => {
  const x = X + i * 6.045, w = 5.845;
  card(s, x, 1.75, w, 4.95, i === 1 ? { fill: WHITE } : {});
  head(s, p[0], x + 0.35, 1.95, w - 0.7, { fontSize: 22 });
  p[1].forEach((row, j) => {
    const y = 2.55 + j * 0.42;
    txt(s, row[0], x + 0.35, y, w - 2.0, 0.4, { fontSize: 14, valign: "middle" });
    txt(s, row[1], x + w - 1.65, y, 1.3, 0.4, { fontSize: 14, valign: "middle", align: "right", bold: true });
  });
  s.addShape(pres.shapes.LINE, { x: x + 0.35, y: 4.75, w: w - 0.7, h: 0, line: { color: EDGE, width: 1 }, objectName: "Separator" });
  txt(s, p[2], x + 0.35, 4.9, w - 0.7, 0.75, { fontFace: HEAD, fontSize: 32, color: CORAL });
  txt(s, p[3], x + 0.35, 5.7, w - 0.7, 0.4, { fontSize: 14, color: MUTED });
});
footnote(s, "Ceny listowe Azure w USD netto, region USA, stan na grudzień 2026 — w regionach europejskich nieco wyższe. Kurs: 1 USD = 3,70 zł. Szacunek do rozmowy, nie wycena.");
s.addNotes("Fabric: pojemność F8 = 8 jednostek CU; płatność godzinowa ok. 1 050 USD miesięcznie, rezerwacja na rok ok. 40% taniej. Poniżej F64 każdy, kto ogląda raporty Power BI, potrzebuje licencji Pro (14 USD). Databricks: od października 2026 tylko poziom Premium; ładowanie ok. 10 DBU dziennie × 0,45 USD; hurtownia SQL serverless 2X-Small = 4 DBU/h × 0,70 USD, wyłącza się sama, gdy nikt nie pyta. Rozmiar pojemności sprawdza się w okresie próbnym — może wyjść F16. Wniosek: koszt chmury jest podobny, ok. 50 tys. zł rocznie.");

// ---------- 13. Fabric vs Databricks — wybór ----------
s = content("Infrastruktura", "Co wybrać? Zależy od ludzi, nie od ceny", "Hurtownia danych");
const cmp = [
  ["Microsoft Fabric", ["Jedna usługa, jedna faktura, blisko Power BI i Microsoft 365", "Stała pojemność — płacimy także w nocy, chyba że ją wstrzymamy", "Łatwiejszy start dla małego zespołu analityków"], "Gdy: WiK pracuje w Microsoft 365, a głównym celem są raporty."],
  ["Azure Databricks", ["Płacimy za faktyczne użycie, wyłącza się sam", "Mocniejszy w inżynierii danych i uczeniu maszynowym", "Wymaga ludzi znających Pythona i SQL"], "Gdy: w planach są modele ML, np. predykcja awarii, i jest zespół danych."],
];
cmp.forEach((c, i) => {
  const x = X + i * 6.045, w = 5.845;
  card(s, x, 1.75, w, 3.9, i === 1 ? { fill: WHITE } : {});
  head(s, c[0], x + 0.35, 1.95, w - 0.7, { fontSize: 22 });
  txt(s, c[1].map((t, j) => ({ text: t, options: { bullet: { indent: 18 }, breakLine: j < c[1].length - 1 } })), x + 0.35, 2.55, w - 0.7, 2.0, { fontSize: 15, paraSpaceAfter: 8 });
  txt(s, c[2], x + 0.35, 4.6, w - 0.7, 0.9, { fontSize: 15, bold: true });
});
card(s, X, 5.9, W, 0.8, { fill: CORAL, r: 0.06 });
txt(s, "Chmura kosztuje ok. 50 tys. zł rocznie. Jeden etat inżyniera danych to ok. 250–300 tys. zł — to on jest największym kosztem.", X + 0.3, 5.9, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
s.addNotes("Obie platformy mogą czytać te same pliki (format Delta) — wybór nie zamyka drogi. Dla zarządu ważniejsze pytanie: kto u nas będzie utrzymywał hurtownię — własny zespół czy firma zewnętrzna? Koszt etatu: ok. 20–25 tys. zł miesięcznie kosztu pracodawcy (szacunek rynkowy, do weryfikacji).");

// ---------- 14. Chmura czy własny serwer ----------
pres.addSection({ title: "Chmura czy serwer" });
s = content("Infrastruktura", "Chmura czy własny serwer z AI?", "Chmura czy serwer");
const cs = [
  ["Chmura", "opłata miesięczna", ["Najmocniejsze modele (Claude, GPT, Gemini)", "Start w kilka dni, bez zakupu sprzętu", "Dane przetwarzane u dostawcy — region UE, umowa powierzenia"]],
  ["Własny serwer", "150–300 tys. zł na start", ["Serwer z 2 kartami GPU + prąd + administrator", "Modele otwarte: Bielik, Llama — słabsze od najlepszych", "Dane nie opuszczają WiK; sprzęt wymienia się co 3–5 lat"]],
];
cs.forEach((c, i) => {
  const x = X + i * 6.045, w = 5.845;
  card(s, x, 1.75, w, 3.85, i === 1 ? { fill: WHITE } : {});
  head(s, c[0], x + 0.35, 1.95, w - 0.7, { fontSize: 22 });
  txt(s, c[1], x + 0.35, 2.45, w - 0.7, 0.6, { fontFace: HEAD, fontSize: 26, color: CORAL });
  txt(s, c[2].map((t, j) => ({ text: t, options: { bullet: { indent: 18 }, breakLine: j < c[2].length - 1 } })), x + 0.35, 3.2, w - 0.7, 2.2, { fontSize: 15, paraSpaceAfter: 8 });
});
card(s, X, 5.85, W, 0.85, { fill: CORAL, r: 0.06 });
txt(s, [{ text: "Dla WiK: ", options: { bold: true } }, { text: "chmura do pracy biurowej, a dane o sieci i SCADA — tylko w systemach wewnętrznych. Własny serwer dopiero przy konkretnym, sprawdzonym zastosowaniu." }],
  X + 0.3, 5.85, W - 0.6, 0.85, { color: WHITE, fontSize: 16, valign: "middle" });
s.addNotes("Kwota za serwer to rząd wielkości (serwer z dwiema kartami klasy L40S / H100 kosztuje od ok. 150 do ponad 300 tys. zł). Do tego: prąd i chłodzenie, administrator, aktualizacje modeli. Model otwarty na własnym serwerze nie dorówna najlepszym modelom w chmurze, ale dla prostych zadań (klasyfikacja, streszczenia) może wystarczyć. Wodociągi to podmiot kluczowy — decyzja o tym, gdzie trafiają dane, łączy się z wymogami cyberbezpieczeństwa (Dzień 3).");

// ---------- 15. Ukryte koszty ----------
pres.addSection({ title: "Ukryte koszty" });
s = content("Ukryte koszty", "Czego nie widać na fakturze", "Ukryte koszty");
card(s, X, 1.75, W, 1.0, { fill: CORAL, r: 0.1 });
txt(s, [{ text: "Widać:  ", options: { bold: true } }, { text: "licencje ok. 75 tys. zł + hurtownia w chmurze ok. 50 tys. zł rocznie" }], X + 0.35, 1.75, W - 0.7, 1.0, { color: WHITE, fontSize: 17, valign: "middle" });
txt(s, "Pod wodą:", X, 2.95, W, 0.4, { fontFace: HEAD, fontSize: 17, color: MUTED });
const hid = [
  ["Wdrożenie", "Połączenie 5 systemów z hurtownią: zwykle kilka miesięcy pracy firmy zewnętrznej."],
  ["Jakość danych", "Poprawki błędów w danych źródłowych — praca ludzi z działów, nie IT."],
  ["Szkolenia i czas", "Godziny nauki każdej osoby. Bez nich licencja leży nieużywana."],
  ["Administracja", "Nadawanie uprawnień, konektory, kontrola zużycia, wyłączanie nieużywanych kont."],
  ["Bezpieczeństwo", "Polityka AI, przegląd dostawców, wymogi dla podmiotu kluczowego."],
  ["Zgodność z AI Act", "Dokumentacja i nadzór nad systemami wysokiego ryzyka — więcej w bloku C."],
];
hid.forEach((h, i) => {
  const col = i % 3, row = Math.floor(i / 3), w = 3.83, x = X + col * 4.03, y = 3.45 + row * 1.65;
  card(s, x, y, w, 1.45, row === 0 ? {} : { fill: WHITE });
  head(s, h[0], x + 0.25, y + 0.15, w - 0.5, { fontSize: 17 });
  txt(s, h[1], x + 0.25, y + 0.55, w - 0.5, 0.85, { fontSize: 14 });
});
s.addNotes("Przekaz dla zarządu: budżet AI to licencje + dane + ludzie + bezpieczeństwo. Licencje i chmura to często mniej niż połowa całkowitego kosztu w pierwszym roku. Pytanie do sali: który z tych kosztów w WiK byłby najwyższy? (Zwykle wdrożenie i jakość danych.)");

// ---------- 16. Ćwiczenie ----------
pres.addSection({ title: "Ćwiczenie" });
s = content("Ćwiczenie · 5 min", "Policz budżet AI na rok", "Ćwiczenie");
card(s, X, 1.75, 7.2, 4.4, { fill: WHITE });
head(s, "Zarząd chce dać AI 50 osobom", X + 0.35, 1.95, 6.5, { fontSize: 20 });
const grp = [["10", "kierownicy działów — maile, notatki, pisma"], ["35", "pracownicy biura i obsługi klienta"], ["5", "IT i analitycy — automatyzacja raportów"]];
grp.forEach((g, i) => {
  const y = 2.6 + i * 0.9;
  circleNum(s, g[0], X + 0.35, y, 0.6, CORAL, WHITE);
  txt(s, g[1], X + 1.15, y, 5.7, 0.6, { fontSize: 16, valign: "middle" });
});
txt(s, "Ceny: Copilot Business 21 USD, Claude Team 20 / 100 USD. Kurs 3,70 zł.", X + 0.35, 5.4, 6.5, 0.5, { fontSize: 14, color: MUTED });
card(s, X + 7.45, 1.75, 4.44, 4.4, { fill: CORAL });
head(s, "Wasze zadanie", X + 7.75, 1.95, 3.9, { color: WHITE, fontSize: 20 });
txt(s, [
  { text: "Wybierzcie narzędzie dla każdej grupy.", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Policzcie koszt roczny w złotych.", options: { bullet: { type: "number" }, breakLine: true } },
  { text: "Dopiszcie 2 koszty, których nie ma na fakturze.", options: { bullet: { type: "number" } } },
], X + 7.75, 2.6, 3.9, 3.3, { color: WHITE, fontSize: 16, paraSpaceAfter: 12 });
s.addNotes("Klucz (jeden z poprawnych wariantów): 45 osób Copilot Business: 45 × 21 × 12 = 11 340 USD; 5 osób Claude Team Premium: 5 × 100 × 12 = 6 000 USD; razem 17 340 USD ≈ 64 tys. zł. Wariant tańszy: IT na Claude Standard: 5 × 20 × 12 = 1 200 → razem 12 540 USD ≈ 46 tys. zł. Wariant „wszyscy Claude Standard”: 50 × 20 × 12 = 12 000 USD ≈ 44 tys. zł. Ukryte koszty: szkolenia, administracja, polityka AI, czas wdrożenia, kontrola zużycia. Nie ma jednej dobrej odpowiedzi — liczy się uzasadnienie wyboru.");

// ---------- 17. Zapamiętaj ----------
pres.addSection({ title: "Podsumowanie" });
s = pres.addSlide({ masterName: "KORAL", sectionTitle: "Podsumowanie" });
s.addText("Zapamiętaj", { placeholder: "title" });
["Licencja to 20–40 USD na osobę miesięcznie. Kupujemy pod role, nie wszystkim po równo.",
  "Hurtownia danych w chmurze to ok. 4 tys. zł miesięcznie. Droższa jest praca ludzi przy wdrożeniu.",
  "Budżet AI = licencje + dane + ludzie + bezpieczeństwo. Ceny sprawdzamy przed każdą decyzją."].forEach((t, i) => {
  const y = 2.08 + i * 1.39;
  circleNum(s, i + 1, X, y, 0.62, WHITE, CORAL);
  txt(s, t, X + 1.0, y, 10.8, 0.62, { color: WHITE, fontSize: 19, valign: "middle" });
});
s.addNotes("Przejście do bloku C (AI Act): część kosztów, o których mówiliśmy — dokumentacja i nadzór — wynika wprost z przepisów.");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
