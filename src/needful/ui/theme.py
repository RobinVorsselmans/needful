"""Huisstijl Kringwinkelstip: kleuren, lettertypes en de nf-*-klassen.

Bron: het prototype (.design/prototype/needful.css). Schermen gebruiken enkel klassen;
elke kleur en maat staat hier.

Stickerkleuren hebben een vaste rol: oranje = kopen, groen = lenen, blauw = huren,
roze = tweedehands. Geel (zon) is van de gebruiker: de stap waar je bent en wat je koos.
"""

from nicegui import ui

# Basis
GROUND = "#F6F7F9"  # achtergrond van elk scherm
CARD = "#FFFFFF"  # kaarten, antwoorden, velden
INK = "#1D2433"  # tekst, donkere knoppen
INK_HOVER = "#2B3550"
SOFT = "#5B6475"  # bijtekst
LINE = "#DFE3EA"  # lijntjes en randen
RING = "#7F899B"  # lege bolletjes, gekozen randen (3:1 op wit)
DASH = "#B9C0CD"  # stippellijnen
DESK = "#E7E9EE"  # rond de gsm-kolom op een breed scherm
MAP = "#E6EAF0"  # achtergrond van de kaart

# Stickerkleuren: kleur, tint (achtergrond) en deep (rand, tekst)
ORANGE, ORANGE_TINT, ORANGE_DEEP = "#FF8A3D", "#FFEFE1", "#B8500B"  # kopen
GREEN, GREEN_TINT, GREEN_DEEP = "#34B27B", "#E4F6ED", "#1B7A50"  # lenen
BLUE, BLUE_TINT, BLUE_DEEP = "#4A9BFF", "#E7F1FF", "#2468C9"  # huren
PINK, PINK_TINT, PINK_DEEP = "#FF6FA5", "#FFEAF2", "#C2336B"  # tweedehands
SUN, SUN_TINT, SUN_DEEP = "#FFC83D", "#FFF6DA", "#9C6E00"  # jouw keuze, de stap
SUN_HOVER = "#FFD666"

# Oude namen: blijven tot hun scherm omgezet is (zie de spec)
PAPER = GROUND  # weg in PR advies
YELLOW = SUN  # weg in PR start/advies
MUTED = SOFT
TIP = SUN_TINT
MINT = GREEN
ROSE = PINK

FONT_FACES = """
@font-face { font-family: Gabarito; font-weight: 500 800; font-display: swap;
  src: url(/static/fonts/Gabarito-Variable.woff2) format('woff2'); }
@font-face { font-family: 'Shantell Sans'; font-weight: 700; font-display: swap;
  src: url(/static/fonts/ShantellSans-Bold.woff2) format('woff2'); }
"""

TOKENS = f"""
:root {{
  --nf-ground: {GROUND}; --nf-card: {CARD}; --nf-ink: {INK}; --nf-ink-hover: {INK_HOVER};
  --nf-soft: {SOFT}; --nf-line: {LINE}; --nf-ring: {RING}; --nf-dash: {DASH};
  --nf-map: {MAP}; --nf-sun-hover: {SUN_HOVER}; --nf-focus: var(--nf-ink);
  --nf-orange: {ORANGE}; --nf-orange-tint: {ORANGE_TINT}; --nf-orange-deep: {ORANGE_DEEP};
  --nf-green: {GREEN}; --nf-green-tint: {GREEN_TINT}; --nf-green-deep: {GREEN_DEEP};
  --nf-blue: {BLUE}; --nf-blue-tint: {BLUE_TINT}; --nf-blue-deep: {BLUE_DEEP};
  --nf-pink: {PINK}; --nf-pink-tint: {PINK_TINT}; --nf-pink-deep: {PINK_DEEP};
  --nf-sun: {SUN}; --nf-sun-tint: {SUN_TINT}; --nf-sun-deep: {SUN_DEEP};
  --nf-radius: 20px;
  --nf-shadow: 0 10px 18px -16px rgba(29, 36, 51, .6);
  --nf-stuck: 0 1px 1.5px rgba(29, 36, 51, .28), 0 3px 6px -3px rgba(29, 36, 51, .38);
  --nf-font: Gabarito, system-ui, sans-serif;
  --nf-hand: 'Shantell Sans', Gabarito, system-ui, sans-serif;
  --nf-hand-s: 20px; --nf-hand-m: 28px; --nf-hand-l: 36px; --nf-hand-xl: 46px;
  --nf-ease: cubic-bezier(.16, 1, .3, 1);
}}
"""

