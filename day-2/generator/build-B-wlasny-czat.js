// Generator: Dzień 2, blok B — slajdy „Własny czat AI”: serwer w WiK, API (min / średnia / doskonała), karta w chmurze.
// Wynik wstawiany do day-2-wik-B-koszty-i-infrastruktura.pptx po slajdzie „Dane decydują, gdzie jest AI”.
// Ceny sprawdzone 14.12.2026: Azure Retail Prices API, cenniki Google Cloud (Partner Models, Gemini, accelerator-optimized VM),
// ranking redai.pl (11.2026), karta modelu gpt-oss-120b. Kurs 3,70 zł/USD, ceny netto.
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "B-wlasny-czat.pptx");

const BG = "FBF3ED", INK = "181818", CORAL = "F66A53", PINK = "FCD5CF",
  EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF", DARK = "B8483A", GREEN = "4E7D57", AMBER = "B9801A";
const HEAD = "Geologica SemiBold", BODY = "Karla";
const THEME = {
  name: "WiK Dzien 1", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG, accent1: CORAL, accent2: PINK, accent3: EDGE,
    accent4: DARK, accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: DARK },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
const X = 0.72, W = 11.89;
const SEC = "Własny czat AI";

pres.defineSlideMaster({
  title: "TRESC", background: { color: BG },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});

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
    line: { color: o.line || (fill === CORAL || fill === DARK ? fill : EDGE), width: 0.75 }, rectRadius: o.r ?? 0.14, objectName: o.name || "Karta" });
}
function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({ x, y, w, h, fontFace: BODY, fontSize: 15, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 4 }, o));
}
function head(s, text, x, y, w, o = {}) {
  txt(s, text, x, y, w, o.h || 0.4, Object.assign({ fontFace: HEAD, fontSize: 19, color: INK }, o));
}
function bar(s, y, h, text) {
  card(s, X, y, W, h, { fill: CORAL, r: 0.06 });
  txt(s, text, X + 0.3, y, W - 0.6, h, { color: WHITE, fontSize: 16, valign: "middle" });
}
function footnote(s, text) { txt(s, text, X, 6.92, W, 0.3, { fontSize: 10, color: MUTED }); }
function bullets(list, o = {}) { return list.map((t, j) => ({ text: t, options: Object.assign({ bullet: { indent: 16 }, breakLine: j < list.length - 1 }, o) })); }
function pill(s, text, x, y, w, fill) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.4, fill: { color: fill }, line: { color: fill }, rectRadius: 0.08, objectName: "Poziom" });
  s.addText(text, { x, y, w, h: 0.4, fontFace: HEAD, fontSize: 13, color: WHITE, align: "center", valign: "middle", margin: 0, isTextBox: true });
}
function arrow(s, x1, y1, x2, y2) {
  s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1) || 0.001, h: Math.abs(y2 - y1) || 0.001,
    flipV: y2 < y1, line: { color: CORAL, width: 2.25, endArrowType: "triangle" }, objectName: "Strzałka" });
}
const chartBase = (title) => ({
  barDir: "bar", chartColors: [CORAL], barGapWidthPct: 55,
  showValue: true, dataLabelPosition: "outEnd", dataLabelFontFace: "+mn-lt", dataLabelFontSize: 14, dataLabelColor: INK,
  catAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 13, catAxisLabelColor: INK, catAxisLineShow: false,
  valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false,
  showTitle: true, title, titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: MUTED, catAxisOrientation: "maxMin",
});

pres.addSection({ title: SEC });

