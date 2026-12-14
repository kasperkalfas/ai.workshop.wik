// Generator: Dzień 2, blok B — dodatkowe slajdy o sprzęcie i energii (styl jak build-B-koszty.js)
// Wynik wstawiany do day-2-wik-B-koszty-i-infrastruktura.pptx po slajdzie 13 (zastępuje slajd „Chmura czy własny serwer”).
const pptxgen = require("pptxgenjs");
const path = require("path");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require("C:/Users/Kasper/.claude/skills/synced/4bedaede-0639-402f-96c5-68483dc4c46b_fbfc3ef6-fdee-471e-a11e-23116d7f4110/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || path.join(__dirname, "B-sprzet-dodatki.pptx");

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
  const SEC = "Sprzęt i energia";
  pres.addSection({ title: SEC });

  // ---------- A. Chmura ukrywa sprzęt ----------
  let s = content("Sprzęt", "Chmura nie usuwa sprzętu. Chmura go ukrywa", SEC);
  const blocks = [
    [fa.FaMicrochip, "Moc obliczeniowa", "Procesory i karty graficzne. To one liczą odpowiedzi modelu."],
    [fa.FaMemory, "Pamięć operacyjna", "„Dane gorące”: to, na czym model liczy w tej chwili. Szybka, znika po wyłączeniu."],
    [fa.FaDatabase, "Magazyn danych", "„Dane zimne”: pliki, hurtownia, archiwum. Wolniejszy, ale trwały."],
    [fa.FaNetworkWired, "Sieć", "Łączy wszystko. Wolna sieć to drogie karty, które czekają bezczynnie."],
    [fa.FaBolt, "Prąd i chłodzenie", "Każdy serwer to grzałka. Chłodzenie zużywa energię i wodę."],
  ];
  const bw = (W - 4 * 0.2) / 5;
  for (let i = 0; i < blocks.length; i++) {
    const [ic, h, d] = blocks[i];
    const x = X + i * (bw + 0.2), y = 1.75;
    card(s, x, y, bw, 3.45, i === 4 ? { fill: WHITE } : {});
    s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.3, w: 0.75, h: 0.75, fill: { color: CORAL }, line: { color: CORAL }, objectName: "Ikona tło" });
    s.addImage({ data: await icon(ic, WHITE), x: x + 0.42, y: y + 0.47, w: 0.41, h: 0.41, altText: h });
    head(s, h, x + 0.25, y + 1.3, bw - 0.45, { fontSize: 17, h: 0.65 });
    txt(s, d, x + 0.25, y + 1.95, bw - 0.45, 1.4, { fontSize: 14 });
  }
  bar(s, 5.5, 1.0, [
    { text: "W chmurze płacimy za te same klocki, tylko w abonamencie: ", options: { bold: true } },
    { text: "za godziny pracy, gigabajty i przesył danych. Pojemność Fabric F8 to moc obliczeniowa, 2 TB w OneLake to magazyn." },
  ]);
  s.addNotes("Przejście od cennika do sprzętu. Każda usługa AI w chmurze stoi na tych samych pięciu klockach: moc obliczeniowa, pamięć operacyjna, magazyn danych, sieć, prąd i chłodzenie. Dostawca chmury kupuje sprzęt, a my płacimy za jego czas pracy — dlatego rachunek za chmurę zależy od godzin i gigabajtów, a nie tylko od liczby osób. Pytanie do sali: który z tych klocków WiK już ma u siebie? (Serwerownia, sieć, zasilanie awaryjne — ale raczej nie karty graficzne.)");

  // ---------- B. Dlaczego GPU, a nie CPU ----------
  s = content("Sprzęt", "Dlaczego AI liczy na kartach graficznych", SEC);
  const cw = 3.8, cy = 1.75, ch = 3.95;
  // CPU
  card(s, X, cy, cw, ch, { fill: WHITE });
  head(s, "Procesor (CPU)", X + 0.3, cy + 0.2, cw - 0.6);
  txt(s, "4–128 rdzeni", X + 0.3, cy + 0.65, cw - 0.6, 0.55, { fontFace: HEAD, fontSize: 26, color: CORAL });
  for (let r = 0; r < 2; r++) for (let c = 0; c < 4; c++)
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X + 0.3 + c * 0.57, y: cy + 1.4 + r * 0.57, w: 0.45, h: 0.45, fill: { color: CORAL }, line: { color: CORAL }, rectRadius: 0.05, objectName: "Rdzeń CPU" });
  txt(s, "Kilku profesorów matematyki. Każdy rozwiąże trudne zadanie, ale po kolei, jedno po drugim.", X + 0.3, cy + 2.7, cw - 0.6, 1.15, { fontSize: 14 });
  // GPU
  const gx = X + cw + 0.2;
  card(s, gx, cy, cw, ch, { fill: CORAL });
  head(s, "Karta graficzna (GPU)", gx + 0.3, cy + 0.2, cw - 0.6, { color: WHITE });
  txt(s, "tysiące rdzeni", gx + 0.3, cy + 0.65, cw - 0.6, 0.55, { fontFace: HEAD, fontSize: 26, color: WHITE });
  for (let r = 0; r < 8; r++) for (let c = 0; c < 18; c++)
    s.addShape(pres.shapes.RECTANGLE, { x: gx + 0.3 + c * 0.16, y: cy + 1.4 + r * 0.142, w: 0.1, h: 0.09, fill: { color: WHITE }, line: { color: WHITE, width: 0 }, objectName: "Rdzeń GPU" });
  txt(s, "Sala pełna uczniów. Każdy liczy jedno proste mnożenie, ale wszyscy naraz.", gx + 0.3, cy + 2.7, cw - 0.6, 1.15, { fontSize: 14, color: WHITE });
  // Co liczy model
  const mx = gx + cw + 0.2, mw = W - 2 * cw - 0.4;
  card(s, mx, cy, mw, ch);
  head(s, "Co liczy model AI?", mx + 0.3, cy + 0.2, mw - 0.6);
  txt(s, bullets([
    "Bielik 11B: każde słowo odpowiedzi to ok. 22 mld prostych mnożeń i dodawań.",
    "Te działania nie zależą od siebie, więc można je liczyć jednocześnie.",
    "Model musi zmieścić się w pamięci karty: Bielik 11B to ok. 22 GB, po kompresji ok. 7 GB.",
  ]), mx + 0.3, cy + 0.75, mw - 0.6, 3.1, { fontSize: 14, paraSpaceAfter: 9 });
  bar(s, 5.95, 0.8, "Zwykłym programom wystarczy procesor. AI to miliardy prostych działań naraz, dlatego liczy na GPU.");
  s.addNotes("Analogia: procesor to kilku profesorów — każdy szybki i wszechstronny, ale pracują po kolei. Karta graficzna to tysiące uczniów — każdy umie tylko proste działanie, ale wszyscy liczą jednocześnie. Model językowy to w praktyce ogromne mnożenie tabel liczb (macierzy): na każde wygenerowane słowo (token) przypada ok. 2 operacje na każdy parametr modelu, czyli dla Bielika 11B ok. 22 mld operacji. Karty graficzne powstały do gier — liczenia milionów pikseli naraz — i okazało się, że to ten sam rodzaj obliczeń. Pamięć: 11 mld parametrów × 2 bajty = ok. 22 GB; po kwantyzacji Q4 (slajd o wersjach Bielika z Dnia 1) ok. 6–7 GB. Dlatego model trzeba dobrać do karty, a kartę do modelu.");

  // ---------- C. Dlaczego serwer z AI jest drogi ----------
  s = content("Sprzęt", "Dlaczego serwer z AI jest drogi", SEC);
  const chips = [
    ["Procesor (CPU)", "Zwykłe programy: system, Excel, baza danych. Jest w każdym serwerze.", {}],
    ["Karta graficzna (GPU)", "Uruchamianie i trenowanie modeli AI. Standard rynku, głównie NVIDIA.", { fill: CORAL }],
    ["Układ do AI (TPU, NPU)", "Zaprojektowany tylko do AI. TPU w chmurze Google, NPU w nowych laptopach.", { fill: WHITE }],
  ];
  chips.forEach((c, i) => {
    const x = X + i * 4.03, w = 3.83, fg = i === 1 ? WHITE : INK;
    card(s, x, 1.75, w, 1.95, c[2]);
    head(s, c[0], x + 0.3, 1.95, w - 0.6, { color: fg });
    txt(s, c[1], x + 0.3, 2.45, w - 0.6, 1.15, { fontSize: 14, color: fg });
  });
  txt(s, "Z czego składa się koszt własnego serwera AI", X, 3.95, W, 0.4, { fontFace: HEAD, fontSize: 17, color: MUTED });
  const cost = [
    ["Karty GPU", "30–120 tys. zł", "za jedną kartę klasy serwerowej. To największa część ceny."],
    ["Prąd", "ok. 2 kW", "jak czajnik włączony bez przerwy. Ok. 17 tys. zł rocznie."],
    ["Chłodzenie", "+30–50%", "więcej prądu na klimatyzację serwerowni i zasilanie awaryjne."],
    ["Ludzie", "administrator", "aktualizacje modeli, bezpieczeństwo, dyżury."],
  ];
  const tw = (W - 3 * 0.2) / 4;
  cost.forEach((c, i) => {
    const x = X + i * (tw + 0.2), y = 4.45;
    card(s, x, y, tw, 2.25, { fill: WHITE });
    head(s, c[0], x + 0.25, y + 0.18, tw - 0.5, { fontSize: 17 });
    txt(s, c[1], x + 0.25, y + 0.6, tw - 0.5, 0.55, { fontFace: HEAD, fontSize: 22, color: CORAL });
    txt(s, c[2], x + 0.25, y + 1.2, tw - 0.5, 0.95, { fontSize: 14 });
  });
  footnote(s, "Ceny i zużycie orientacyjne, stan na grudzień 2026 — sprawdzić przed decyzją. Prąd liczony po ok. 1 zł/kWh.");
  s.addNotes("CPU, GPU i TPU różnią się przeznaczeniem: CPU do wszystkiego, GPU do obliczeń równoległych (AI, grafika), TPU/NPU tylko do AI. TPU są dostępne głównie w chmurze Google; NPU to małe układy w laptopach i telefonach — do prostych zadań na urządzeniu. Ceny kart (rząd wielkości): NVIDIA L40S ok. 7–10 tys. USD, H100 ok. 25–30 tys. USD za sztukę. Prąd: serwer z 2 kartami pobiera ok. 1,5–2 kW; 2 kW × 8 760 h = ok. 17,5 MWh rocznie, czyli ok. 17 tys. zł przy 1 zł/kWh. Chłodzenie małej serwerowni dokłada zwykle 30–50% (wskaźnik PUE 1,3–1,5). Wniosek: cena zakupu (150–300 tys. zł) to dopiero początek — do tego co roku prąd, chłodzenie i czas administratora.");

  // ---------- D. Dane decydują, gdzie jest AI ----------
  s = content("Infrastruktura", "Dane decydują, gdzie jest AI, a nie odwrotnie", SEC);
  const opts = [
    ["Chmura publiczna", "opłata miesięczna", ["Najmocniejsze modele (Claude, GPT, Gemini)", "Start w kilka dni, bez zakupu sprzętu", "Dane u dostawcy: region UE, umowa powierzenia"], {}],
    ["Hybryda", "propozycja dla WiK", ["Praca biurowa, pisma, analizy: chmura", "Dane o sieci, SCADA i wrażliwe dane klientów: tylko wewnątrz", "AI przy obiekcie dopiero przy sprawdzonym zastosowaniu"], { fill: CORAL }],
    ["Własny serwer", "150–300 tys. zł na start", ["Serwer z 2 kartami GPU + prąd + administrator", "Modele otwarte: Bielik, Llama, słabsze od najlepszych", "Dane nie opuszczają WiK; sprzęt wymienia się co 3–5 lat"], { fill: WHITE }],
  ];
  opts.forEach((o, i) => {
    const x = X + i * 4.03, w = 3.83, fg = i === 1 ? WHITE : INK;
    card(s, x, 1.75, w, 3.95, o[3]);
    head(s, o[0], x + 0.3, 1.95, w - 0.6, { fontSize: 20, color: fg });
    txt(s, o[1], x + 0.3, 2.45, w - 0.6, 0.5, { fontFace: HEAD, fontSize: 19, color: i === 1 ? WHITE : CORAL });
    txt(s, bullets(o[2]), x + 0.3, 3.1, w - 0.6, 2.5, { fontSize: 15, paraSpaceAfter: 8, color: fg });
  });
  card(s, X, 5.9, W, 0.8, { fill: INK, line: INK, r: 0.06 });
  txt(s, [{ text: "Kolejność: ", options: { bold: true } }, { text: "najpierw dzielimy dane na te, które mogą wyjść do chmury, i te, które nie mogą. Dopiero potem wybieramy narzędzie." }],
    X + 0.3, 5.9, W - 0.6, 0.8, { color: WHITE, fontSize: 16, valign: "middle" });
  s.addNotes("Rozszerzenie slajdu „Chmura czy własny serwer” o wariant hybrydowy — dla WiK najbardziej realny. Chmura: najmocniejsze modele, szybki start, dane u dostawcy (region UE, umowa powierzenia). Własny serwer: 150–300 tys. zł na start (serwer z dwiema kartami klasy L40S / H100), do tego prąd, chłodzenie, administrator; modele otwarte dla prostych zadań (klasyfikacja, streszczenia). Hybryda: praca biurowa w chmurze, dane o sieci i SCADA w systemach wewnętrznych. AI przy obiekcie (edge computing) — model działa przy czujniku lub przepompowni, dane nie wychodzą poza obiekt; ma sens dopiero przy konkretnym, sprawdzonym zastosowaniu. Wodociągi to podmiot kluczowy — decyzja o tym, gdzie trafiają dane, łączy się z wymogami cyberbezpieczeństwa (Dzień 3).");

  // ---------- E. AI zużywa prąd i wodę ----------
  s = content("Ukryte koszty", "AI zużywa prąd i wodę", SEC);
  const one = [
    ["ok. 0,3 Wh", "prądu na jedno zwykłe pytanie do czatu"],
    ["ok. 0,3 ml", "wody na chłodzenie, czyli ok. 5 kropli"],
    ["ok. 80 Wh", "godzina filmu w internecie, czyli ok. 250 pytań do czatu"],
  ];
  one.forEach((o, i) => {
    const x = X + i * 2.75, w = 2.6;
    card(s, x, 1.75, w, 1.85, { fill: WHITE });
    txt(s, o[0], x + 0.25, 1.95, w - 0.5, 0.6, { fontFace: HEAD, fontSize: 26, color: CORAL });
    txt(s, o[1], x + 0.25, 2.6, w - 0.5, 0.9, { fontSize: 14 });
  });
  card(s, X, 3.8, 8.1, 1.85);
  head(s, "Skala świata", X + 0.25, 3.95, 3.0, { fontSize: 17 });
  [["415 TWh", "zużyły centra danych w 2024 r., ok. 1,5% prądu na świecie"], ["945 TWh", "prognoza na 2030 r., ponad dwa razy więcej"]].forEach((o, i) => {
    const x = X + 0.25 + i * 3.95;
    txt(s, o[0], x, 4.35, 3.7, 0.55, { fontFace: HEAD, fontSize: 26, color: CORAL });
    txt(s, o[1], x, 4.9, 3.7, 0.7, { fontSize: 14 });
  });
  card(s, X + 8.3, 1.75, 3.59, 3.9, { fill: CORAL });
  head(s, "Skala WiK", X + 8.55, 1.95, 3.1, { color: WHITE, fontSize: 20 });
  txt(s, [
    { text: "50 osób × 30 pytań dziennie przez rok:", options: { breakLine: true } },
    { text: "ok. 120 kWh i ok. 120 l wody", options: { fontFace: HEAD, fontSize: 20, breakLine: true } },
    { text: "To mniej niż miesięczne zużycie prądu w mieszkaniu. Problemem jest skala świata, nie pojedyncza firma." },
  ], X + 8.55, 2.5, 3.1, 3.05, { color: WHITE, fontSize: 15, paraSpaceAfter: 10 });
  card(s, X, 5.85, W, 0.85, { fill: INK, line: INK, r: 0.06 });
  txt(s, [{ text: "Dla wodociągów: ", options: { bold: true } }, { text: "centra danych chłodzi się wodą, najwięcej latem, w szczycie poboru. Agenci i długie zadania zużywają wielokrotnie więcej niż jedno pytanie." }],
    X + 0.3, 5.85, W - 0.6, 0.85, { color: WHITE, fontSize: 15, valign: "middle" });
  footnote(s, "Wartości orientacyjne, deklarowane przez dostawców i IEA — stan na 2025 r.");
  s.addNotes("Liczby: Google (sierpień 2025) — mediana zapytania tekstowego do Gemini 0,24 Wh i 0,26 ml wody; OpenAI (2025) — średnie zapytanie do ChatGPT ok. 0,34 Wh i ok. 0,3 ml wody. Dane deklarowane przez firmy, bez niezależnej weryfikacji; zadania z rozumowaniem, długimi dokumentami i agentami zużywają wielokrotnie więcej. Streaming: IEA szacuje ok. 0,08 kWh za godzinę filmu (dane za 2019 r.) — UWAGA: w materiałach krąży 0,8 kWh, to wartość zawyżona. Centra danych: IEA „Energy and AI” (2025) — 415 TWh w 2024 r., ok. 1,5% światowego zużycia prądu; prognoza 945 TWh w 2030 r. (dla porównania Polska zużywa ok. 170 TWh rocznie). Wyliczenie WiK: 50 × 30 × 22 dni × 12 mies. ≈ 396 tys. zapytań × 0,3 Wh ≈ 120 kWh; wody ≈ 120 l. Woda: większość zużycia to chłodzenie, a pośrednio także produkcja prądu dla centrum danych; lokalnie liczą się szczyty w upały. Most do etyki z Dnia 1 — wymaganie „dobrostan społeczny i środowiskowy”.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("OK " + OUT);
})();
