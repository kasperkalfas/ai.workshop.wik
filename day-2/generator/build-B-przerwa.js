// Generator: Dzień 2, blok B — slajd końcowy „Przerwa i pytania” (styl Dnia 1).
// Wynik wstawiany na koniec day-2-wik-B-koszty-i-infrastruktura.pptx.
const pptxgen = require("pptxgenjs");
const path = require("path");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "B-przerwa.pptx");
const INK = "181818", CORAL = "F66A53", PINK = "FCD5CF", EDGE = "E2BBB5", MUTED = "5A4E4A", WHITE = "FFFFFF", BG = "FBF3ED", DARK = "B8483A";
const HEAD = "Geologica SemiBold", BODY = "Karla";
const THEME = {
  name: "WiK Dzien 1", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: INK, lt1: WHITE, dk2: MUTED, lt2: BG, accent1: CORAL, accent2: PINK, accent3: EDGE,
    accent4: DARK, accent5: "8C7B75", accent6: "D9A79F", hlink: CORAL, folHlink: DARK },
};
const X = 0.72, W = 11.89;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
pres.defineSlideMaster({
  title: "PRZERWA", background: { color: CORAL },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: X, y: 2.0, w: W, h: 1.5, fontFace: HEAD, fontSize: 64, color: WHITE, valign: "bottom", align: "left", margin: 0 }, text: "" } }],
});

pres.addSection({ title: "Przerwa" });
const s = pres.addSlide({ masterName: "PRZERWA", sectionTitle: "Przerwa" });
s.addText("Przerwa i pytania", { placeholder: "title" });
s.addText("Pytania o koszty, licencje, hurtownię danych i własny czat AI — teraz albo w przerwie.",
  { x: X, y: 3.75, w: 9.5, h: 0.9, fontFace: BODY, fontSize: 22, color: WHITE, margin: 0, valign: "top", isTextBox: true });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X, y: 5.35, w: 6.2, h: 0.75, fill: { color: WHITE }, line: { color: WHITE }, rectRadius: 0.1, objectName: "Dalej" });
s.addText([{ text: "Dalej: ", options: { bold: true } }, { text: "AI Act od strony technicznej" }],
  { x: X + 0.3, y: 5.35, w: 5.7, h: 0.75, fontFace: BODY, fontSize: 18, color: INK, margin: 0, valign: "middle", isTextBox: true });
s.addText("Wodociągi i Kanalizacja w Opolu · Dzień 2", { x: X, y: 6.75, w: 7, h: 0.3, fontFace: BODY, fontSize: 11, color: WHITE, margin: 0, isTextBox: true });
s.addNotes("Koniec bloku B. Zbieramy pytania — najczęstsze: czy WiK potrzebuje własnego serwera (zależy od tego, jakie dane nie mogą wyjść poza firmę), ile kosztuje start (licencje pod role, pilotaż 2–3 miesiące), kto to utrzyma. Pytania o przepisy odkładamy do bloku C (AI Act).");

pres.writeFile({ fileName: OUT }).then(async (f) => { await applyTheme(f, THEME); console.log("OK " + f); });