// ---------- 1. Trzy drogi ----------
let s = content("Własny czat AI", "Własny czat AI dla WiK: trzy drogi");
[["Serwer w WiK", "Model działa na naszym sprzęcie w serwerowni. Dane nie wychodzą z firmy.", "100–200 tys. zł", "jednorazowo + prąd i administrator", PINK],
 ["Karta w chmurze", "Wynajmujemy serwer z kartą graficzną w Azure lub Google. Płacimy za godziny pracy.", "4–13 tys. zł", "miesięcznie", WHITE],
 ["API za tokeny", "Korzystamy z modelu dostawcy. Płacimy tylko za zadane pytania.", "100–2 900 zł", "miesięcznie, dla 100 osób", PINK]].forEach((m, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.75, h = 3.95;
  card(s, x, y, w, h, { fill: m[4] });
  head(s, m[0], x + 0.3, y + 0.3, w - 0.6, { fontSize: 22 });
  txt(s, m[1], x + 0.3, y + 0.9, w - 0.6, 1.3, { fontSize: 15 });
  txt(s, m[2], x + 0.3, y + 2.4, w - 0.6, 0.65, { fontFace: HEAD, fontSize: 30, color: CORAL });
  txt(s, m[3], x + 0.3, y + 3.1, w - 0.6, 0.6, { fontSize: 14, color: MUTED });
});
bar(s, 5.95, 0.8, "Pytanie dla zarządu nie brzmi „ile kosztuje AI”, tylko „gdzie mogą trafić nasze dane”.");
footnote(s, "Ceny netto, kurs 1 USD = 3,70 zł, stan na 14.12.2026 — szczegóły na kolejnych slajdach.");
s.addNotes("Trzy sposoby na własny czat AI, od największej kontroli nad danymi do najniższego kosztu. Ten sam model otwarty (np. gpt-oss-120b) może działać w każdym z trzech wariantów — różni się miejsce, w którym liczą się odpowiedzi, i sposób płacenia.");

// ---------- 2. Jak to działa ----------
s = content("Własny czat AI", "Jak działa czat AI na własnym serwerze");
const boxes = [
  ["Pracownik", "przeglądarka, logowanie kontem Microsoft 365", WHITE],
  ["Open WebUI", "czat jak ChatGPT: historia rozmów, uprawnienia, wgrywanie plików", PINK],
  ["vLLM + model", "Gemma 4 31B na karcie graficznej liczy odpowiedzi", CORAL],
];
const bw = (W - 2 * 0.55) / 3, by = 1.85, bh = 1.75;
boxes.forEach((b, i) => {
  const x = X + i * (bw + 0.55);
  card(s, x, by, bw, bh, { fill: b[2] });
  const c = b[2] === CORAL ? WHITE : INK;
  head(s, b[0], x + 0.25, by + 0.22, bw - 0.5, { fontSize: 19, color: c });
  txt(s, b[1], x + 0.25, by + 0.72, bw - 0.5, 0.95, { fontSize: 14, color: c });
  if (i < 2) arrow(s, x + bw + 0.06, by + bh / 2, x + bw + 0.49, by + bh / 2);
});
const dx = X + bw + 0.55, dy = 4.15;
card(s, dx, dy, bw, 1.6, { fill: WHITE });
head(s, "Dokumenty WiK", dx + 0.25, dy + 0.2, bw - 0.5, { fontSize: 18 });
txt(s, "regulaminy, taryfy, instrukcje — model odpowiada na ich podstawie (RAG)", dx + 0.25, dy + 0.65, bw - 0.5, 0.9, { fontSize: 13.5 });
arrow(s, dx + bw / 2, dy - 0.05, dx + bw / 2, by + bh + 0.08);
const RX = dx + bw + 0.55;
card(s, RX, dy, bw, 1.6, { fill: PINK });
head(s, "Oprogramowanie: 0 zł", RX + 0.25, dy + 0.2, bw - 0.5, { fontSize: 18 });
txt(s, "vLLM, Open WebUI i model są open source. Płacimy za sprzęt, prąd i ludzi.", RX + 0.25, dy + 0.65, bw - 0.5, 0.9, { fontSize: 13.5 });
txt(s, [{ text: "Dane nie opuszczają serwerowni. ", options: { bold: true } }, { text: "Czat nie łączy się z systemami sterowania (SCADA) — dostaje tylko dokumenty, które sami mu wskażemy." }],
  X, 6.05, W, 0.7, { fontSize: 15 });
