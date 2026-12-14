// Generator: Dzień 2, blok B — osobne slajdy Gamma i Perplexity z cenami planów (styl jak build-B-koszty.js)
// Wynik zastępuje wspólny slajd „Gamma i Perplexity — tylko dla kilku osób” w day-2-wik-B-koszty-i-infrastruktura.pptx.
const pptxgen = require("pptxgenjs");
const path = require("path");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "B-gamma-perplexity.pptx");

const BG = "FBF3ED", INK = "181818", CORAL = "F66A53", PINK = "FCD5CF",
  EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF";
const HEAD = "Geologica SemiBold", BODY = "Karla";
const THEME = {
  name: "WiK Dzien 1", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG, accent1: CORAL, accent2: PINK, accent3: EDGE,
    accent4: "B8483A", accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: "B8483A" },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
const X = 0.72, W = 11.89;

pres.defineSlideMaster({
  title: "TRESC", background: { color: BG },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 0.86, w: W, h: 0.62, fontFace: HEAD, fontSize: 32, color: INK, valign: "middle", align: "left", margin: 0 }, text: "" } }],
});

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
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: o.line || (fill === CORAL ? CORAL : EDGE), width: 0.75 },
    rectRadius: o.r ?? 0.14, objectName: o.name || "Karta" });
}
function txt(s, text, x, y, w, h, o = {}) {
  s.addText(text, Object.assign({ x, y, w, h, fontFace: BODY, fontSize: 15, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 4 }, o));
}
function head(s, text, x, y, w, o = {}) {
  txt(s, text, x, y, w, o.h || 0.4, Object.assign({ fontFace: HEAD, fontSize: 19, color: INK }, o));
}
function bar(s, y, h, runs) {
  card(s, X, y, W, h, { fill: CORAL, r: 0.06 });
  txt(s, runs, X + 0.3, y, W - 0.6, h, { color: WHITE, fontSize: 16, valign: "middle" });
}
function footnote(s, text) { txt(s, text, X, 6.92, W, 0.3, { fontSize: 10, color: MUTED }); }
function bullets(list) { return list.map((t, j) => ({ text: t, options: { bullet: { indent: 18 }, breakLine: j < list.length - 1 } })); }
async function icon(Comp, color) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const png = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + png.toString("base64");
}