# Nieuw, 1:1 uit het prototype
NEW = """
.nf-c-orange { --c: var(--nf-orange); --tint: var(--nf-orange-tint); --deep: var(--nf-orange-deep); }
.nf-c-green  { --c: var(--nf-green);  --tint: var(--nf-green-tint);  --deep: var(--nf-green-deep); }
.nf-c-blue   { --c: var(--nf-blue);   --tint: var(--nf-blue-tint);   --deep: var(--nf-blue-deep); }
.nf-c-pink   { --c: var(--nf-pink);   --tint: var(--nf-pink-tint);   --deep: var(--nf-pink-deep); }
.nf-c-sun    { --c: var(--nf-sun);    --tint: var(--nf-sun-tint);    --deep: var(--nf-sun-deep); }

html { background: var(--nf-ground); }
body { font: 500 17px/1.4 var(--nf-font); color: var(--nf-ink); -webkit-font-smoothing: antialiased; }
.nicegui-content { padding: 0; }
::selection { background: var(--nf-sun); color: var(--nf-ink); }
:focus-visible { outline: 3px solid var(--nf-focus); outline-offset: 3px; }

.nf-frame {
  width: 100%; max-width: 430px; min-height: 100dvh; margin: 0 auto;
  padding: 28px 24px 30px; box-sizing: border-box; gap: 20px;
}
.nf-brand { font-size: 24px; font-weight: 800; letter-spacing: -0.01em; }
.nf-label { font-size: 15px; color: var(--nf-soft); }
.nf-steps { display: flex; align-items: center; gap: 8px; }
.nf-step { width: 14px; height: 14px; border-radius: 50%; border: 2.5px solid var(--nf-ring); }
.nf-step.is-done { background: var(--nf-sun); border-color: var(--nf-sun-deep); }
.nf-step.is-now { width: 20px; height: 20px; border-width: 3.5px; background: var(--nf-sun); border-color: var(--nf-ink); }
.nf-chip {
  display: inline-flex; align-items: center; gap: 8px; padding: 7px 14px 7px 10px;
  background: var(--nf-card); border: 1.5px solid var(--nf-line); border-radius: 999px;
  font-size: 15px; color: var(--nf-soft);
}

.nf-sticker {
  --r: 8deg;
  display: grid; place-items: center; align-content: center; text-align: center; flex: none;
  width: var(--d, 76px); height: var(--d, 76px); padding: max(8px, calc(var(--d, 76px) * .06));
  border-radius: 50%; background: var(--c, var(--nf-sun));
  color: var(--nf-ink); font-family: var(--nf-hand); font-weight: 700; line-height: 1;
  transform: rotate(var(--r)); box-shadow: var(--nf-stuck);
}
.nf-land { animation: nf-stick .6s var(--nf-ease); }
@keyframes nf-stick {
  0% { transform: rotate(calc(var(--r) - 14deg)) scale(1.3); }
  62% { transform: rotate(calc(var(--r) + 2deg)) scale(.965); }
  100% { transform: rotate(var(--r)) scale(1); }
}
.nf-bump { animation: nf-bump .32s var(--nf-ease); }
@keyframes nf-bump {
  from { transform: rotate(var(--r)) scale(1.07); }
  to { transform: rotate(var(--r)) scale(1); }
}
.nf-sticker-note { display: block; margin-top: 4px; font: 600 max(12px, .42em)/1.1 var(--nf-font); }
.nf-hand-s { font-size: var(--nf-hand-s); }
.nf-hand-m { font-size: var(--nf-hand-m); }
.nf-hand-l { font-size: var(--nf-hand-l); }
.nf-hand-xl { font-size: var(--nf-hand-xl); }

/* Invulveld: wit kaartje met label erboven (Quasar-input zonder eigen rand) */
.nf-field { padding: 4px 18px 6px; background: var(--nf-card); border: 1.5px solid var(--nf-ring);
  border-radius: 18px; box-shadow: var(--nf-shadow); }
.nf-field:focus-within { border-color: var(--nf-ink); outline: 3px solid var(--nf-focus); outline-offset: 2px; }
.nf-field .q-field__label { color: var(--nf-soft); font-size: 17px; }
.nf-field .q-field__native { font-size: 20px; font-weight: 600; color: var(--nf-ink); }

/* Start: het pitchvoorbeeld als blad stickers, en de beloftes */
.nf-sheet { position: relative; width: 100%; height: 214px; }
.nf-sheet .nf-sticker { position: absolute; }
.nf-sheet-buy { --d: 148px; --r: -8deg; left: -4px; top: 30px; }
.nf-sheet-lend { --d: 92px; --r: 6deg; left: 138px; top: 0; }
.nf-sheet-rent { --d: 98px; --r: -5deg; left: 224px; top: 42px; }
.nf-sheet-used { --d: 106px; --r: 9deg; left: 138px; top: 106px; }
.nf-sheet-need { --d: 80px; --r: -10deg; left: 264px; top: 138px; font: 700 15px/1.1 var(--nf-font); }
.nf-promises { gap: 8px 18px; font-size: 15px; color: var(--nf-soft); }
.nf-promise { display: inline-flex; align-items: center; gap: 7px; }
.nf-promise::before {
  content: ""; width: 18px; height: 18px; border-radius: 50%; background: var(--nf-sun)
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231D2433' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4L18 8'/%3E%3C/svg%3E") center / 12px no-repeat;
}
.nf-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.nf-head { position: relative; width: 100%; }
.nf-chip::before { content: ""; width: 10px; height: 10px; border-radius: 50%; background: var(--nf-orange); }
.nf-context { max-width: calc(100% - 100px); margin-top: 18px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.nf-sticker-step { position: absolute; top: 46px; right: 2px; --d: 76px; --r: 9deg; font-size: var(--nf-hand-m); }

/* Antwoorden: één bolletje per antwoord, gevuld = gekozen */
.nf-answer {
  width: 100%; min-height: 68px; padding: 10px 18px; gap: 14px; justify-content: flex-start;
  background: var(--nf-card); color: var(--nf-ink); border: 2px solid transparent;
  border-radius: var(--nf-radius); box-shadow: var(--nf-shadow); font-size: 18px; font-weight: 600;
  text-align: left; transition: background-color .18s var(--nf-ease), border-color .18s var(--nf-ease);
}
.nf-answer:hover { border-color: var(--nf-line); }
.nf-answer:active { transform: scale(.985); }
.nf-dot {
  display: grid; place-items: center; flex: none; width: 30px; height: 30px; border-radius: 50%;
  border: 3px solid var(--c); box-shadow: 0 0 0 1.5px var(--deep); font-size: 16px; line-height: 1;
}
.nf-answer .nf-dot { order: -1; }
.nf-answer .q-btn__content { gap: 14px; flex-wrap: nowrap; justify-content: flex-start; }
.nf-answer.is-chosen { background: var(--tint); border-color: var(--deep); }
.nf-answer.is-chosen .nf-dot { background: var(--c); }
.nf-answer.is-chosen .nf-dot::after { content: "✓"; font-weight: 800; color: var(--nf-ink); animation: nf-stamp .3s var(--nf-ease); }
@keyframes nf-stamp { from { transform: scale(1.8); } to { transform: scale(1); } }
.nf-hint { margin: 0; font-size: 15px; color: var(--nf-soft); }
.nf-num { font-variant-numeric: tabular-nums; }

/* Vraag 2: spreken komt later, de som uitgeschreven, de prijs als sticker */
.nf-voice { display: flex; align-items: center; gap: 14px; }
.nf-fields { display: grid; gap: 10px; width: 100%; }
.nf-sum { display: flex; align-items: center; justify-content: flex-end; gap: 12px; width: 100%; }
.nf-calc { margin-right: auto; padding-left: 4px; font-size: 18px; font-weight: 600; color: var(--nf-soft); overflow-wrap: anywhere; }
.nf-equals { font-size: 36px; font-weight: 800; line-height: 1; }
.nf-sticker-price { --d: 148px; --r: -7deg; margin: -22px 2px 0 0; font-size: var(--nf-hand-l); white-space: nowrap; }
/* Vraag 4: drie bolletjes per criterium; wat je kiest wordt geel */
.nf-crits { display: grid; gap: 12px; width: 100%; }
.nf-crit { padding: 16px; background: var(--nf-card); border-radius: var(--nf-radius); box-shadow: var(--nf-shadow); }
.nf-crit-title { font-size: 17px; font-weight: 700; }
.nf-crit-note { padding-top: 2px; font-size: 15px; color: var(--nf-soft); }
.nf-seg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 12px; width: 100%; box-shadow: none; }
.nf-seg .q-btn {
  min-height: 48px; border: 2px solid var(--nf-line) !important; border-radius: 999px !important;
  background: none; color: var(--nf-ink) !important; font-size: 17px; font-weight: 600;
  transition: background-color .18s var(--nf-ease), border-color .18s var(--nf-ease);
}
.nf-seg .q-btn .q-btn__content { gap: 8px; flex-wrap: nowrap; }
.nf-seg .q-btn .q-btn__content::before { content: ""; width: 16px; height: 16px; border-radius: 50%; border: 2.5px solid var(--nf-ring); }
.nf-seg .q-btn[aria-pressed="true"] { background: var(--nf-sun-tint) !important; border-color: var(--nf-sun-deep) !important; }
.nf-seg .q-btn[aria-pressed="true"] .q-btn__content::before { background: var(--nf-sun); border-color: var(--nf-sun-deep); }
.nf-score { display: flex; align-items: center; gap: 16px; }
.nf-score .nf-sticker { --d: 92px; --r: -6deg; font-size: var(--nf-hand-l); }
.nf-score-note { font-size: 17px; color: var(--nf-soft); }
/* Advies: de grote sticker draagt de kleur van de uitkomst */
.nf-meta { font-size: 15px; color: var(--nf-soft); }
.nf-saving { display: flex; align-items: center; }
.nf-sticker-big { --d: 164px; --r: -6deg; font-size: var(--nf-hand-xl); }
.nf-sticker-side { --d: 116px; --r: 10deg; margin: 40px 0 0 -20px; font-size: var(--nf-hand-s); }
.nf-reason { font-size: 18px; line-height: 1.4; }
.nf-compare { width: 100%; overflow: hidden; background: var(--nf-card); border-radius: var(--nf-radius); box-shadow: var(--nf-shadow); }
.nf-option { display: flex; align-items: center; gap: 12px; flex-wrap: nowrap; min-height: 60px; padding: 0 16px;
  border-bottom: 1.5px solid var(--nf-line); font-size: 17px; }
.nf-option:last-child { border-bottom: 0; }
.nf-option.is-win { background: var(--tint); font-weight: 800; }
.nf-scale { display: grid; place-items: center; flex: none; width: 48px; height: 48px; }
.nf-scale-dot { width: var(--s); height: var(--s); border-radius: 50%; background: var(--c); }
.nf-scale-dot.is-zero { width: 18px; height: 18px; background: none; border: 2.5px dashed var(--deep); }
.nf-unit { flex: none; width: 38px; margin-left: -8px; font-size: 14px; color: var(--nf-soft); white-space: nowrap; }
.nf-btn.nf-btn-ghost { background: var(--nf-card); color: var(--nf-ink); border-color: var(--nf-card); box-shadow: var(--nf-shadow); }
.nf-btn.nf-btn-ghost:hover { border-color: var(--nf-line); }
.nf-feedback { display: flex; justify-content: space-between; align-items: center; gap: 12px; width: 100%; font-size: 17px; }
.nf-thumb { width: 52px; height: 52px; background: var(--nf-card); color: var(--nf-ink); border: 2px solid var(--nf-card);
  box-shadow: var(--nf-shadow); }
.nf-thumb:hover { border-color: var(--nf-sun-deep); }
.nf-thumb[aria-pressed="true"] { background: var(--nf-sun); border-color: var(--nf-sun-deep); }
"""