s.addNotes("Architektura minimalna: jeden serwer, dwa darmowe programy. vLLM uruchamia model i obsługuje wielu użytkowników naraz; Open WebUI daje okno czatu z logowaniem (można podpiąć Entra ID / Microsoft 365). RAG = model przed odpowiedzią wyszukuje fragmenty dokumentów WiK i odpowiada na ich podstawie — to ogranicza zmyślanie w pytaniach o regulamin i taryfę.");

// ---------- 3. Który model ----------
s = content("Własny czat AI", "Który model otwarty najlepiej pisze po polsku");
s.addChart(pres.charts.BAR, [{ name: "Średnia ocena 0–10", labels: ["Gemma 4 31B (Google)", "Gemma 4 26B-A4B (Google)", "Muse Glimmer 30B (Meta)", "Gemma 4 12B (Google)", "Qwen 3.6 27B (Alibaba)", "Mistral Small 3.2 24B"], values: [8.77, 7.90, 7.66, 7.25, 6.90, 6.10] }],
  Object.assign({ x: X, y: 1.7, w: 7.6, h: 4.9, valAxisMaxVal: 10, valAxisMinVal: 0, dataLabelFormatCode: "0.00" }, chartBase("Średnia ocena 0–10 w 20 zadaniach po polsku")));
card(s, X + 7.9, 1.8, 3.99, 4.75, { fill: CORAL });
head(s, "Rekomendacja: Gemma 4 31B", X + 8.2, 2.02, 3.45, { color: WHITE, fontSize: 19, h: 0.75 });
txt(s, bullets(["Najlepsza po polsku: 9,8/10 w kategorii „język polski”", "Słabsza w prawie i urzędach (6,8) — pytania o regulamin tylko z dokumentami", "Drugi kandydat: gpt-oss-120b (OpenAI, licencja Apache 2.0, mieści się na jednej karcie 80 GB)", "Przed wdrożeniem sprawdzić licencję modelu"]),
  X + 8.2, 2.85, 3.45, 3.6, { color: WHITE, fontSize: 14, paraSpaceAfter: 7 });
footnote(s, "Źródło: redai.pl, ranking 150 otwartych modeli po polsku, 11.2026. W teście nie było modeli komercyjnych (Copilot, Claude, Gemini).");
s.addNotes("Ranking: 150 modeli, 20 poleceń po polsku w 10 kategoriach, każdy model na jednej karcie RTX 5090. Polskie modele (Bielik, PLLuM) pominięte świadomie. Wniosek: model ok. 30 mld parametrów od Google'a dziś najlepiej pisze po polsku spośród tych, które zmieszczą się na jednej karcie. Porównania z Copilotem i Claude nie ma — w pilotażu warto puścić 20 typowych zadań WiK przez oba narzędzia.");