function plans(s, list, hi) {
  const w = (W - 4 * 0.2) / 5, y = 1.75, h = 3.6;
  list.forEach((p, i) => {
    const x = X + i * (w + 0.2), on = i === hi, fg = on ? WHITE : INK;
    card(s, x, y, w, h, on ? { fill: CORAL } : (i % 2 ? { fill: WHITE } : {}));
    head(s, p[0], x + 0.22, y + 0.2, w - 0.4, { fontSize: 17, color: fg, h: 0.65 });
    txt(s, p[1], x + 0.22, y + 0.85, w - 0.4, 0.55, { fontFace: HEAD, fontSize: 26, color: on ? WHITE : CORAL });
    txt(s, p[2], x + 0.22, y + 1.4, w - 0.4, 0.5, { fontSize: 12, color: on ? WHITE : MUTED });
    txt(s, p[3], x + 0.22, y + 1.95, w - 0.4, 1.55, { fontSize: 13, color: fg });
  });
}
(async () => {
  const SEC = "Cennik narzędzi";
  pres.addSection({ title: SEC });

  // ---------- Gamma ----------
  let s = content("System 4", "Gamma — prezentacje z AI, płacimy kredytami", SEC);
  plans(s, [
    ["Free", "0 USD", "400 kredytów na start", "Do wypróbowania. Do 10 slajdów z jednego polecenia, logo Gamma."],
    ["Plus", "9 USD", "za osobę miesięcznie", "1 000 kredytów miesięcznie, bez logo Gamma. Płatność miesięczna: 12 USD."],
    ["Pro", "18 USD", "za osobę miesięcznie", "4 000 kredytów, lepsze modele obrazów, własna szata graficzna. Płatność miesięczna: 25 USD."],
    ["Business", "40 USD", "za osobę miesięcznie (480 USD rocznie)", "10 000 kredytów, logowanie firmowe (SSO). Dane nigdy nie służą do trenowania."],
    ["Enterprise", "wycena", "umowa roczna", "Administracja, audyt, faktura, wspólna pula kredytów."],
  ], 3);
  txt(s, "Kredyty: każda prezentacja i każda poprawka AI zużywa pulę. W Business niewykorzystane przechodzą na kolejny miesiąc.", X, 5.5, W, 0.4, { fontSize: 14, color: MUTED });
  card(s, X, 5.95, W, 0.8, { fill: CORAL, r: 0.06 });
  txt(s, [{ text: "Dla WiK: ", options: { bold: true } }, { text: "3–5 miejsc Business to 1 440–2 400 USD rocznie (ok. 5,3–8,9 tys. zł). Na Plus i Pro wyłączenie trenowania trzeba zaznaczyć samemu." }],
    X + 0.3, 5.95, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
  footnote(s, "Ceny netto w USD przy płatności rocznej (płatność miesięczna do 28% drożej), cennik gamma.app z 14.12.2026. Kurs: 1 USD = 3,70 zł.");
  s.addNotes("Gamma tworzy prezentacje, dokumenty i strony z jednego polecenia. Rozliczenie kredytami: generowanie prezentacji, obrazów i poprawki AI zużywają pulę miesięczną. Ceny z oficjalnego cennika gamma.app (sprawdzone 14.12.2026), za osobę miesięcznie przy płatności rocznej / miesięcznej: Free 0 USD (400 kredytów na start, do 10 slajdów z jednego polecenia, eksport do PDF i PPTX), Plus 9 / 12 USD (1 000 kredytów, bez logo Gamma, do 100 slajdów z polecenia), Pro 18 / 25 USD (4 000 kredytów, lepsze modele obrazów, własna szata graficzna, do 10 własnych domen), Ultra 90 / 100 USD (20 000 kredytów, najnowsze modele — dla WiK niepotrzebny), Business 40 USD (480 USD rocznie za osobę; 10 000 kredytów, wspólna pula kredytów zespołu, SSO, dokumentacja SOC 2, zaawansowana kontrola danych; według centrum pomocy Gamma dane w Business nigdy nie służą do trenowania, a w Pro to opcja do zaznaczenia), Enterprise — wycena (umowa roczna, SCIM, logi audytowe, faktura, zarządzanie API i konektorami). Planu Team w cenniku nie ma. Wyliczenie: 3 × 480 = 1 440 USD; 5 × 480 = 2 400 USD. Dla kogo w WiK: komunikacja, sekretariat zarządu, osoby przygotowujące prezentacje dla rady nadzorczej.");

  // ---------- Perplexity ----------
  s = content("System 5", "Perplexity — wyszukiwanie ze źródłami", SEC);
  plans(s, [
    ["Free", "0 USD", "konto prywatne", "Wyszukiwanie ze źródłami, ograniczone użycie w tygodniu."],
    ["Pro", "20 USD", "miesięcznie (17 USD przy płatności rocznej)", "Deep Research i najlepsze modele. Konto prywatne."],
    ["Max", "200 USD", "miesięcznie (167 USD przy płatności rocznej)", "Najwyższe limity. Dla bardzo intensywnych użytkowników."],
    ["Enterprise Pro", "40 USD", "za osobę miesięcznie (400 USD rocznie)", "Dane nie służą do trenowania, SSO, panel administratora."],
    ["Enterprise Max", "325 USD", "za osobę miesięcznie (3 250 USD rocznie)", "Najwyższe limity w wersji firmowej."],
  ], 3);
  txt(s, "API: wyszukiwanie 5 USD za 1 000 zapytań (tryb szybki 1 USD), do własnych aplikacji i agentów.", X, 5.5, W, 0.4, { fontSize: 14, color: MUTED });
  card(s, X, 5.95, W, 0.8, { fill: CORAL, r: 0.06 });
  txt(s, [{ text: "Dla WiK: ", options: { bold: true } }, { text: "5 miejsc Enterprise Pro to 2 000 USD rocznie (ok. 7,4 tys. zł). Pro i Max to plany prywatne, nie dla danych WiK." }],
    X + 0.3, 5.95, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
  footnote(s, "Ceny netto w USD, stan na grudzień 2026 — sprawdzić przed decyzją. Kurs: 1 USD = 3,70 zł.");
  s.addNotes("Perplexity: wyszukiwarka z odpowiedziami i podanymi źródłami. Plany indywidualne: Free 0 USD (ograniczone użycie tygodniowe), Pro 20 USD miesięcznie lub 17 USD przy płatności rocznej, Max 200 USD miesięcznie lub 167 USD przy płatności rocznej (2 000 USD rocznie). Plany firmowe: Enterprise Pro 40 USD za miejsce miesięcznie albo 400 USD rocznie (ok. 34 USD/mies.), Enterprise Max 325 USD miesięcznie albo 3 250 USD rocznie (ok. 271 USD/mies.). W planach Enterprise dane firmy nie służą do trenowania modeli, jest SSO i administracja. API: Search API 5 USD za 1 000 zapytań, tryb szybki 1 USD; narzędzie wyszukiwania w Agent API 2,50 USD za 1 000 wywołań; model Sonar ok. 0,25 USD (wejście) i 2,50 USD (wyjście) za 1 mln tokenów — stare API Sonar Chat Completions wyłączono 27.09.2026. Wyliczenie: 5 × 400 = 2 000 USD rocznie ≈ 7,4 tys. zł. Dla kogo w WiK: osoby śledzące przepisy, przetargi, ceny energii i chemikaliów. Pytanie do sali: kto w WiK najwięcej szuka w internecie?");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("OK " + OUT);
})();