# Oude klassen, zelfde naam, nieuwe look. Elk scherm-PR haalt weg wat het niet meer gebruikt.
OLD = """
.nf-mono { font-size: 15px; color: var(--nf-soft); }
.nf-h1 { margin: 0; font-size: clamp(38px, 11.8vw, 46px); line-height: 1.02; font-weight: 800;
  letter-spacing: -0.02em; text-wrap: balance; }
.nf-h1-narrow { max-width: 300px; }
.nf-display { font-size: clamp(46px, 14.4vw, 56px); line-height: .98; letter-spacing: -0.025em; }
.nf-lead { font-size: 18px; line-height: 1.4; color: var(--nf-soft); }
.nf-body { font-size: 15px; line-height: 1.45; }
.nf-big { font-size: 44px; font-weight: 800; letter-spacing: -0.02em; line-height: 1; }

.nf-btn {
  min-height: 58px; padding: 0 28px; border-radius: 999px; border: 2px solid var(--nf-ink);
  font-size: 18px; font-weight: 700; transition: transform .18s var(--nf-ease), background-color .18s;
}
.nf-btn:active { transform: scale(.97); }
.nf-btn-sm { min-height: 50px; font-size: 17px; }
.nf-dark { background: var(--nf-ink); color: #fff; }
.nf-dark:hover { background: var(--nf-ink-hover); }
.nf-yellow { background: var(--nf-sun); color: var(--nf-ink); border-color: var(--nf-sun-deep); }
.nf-yellow:hover { background: var(--nf-sun-hover); }
.nf-choice { background: var(--nf-card); color: var(--nf-ink); border-color: var(--nf-card);
  border-radius: var(--nf-radius); box-shadow: var(--nf-shadow); font-weight: 600; }
.nf-choice:hover { border-color: var(--nf-line); }
.nf-back { color: var(--nf-soft); font-size: 17px; text-decoration: none; padding: 12px 0; }
.nf-back:hover { color: var(--nf-ink); }

.nf-tip { padding: 14px 16px; border: 1.5px dashed var(--nf-dash); border-radius: 18px;
  font-size: 15px; color: var(--nf-soft); }
.nf-mic { width: 56px; height: 56px; background: none; color: var(--nf-soft);
  border: 2.5px dashed var(--nf-ring); font-size: 20px; }

/* Vraag 3: kaart en lijst. Elke plaats is een sticker in de kleur van wat je er kan doen */
.nf-map { position: relative; overflow: hidden; width: 100%; height: 228px;
  border-radius: var(--nf-radius); background: var(--nf-map); }
.nf-map-example { background: var(--nf-map) url(/static/img/map-example.svg) center / cover no-repeat; }
.nf-you { position: absolute; left: 50%; top: 52%; width: 22px; height: 22px; border-radius: 50%;
  background: var(--nf-ink); border: 4px solid var(--nf-sun); transform: translate(-50%, -50%); }
.nf-pin { display: grid; place-items: center; flex: none; width: 38px; height: 38px; border-radius: 50%;
  background: var(--c); font: 700 19px/1 var(--nf-hand); box-shadow: var(--nf-stuck); }
.nf-map .nf-pin { position: absolute; transform: translate(-50%, -50%) rotate(var(--r, 0deg)); }
.nf-map-note { position: absolute; right: 10px; bottom: 10px; padding: 4px 10px; border-radius: 999px;
  background: rgba(255, 255, 255, .92); font-size: 14px; color: var(--nf-soft); }
.nf-rows { display: grid; gap: 10px; width: 100%; }
.nf-place { display: flex; align-items: center; gap: 14px; flex-wrap: nowrap; min-height: 68px;
  padding: 10px 16px 10px 14px; background: var(--nf-card); border-radius: var(--nf-radius); box-shadow: var(--nf-shadow); }
.nf-place-name { font-size: 17px; font-weight: 700; }
.nf-place-kind { font-size: 15px; color: var(--nf-soft); }
.nf-price { margin-left: auto; font-size: 20px; font-weight: 800; white-space: nowrap;
  font-variant-numeric: tabular-nums; text-align: right; }

.nf-card-dark { background: var(--nf-ink); color: #fff; border-radius: var(--nf-radius); padding: 18px 20px; }


@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
"""

CSS = FONT_FACES + TOKENS + NEW + OLD


def apply_theme(background: str = GROUND) -> None:
    """Lettertypes, CSS en achtergrondkleur voor de huidige pagina."""
    ui.add_css(CSS)
    ui.query("body").style(f"background: {background}")