// ---------- 4. Serwer w WiK ----------
s = content("Własny czat AI · serwer", "Serwer w WiK: wariant minimalny i do 200 tys. zł");
const SV = [
  ["Minimum", "ok. 100–130 tys. zł", WHITE, INK,
    ["1 × karta NVIDIA RTX PRO 6000 (96 GB): 55–67 tys. zł", "reszta serwera: ok. 40–60 tys. zł", "Gemma 4 31B z zapasem na wielu użytkowników", "Brak zapasu: awaria karty = czat nie działa"]],
  ["Do 200 tys. zł", "ok. 190 tys. zł", CORAL, WHITE,
    ["2 × RTX PRO 6000 w wersji serwerowej: ok. 138 tys. zł", "serwer rack, 256–512 GB RAM, dyski NVMe, 2 zasilacze: 50–60 tys. zł", "ok. 2 razy więcej użytkowników naraz", "awaria jednej karty — czat dalej działa", "dwa modele naraz: czat + dokumenty i skany"]],
];
SV.forEach((v, i) => {
  const w = 5.84, x = X + i * (w + 0.21), y = 1.72, h = 3.95;
  card(s, x, y, w, h, { fill: v[2] });
  head(s, v[0], x + 0.35, y + 0.28, w - 0.7, { fontSize: 21, color: v[3] });
  txt(s, v[1], x + 0.35, y + 0.78, w - 0.7, 0.7, { fontFace: HEAD, fontSize: 32, color: v[3] === WHITE ? WHITE : CORAL });
  txt(s, bullets(v[4]), x + 0.35, y + 1.6, w - 0.6, 2.25, { fontSize: 15, color: v[3], paraSpaceAfter: 5 });
});
card(s, X, 5.85, W, 0.85, { fill: PINK, r: 0.06 });
txt(s, [{ text: "Co roku dochodzi: ", options: { bold: true } }, { text: "prąd ok. 8–15 tys. zł  ·  administrator (część etatu) — największy koszt ukryty  ·  oprogramowanie 0 zł" }],
  X + 0.3, 5.85, W - 0.6, 0.85, { fontSize: 15, valign: "middle" });
footnote(s, "Karta: cennik NVIDIA 16–18,7 tys. USD (12.2026). Reszta serwera i prąd — szacunek, potrzebna oferta dostawcy. Ceny netto, kurs 3,70 zł.");
s.addNotes("Ceny kart RTX PRO 6000 wzrosły w 2026 r. prawie dwukrotnie (premiera 2025: ok. 8,6 tys. USD; dziś 16 tys. USD wersja stacjonarna, ok. 18,7 tys. USD wersja serwerowa z chłodzeniem pasywnym). Liczbę użytkowników naraz trzeba zmierzyć w pilotażu — zależy od długości rozmów i dokumentów. Wariant do 200 tys. zł kupujemy dla ciągłości działania, nie tylko dla mocy.");

// ---------- 5. API: min / średnia / doskonała ----------
s = content("Własny czat AI · API", "API: wersja minimalna, średnia i doskonała");
const API = [
  ["Minimalna", GREEN, "gpt-oss-120b", "model otwarty OpenAI", "Google 0,09 / 0,36\nAzure (dane w UE) 0,165 / 0,66", "16–29 USD", "ok. 60–110 zł miesięcznie",
    "Pisma, streszczenia, proste pytania. Ten sam model, który zmieści się na własnym serwerze.", WHITE],
  ["Średnia", AMBER, "Gemini 3.8 Flash", "Google", "0,75 / 3,75 do 31.12.2026\n1,50 / 7,50 od 2027 r.", "150–300 USD", "ok. 550–1 100 zł miesięcznie",
    "Szybki model komercyjny: długie dokumenty, analizy, bardzo dobra polszczyzna.", PINK],
  ["Doskonała", DARK, "GPT-5 / Claude Opus 5.5", "Azure / Anthropic", "GPT-5: 1,25 / 10\nOpus 5.5: 4 / 20", "330–790 USD", "ok. 1 200–2 900 zł miesięcznie",
    "Najwyższa jakość: złożone analizy, rozumowanie, praca z plikami i kodem.", WHITE],
];
API.forEach((a, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 1.68, h = 4.25;
  card(s, x, y, w, h, { fill: a[8] });
  pill(s, a[0], x + 0.28, y + 0.25, 1.55, a[1]);
  head(s, a[2], x + 0.28, y + 0.8, w - 0.5, { fontSize: 17, h: 0.4 });
  txt(s, a[3], x + 0.28, y + 1.2, w - 0.5, 0.3, { fontSize: 12.5, color: MUTED });
  txt(s, a[4], x + 0.28, y + 1.55, w - 0.5, 0.6, { fontSize: 12.5 });
  txt(s, a[5], x + 0.28, y + 2.2, w - 0.5, 0.6, { fontFace: HEAD, fontSize: 28, color: CORAL });
  txt(s, a[6], x + 0.28, y + 2.78, w - 0.5, 0.3, { fontSize: 13, color: MUTED });
  txt(s, a[7], x + 0.28, y + 3.2, w - 0.5, 0.95, { fontSize: 14 });
});
bar(s, 6.08, 0.68, "Założenie: 100 osób × 20 pytań dziennie × 22 dni = ok. 88 mln tokenów wejścia i 22 mln wyjścia miesięcznie.");
footnote(s, "Ceny w USD za 1 mln tokenów (wejście / wyjście): cenniki Azure i Google Cloud 14.12.2026, Claude — cennik Anthropic. Do tego mała maszyna na okno czatu.");
s.addNotes("Wyliczenie: gpt-oss-120b w Google 88 × 0,09 + 22 × 0,36 = ok. 16 USD; w Azure z danymi w UE (Data Zone) ok. 29 USD. Gemini 3.8 Flash: 148 USD w cenie promocyjnej do końca 2026, ok. 297 USD od 2027. GPT-5 (Azure, globalnie): 110 + 220 = 330 USD. Claude Opus 5.5: 352 + 440 = 792 USD. Zadania wsadowe (batch) w Azure są o 50% tańsze. Wniosek: nawet wersja doskonała kosztuje mniej niż jedna wynajęta karta. Uwaga: w API dane trafiają do dostawcy — wybieramy wariant z danymi w UE i umowę powierzenia.");

