// Generator: Dzień 2, blok B — slajd „Nano Banana przez API” (styl jak build-B-koszty.js)
// Wynik wstawiany do day-2-wik-B-koszty-i-infrastruktura.pptx po slajdzie 4 (Gemini i Nano Banana).
const pptxgen = require("pptxgenjs");
const path = require("path");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "B-api-gemini.pptx");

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

(async () => {
  const SEC = "Cennik narzędzi";
  pres.addSection({ title: SEC });
  const s = content("System 1 · API", "Jak wywołać Nano Banana przez API", SEC);
  const steps = [
    ["Projekt z płatnościami", "Konto firmowe w Google AI Studio, projekt z włączonymi płatnościami. Bez tego nie ma obrazów."],
    ["Klucz API", "Trzymamy go w zmiennej GEMINI_API_KEY, nigdy w kodzie, mailu ani na czacie."],
    ["Wywołanie", "Model gemini-nano-banana-3 + opis obrazu. Wynik: plik PNG."],
    ["Limit wydatków", "Budżet i alert w Google Cloud, np. przy 50 USD miesięcznie."],
  ];
  steps.forEach((st, i) => {
    const y = 1.75 + i * 1.0;
    s.addShape(pres.shapes.OVAL, { x: X, y: y + 0.05, w: 0.55, h: 0.55, fill: { color: CORAL }, line: { color: CORAL }, objectName: "Numer " + (i + 1) });
    s.addText(String(i + 1), { x: X, y: y + 0.05, w: 0.55, h: 0.55, fontFace: HEAD, fontSize: 18, color: WHITE, align: "center", valign: "middle", margin: 0, isTextBox: true });
    head(s, st[0], X + 0.8, y, 4.7, { fontSize: 17, h: 0.35 });
    txt(s, st[1], X + 0.8, y + 0.36, 4.7, 0.62, { fontSize: 14 });
  });
  const cx = X + 5.9, cw = W - 5.9;
  card(s, cx, 1.75, cw, 3.95, { fill: INK, line: INK });
  txt(s, "Python", cx + 0.3, 1.9, 3, 0.3, { fontSize: 12, color: "D9A79F" });
  const code = [
    "from google import genai",
    "import base64",
    "",
    "client = genai.Client()  # klucz z GEMINI_API_KEY",
    "odp = client.interactions.create(",
    '    model="gemini-nano-banana-3",',
    '    input="Plakat: przerwa w dostawie wody,',
    '           ul. Kwiatowa, 8:00–14:00",',
    ")",
    "obraz = base64.b64decode(odp.output_image.data)",
    'open("komunikat.png", "wb").write(obraz)',
  ];
  txt(s, code.map((l, j) => ({ text: l === "" ? " " : l, options: { breakLine: j < code.length - 1 } })),
    cx + 0.3, 2.25, cw - 0.5, 3.3, { fontFace: "Courier New", fontSize: 13, color: WHITE, paraSpaceAfter: 2 });
  card(s, X, 5.95, W, 0.8, { fill: CORAL, r: 0.06 });
  txt(s, [{ text: "Darmowy klucz to nie oszczędność: ", options: { bold: true } }, { text: "Google uczy się na tych danych, a ludzie mogą je czytać. Do pracy WiK tylko projekt z płatnościami." }],
    X + 0.3, 5.95, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
  footnote(s, "Według dokumentacji Gemini API, stan na grudzień 2026 — nazwy modeli i składnia zmieniają się kilka razy w roku.");
  s.addNotes("Slajd dla zarządu nie jest lekcją programowania — pokazuje, że wywołanie to kilka linijek, a ważne decyzje są organizacyjne: konto firmowe, płatności, klucz, limit. Krok po kroku: 1) aistudio.google.com, logowanie kontem firmowym, utworzenie klucza (aistudio.google.com/api-keys) w projekcie Google Cloud z aktywnym kontem rozliczeniowym. 2) Klucz w zmiennej środowiskowej GEMINI_API_KEY (biblioteka google-genai odczytuje ją sama). Klucz to jak hasło do konta firmowego z kartą płatniczą. 3) Endpoint REST: POST https://generativelanguage.googleapis.com/v1beta/interactions, nagłówek x-goog-api-key. Ceny Nano Banana 3: 1K 0,034 USD, 2K 0,05 USD, 4K 0,11 USD za obraz; tryb wsadowy (Batch) o połowę taniej — dobry do partii grafik generowanych w nocy. 4) Budżet i alerty w Google Cloud Billing. Warunki Gemini API: w usługach bezpłatnych Google wykorzystuje przesłane treści i odpowiedzi do ulepszania produktów, a recenzenci mogą je czytać; w usługach płatnych — nie. Udostępniając aplikację użytkownikom w EOG, wolno korzystać tylko z usług płatnych. Przykład zastosowania w WiK: automatyczna grafika do komunikatu o przerwie w dostawie (most do bloku o narzędziach z Dnia 1). Składnię sprawdzić tydzień przed szkoleniem.");
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("OK " + OUT);
})();