// ---------- 6. Karta w chmurze ----------
s = content("Własny czat AI · chmura", "Wynajęta karta graficzna w Azure lub Google");
const thc = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: CORAL }, fontFace: HEAD, fontSize: 13 } });
const GPU = [
  ["Azure NC24ads A100 v4", "A100 80 GB", "Polska Centralna", "4,78 USD", "ok. 3 490 USD", "ok. 2 280 USD"],
  ["Azure NC40ads H100 v5", "H100 94 GB", "Szwecja, Niemcy (brak w Polsce)", "9,07 USD", "ok. 6 620 USD", "ok. 4 970 USD"],
  ["Google g4-standard-48", "RTX PRO 6000 96 GB", "Holandia, Belgia (brak w Warszawie)", "4,95 USD", "ok. 3 610 USD", "ok. 2 490 USD"],
];
const gt = [[thc("Maszyna"), thc("Karta"), thc("Region"), thc("Za godzinę"), thc("Cała doba / mies."), thc("Rezerwacja 1 rok / mies.")]];
GPU.forEach((r, i) => {
  const f = { fill: { color: i % 2 === 0 ? PINK : WHITE } };
  gt.push(r.map((c, k) => ({ text: c, options: Object.assign(k === 0 || k === 4 ? { bold: true, fontFace: HEAD } : {}, k === 4 ? { color: DARK } : {}, f) })));
});
s.addTable(gt, { x: X, y: 1.72, w: W, colW: [2.55, 1.85, 2.6, 1.35, 1.75, 1.79], rowH: [0.5, 0.72, 0.72, 0.72], fontFace: BODY, fontSize: 13.5, color: INK, valign: "middle",
  margin: [0, 0.12, 0, 0.12], border: { type: "solid", pt: 1.5, color: BG } });
[["Tylko w godzinach pracy", "ok. 1 050–1 090 USD", "miesięcznie przy ok. 220 h (maszyna wyłączana na noc i weekendy)", WHITE, INK],
 ["Płacimy za bezczynność", "Maszyna liczy się na godziny, także gdy nikt nie pyta. Wyłączamy ją albo rezerwujemy na rok.", "", PINK, INK],
 ["Gdzie są dane", "W UE, ale karty H100 i RTX PRO 6000 nie są dostępne w polskich regionach.", "", CORAL, WHITE]].forEach((c, i) => {
  const w = 3.83, x = X + i * (w + 0.2), y = 4.75, h = 1.95;
  card(s, x, y, w, h, { fill: c[3] });
  head(s, c[0], x + 0.28, y + 0.2, w - 0.5, { fontSize: 17, color: c[4] });
  if (c[2]) {
    txt(s, c[1], x + 0.28, y + 0.62, w - 0.5, 0.5, { fontFace: HEAD, fontSize: 22, color: CORAL });
    txt(s, c[2], x + 0.28, y + 1.15, w - 0.5, 0.75, { fontSize: 13, color: MUTED });
  } else {
    txt(s, c[1], x + 0.28, y + 0.65, w - 0.5, 1.2, { fontSize: 14.5, color: c[4] });
  }
});
footnote(s, "Ceny Linux, płatność za użycie: Azure Retail Prices API i cennik Google Cloud (accelerator-optimized), 14.12.2026. Kurs 3,70 zł.");
s.addNotes("Na tych maszynach działa ten sam model co na serwerze w WiK (Gemma 4 31B albo gpt-oss-120b mieszczą się na jednej karcie 80–96 GB). Azure: A100 w Polsce Centralnej 4,775 USD/h, rezerwacja roczna 27 343 USD; H100 tylko poza Polską, 9,074 USD/h, rezerwacja 59 616 USD/rok. Google G4: 4,95 USD/h w Holandii i Belgii, przy zobowiązaniu na 3 lata ok. 2,18 USD/h (ok. 1 590 USD/mies.). W regionie Warszawa i Frankfurt G4 nie było w cenniku.");

// ---------- 7. Porównanie ----------
s = content("Własny czat AI · porównanie", "Ile kosztuje miesiąc czatu AI w każdym wariancie");
s.addChart(pres.charts.BAR, [{ name: "zł miesięcznie", labels: ["API — minimalna", "API — średnia", "API — doskonała", "Karta w chmurze, godziny pracy", "Serwer w WiK — minimum", "Serwer w WiK — do 200 tys. zł", "Karta w chmurze, cała doba"], values: [110, 1100, 2900, 3950, 4000, 6300, 12900] }],
  Object.assign({ x: X, y: 1.7, w: 7.7, h: 4.95, dataLabelFormatCode: "# ##0", valAxisMaxVal: 15000, valAxisMinVal: 0 }, chartBase("Koszt miesięczny w zł netto, 100 użytkowników")));
card(s, X + 7.95, 1.8, 3.94, 4.85, { fill: CORAL });
head(s, "Co z tego wynika", X + 8.25, 2.02, 3.4, { color: WHITE, fontSize: 20 });
txt(s, bullets(["API jest najtańsze, dopóki WiK nie ma setek intensywnych użytkowników.", "Własna karta — w serwerowni albo w chmurze — ma sens, gdy dane nie mogą trafić do usługi współdzielonej.", "Serwer za 190 tys. zł to tyle, co ok. 15 miesięcy karty w Azure przez całą dobę."]),
  X + 8.25, 2.6, 3.4, 3.95, { color: WHITE, fontSize: 15, paraSpaceAfter: 10 });
footnote(s, "Serwer rozłożony na 3 lata + prąd, bez pracy administratora. Karta w chmurze: Azure A100 Polska / Google G4. Kurs 3,70 zł.");
s.addNotes("Liczby: API min ok. 29 USD (Azure, dane w UE); średnia ok. 297 USD (Gemini 3.8 Flash od 2027); doskonała ok. 790 USD (Claude Opus 5.5). Karta w chmurze w godzinach pracy ok. 1 070 USD; całą dobę Azure A100 Polska ok. 3 490 USD. Serwer minimum: 115 tys. zł / 36 mies. + ok. 800 zł prądu; do 200 tys.: 190 tys. zł / 36 mies. + ok. 1 000 zł prądu. Pytanie do sali: które dane WiK nie mogą wyjść poza firmę? Od odpowiedzi zależy wybór wariantu — to litera L w TELOS z bloku A.");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
