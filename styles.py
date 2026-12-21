"""Design system for the Yodhav Smart Dual-Mode Safety System website.

The whole visual layer (theme, layout, motion) lives in one CSS string so that
every page shares the same professional look and the animations stay coherent.
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root{
  --bg:#05070f;
  --bg-soft:#080d1a;
  --panel:rgba(15,23,42,.72);
  --panel-solid:#0d1526;
  --line:rgba(148,163,184,.15);
  --line-strong:rgba(148,163,184,.28);
  --text:#e9eefb;
  --muted:#93a3bd;
  --dim:#6d7f9b;
  --red:#ff4d5e;
  --red-deep:#e11d48;
  --teal:#2dd4bf;
  --cyan:#38bdf8;
  --gold:#f6c453;
  --shadow:0 30px 70px -45px #000;
}

/* ---------------- base canvas ---------------- */
html, body, .stApp{ background:#05070f; }
.stApp{
  color:var(--text);
  font-family:'Inter', system-ui, -apple-system, sans-serif;
  -webkit-font-smoothing:antialiased;
}
[data-testid="stAppViewContainer"]{
  background-color:#05070f;
  background-image:
    radial-gradient(1000px 620px at 6% -12%, rgba(255,77,94,.11), transparent 62%),
    radial-gradient(1100px 720px at 104% -8%, rgba(56,189,248,.12), transparent 62%),
    radial-gradient(900px 620px at 50% 118%, rgba(45,212,191,.075), transparent 60%),
    linear-gradient(rgba(148,163,184,.038) 1px, transparent 1px),
    linear-gradient(90deg, rgba(148,163,184,.038) 1px, transparent 1px);
  background-size:150% 150%, 150% 150%, 150% 150%, 46px 46px, 46px 46px;
  background-attachment:fixed;
  animation:bgDrift 30s ease-in-out infinite alternate;
}
@keyframes bgDrift{
  0%{ background-position:0% 0%, 100% 0%, 50% 100%, 0 0, 0 0; }
  50%{ background-position:12% 8%, 88% 12%, 46% 88%, 14px 10px, 10px 14px; }
  100%{ background-position:28% 18%, 72% 24%, 38% 76%, 28px 20px, 20px 28px; }
}
[data-testid="stHeader"]{ background:transparent; }
[data-testid="stDecoration"], #MainMenu, [data-testid="stToolbar"]{ display:none !important; }
[data-testid="stStatusWidget"]{ visibility:hidden; }
[data-testid="stMainBlockContainer"], .block-container{
  max-width:1280px;
  padding:1.6rem 2.4rem 4.5rem;
}
[data-testid="stVerticalBlock"]{ gap:.85rem; }

/* ---------------- typography ---------------- */
h1,h2,h3,h4,h5{ font-family:'Sora', sans-serif; letter-spacing:-.02em; color:var(--text); }
p, li, span, label{ font-family:'Inter', sans-serif; }
a{ color:var(--cyan); }

/* ---------------- scrollbar ---------------- */
::-webkit-scrollbar{ width:10px; height:10px; }
::-webkit-scrollbar-track{ background:#05070f; }
::-webkit-scrollbar-thumb{ background:#1b2a45; border-radius:8px; border:2px solid #05070f; }
::-webkit-scrollbar-thumb:hover{ background:#27405f; }

/* ---------------- sidebar ---------------- */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg, rgba(8,13,26,.99), rgba(5,9,18,.995));
  border-right:1px solid var(--line);
}
[data-testid="stSidebarContent"]{ padding:.6rem .8rem 1.5rem; }
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{ gap:.45rem; }
.brand{
  display:flex; align-items:center; gap:.7rem;
  padding:.5rem .35rem 1.1rem; margin-bottom:.3rem;
  border-bottom:1px solid var(--line);
}
.brand-mark{
  width:42px; height:42px; border-radius:13px; flex:0 0 42px;
  display:grid; place-items:center; position:relative;
  font-family:'Sora'; font-weight:800; font-size:1.15rem; color:#fff;
  background:linear-gradient(140deg,#ff4d5e,#c2185b 55%,#6d28d9);
  box-shadow:0 10px 26px -10px rgba(255,77,94,.9), 0 0 0 1px rgba(255,255,255,.12) inset;
  animation:markGlow 4.5s ease-in-out infinite;
}
.brand-mark::after{
  content:""; position:absolute; inset:-4px; border-radius:16px;
  border:1px solid rgba(255,77,94,.35);
  animation:markRing 3.4s ease-out infinite;
}
@keyframes markGlow{
  0%,100%{ box-shadow:0 10px 26px -10px rgba(255,77,94,.85), 0 0 0 1px rgba(255,255,255,.12) inset; }
  50%{ box-shadow:0 10px 34px -8px rgba(56,189,248,.75), 0 0 0 1px rgba(255,255,255,.2) inset; }
}
@keyframes markRing{
  0%{ transform:scale(.92); opacity:.7; }
  100%{ transform:scale(1.18); opacity:0; }
}
.brand-name{ font-family:'Sora'; font-weight:800; font-size:1.02rem; letter-spacing:.16em; line-height:1.1; }
.brand-sub{ font-family:'JetBrains Mono'; font-size:.58rem; letter-spacing:.14em; text-transform:uppercase; color:var(--dim); }

[data-testid="stSidebar"] [data-testid="stWidgetLabel"]{ display:none; }
[data-testid="stSidebar"] [data-testid="stRadioGroup"]{ gap:.35rem; display:flex; flex-direction:column; }
[data-testid="stSidebar"] label[data-testid="stRadioOption"]{
  width:100%; display:flex; align-items:center; gap:.55rem;
  padding:.62rem .75rem; margin:0; border-radius:12px; cursor:pointer;
  border:1px solid transparent; background:transparent; color:var(--muted);
  font-weight:500; font-size:.9rem;
  transition:background .25s ease, border-color .25s ease, color .25s ease, transform .25s ease;
  position:relative; overflow:hidden;
}
[data-testid="stSidebar"] label[data-testid="stRadioOption"]:hover{
  background:rgba(56,189,248,.07); color:#dbe9fb; transform:translateX(2px);
}
[data-testid="stSidebar"] label[data-testid="stRadioOption"] > div > div:first-child{ display:none; }
[data-testid="stSidebar"] label[data-testid="stRadioOption"][data-selected="true"],
[data-testid="stSidebar"] label[data-testid="stRadioOption"]:has(input:checked){
  background:linear-gradient(90deg, rgba(255,77,94,.16), rgba(56,189,248,.06));
  border-color:rgba(255,77,94,.34);
  color:#fff;
  box-shadow:0 10px 26px -18px rgba(255,77,94,.9), 0 0 0 1px rgba(255,255,255,.03) inset;
}
[data-testid="stSidebar"] label[data-testid="stRadioOption"][data-selected="true"]::before,
[data-testid="stSidebar"] label[data-testid="stRadioOption"]:has(input:checked)::before{
  content:""; position:absolute; left:0; top:18%; bottom:18%; width:3px; border-radius:3px;
  background:linear-gradient(180deg,#ff4d5e,#38bdf8);
  animation:fadeIn .3s ease;
}
[data-testid="stSidebar"] label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p{
  font-size:.9rem; font-weight:500; margin:0; color:inherit;
}
.side-card{
  margin-top:1.1rem; padding:.85rem .9rem; border-radius:14px;
  border:1px solid rgba(255,77,94,.26);
  background:linear-gradient(160deg, rgba(255,77,94,.1), rgba(9,14,26,.5));
}
.side-card .sc-title{
  font-family:'JetBrains Mono'; font-size:.6rem; letter-spacing:.18em;
  text-transform:uppercase; color:#ff98a3; margin-bottom:.3rem;
}
.side-card .sc-body{ font-size:.78rem; color:#b9c8de; line-height:1.55; }
.side-status{
  margin-top:.9rem; padding-top:.9rem; border-top:1px solid var(--line);
  display:flex; align-items:center; gap:.45rem;
  font-family:'JetBrains Mono'; font-size:.62rem; letter-spacing:.1em;
  text-transform:uppercase; color:var(--dim);
}

/* ---------------- buttons ---------------- */
.stButton > button, [data-testid="stFormSubmitButton"] > button{
  position:relative; overflow:hidden;
  border-radius:12px;
  border:1px solid rgba(148,163,184,.22);
  background:rgba(17,27,49,.72);
  color:var(--text);
  font-family:'Sora', sans-serif; font-weight:600; font-size:.88rem; letter-spacing:.01em;
  padding:.55rem 1.05rem; min-height:2.6rem;
  transition:transform .25s ease, border-color .25s ease, background .25s ease, box-shadow .25s ease;
}
.stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover{
  border-color:rgba(56,189,248,.5);
  background:rgba(23,37,66,.92);
  transform:translateY(-2px);
  box-shadow:0 16px 32px -22px rgba(56,189,248,.9);
}
.stButton > button:active{ transform:translateY(0); }
.stButton > button:focus-visible{ outline:2px solid rgba(56,189,248,.6); outline-offset:2px; }

[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"],
button[kind="primary"], button[kind="primaryFormSubmit"]{
  background:linear-gradient(135deg,#ff5c6c,#e11d48 58%,#b3123a) !important;
  border:1px solid rgba(255,138,150,.55) !important;
  color:#fff !important;
  box-shadow:0 18px 40px -20px rgba(255,77,94,.95), 0 1px 0 rgba(255,255,255,.18) inset !important;
}
[data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-primaryFormSubmit"]:hover,
button[kind="primary"]:hover, button[kind="primaryFormSubmit"]:hover{
  transform:translateY(-2px);
  filter:brightness(1.07);
  box-shadow:0 24px 50px -20px rgba(255,77,94,1) !important;
}
[data-testid="stBaseButton-primary"]::after, [data-testid="stBaseButton-primaryFormSubmit"]::after{
  content:""; position:absolute; inset:0; pointer-events:none;
  background:linear-gradient(110deg, transparent 25%, rgba(255,255,255,.3) 46%, transparent 62%);
  transform:translateX(-130%);
  animation:shine 4.8s ease-in-out infinite;
}
[data-testid="stBaseButton-primary"]:disabled{
  opacity:.4; filter:grayscale(.35);
}
[data-testid="stBaseButton-primary"]:disabled::after{ display:none; }

/* ---------------- inputs ---------------- */
[data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label{
  font-size:.8rem !important; font-weight:500 !important;
  color:var(--muted) !important; letter-spacing:.015em;
}
[data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"] > div{
  background:rgba(9,15,28,.85) !important;
  border:1px solid rgba(148,163,184,.2) !important;
  border-radius:12px !important;
  color:var(--text) !important;
  transition:border-color .2s ease, box-shadow .2s ease;
}
[data-baseweb="input"]:focus-within, [data-baseweb="textarea"]:focus-within{
  border-color:rgba(56,189,248,.55) !important;
  box-shadow:0 0 0 3px rgba(56,189,248,.12) !important;
}
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea{
  background:transparent !important; color:var(--text) !important; font-size:.9rem;
}
[data-testid="stTextInput"] input::placeholder, [data-testid="stTextArea"] textarea::placeholder{
  color:#5b6c86 !important;
}
[data-baseweb="select"] [data-testid="stMarkdownContainer"] p{ font-size:.9rem; }
[data-baseweb="popover"] [role="listbox"]{
  background:#0b1222 !important; border:1px solid var(--line-strong) !important;
}
[data-baseweb="menu"] li{ background:#0b1222 !important; color:var(--text) !important; }
[data-baseweb="menu"] li:hover{ background:rgba(56,189,248,.12) !important; }

[data-testid="stFileUploaderDropzone"]{
  background:rgba(9,15,28,.6) !important;
  border:1px dashed rgba(148,163,184,.3) !important;
  border-radius:14px !important;
}
[data-testid="stFileUploaderDropzone"]:hover{ border-color:rgba(45,212,191,.5) !important; }
[data-testid="stFileUploaderDropzone"] small{ color:var(--dim) !important; }

[data-testid="stCheckbox"] label p{ font-size:.84rem !important; color:#b9c8de !important; }
[data-testid="stToggle"] label p{ font-size:.86rem !important; color:#c9d6ea !important; }

/* ---------------- containers / alerts ---------------- */
[data-testid="stVerticalBlockBorderWrapper"],
.st-key-em_setup, .st-key-em_stage, .st-key-rp_form{
  border:1px solid var(--line) !important;
  border-radius:20px !important;
  background:linear-gradient(180deg, rgba(15,23,42,.68), rgba(8,13,24,.6)) !important;
  box-shadow:var(--shadow), 0 1px 0 rgba(255,255,255,.035) inset;
}
.st-key-em_setup, .st-key-em_stage, .st-key-rp_form{
  padding:1.2rem 1.25rem 1.15rem !important;
}
.st-key-em_setup [data-testid="stRadioGroup"]{ gap:.5rem; }
.st-key-em_setup [data-testid="stRadioGroup"] > div{
  margin:0; padding:.58rem .72rem .6rem; border-radius:13px;
  border:1px solid rgba(148,163,184,.14); background:rgba(148,163,184,.035);
  transition:border-color .25s ease, background .25s ease, box-shadow .25s ease, transform .25s ease;
}
.st-key-em_setup [data-testid="stRadioGroup"] > div:hover{
  border-color:rgba(56,189,248,.36); background:rgba(56,189,248,.05); transform:translateY(-1px);
}
.st-key-em_setup [data-testid="stRadioGroup"] > div[data-selected="true"]{
  border-color:rgba(255,77,94,.48);
  background:linear-gradient(120deg, rgba(255,77,94,.13), rgba(56,189,248,.04));
  box-shadow:0 14px 30px -24px rgba(255,77,94,.95);
}
.st-key-em_setup label[data-testid="stRadioOption"]{
  margin:0; padding:0; display:flex; align-items:flex-start; gap:0;
}
.st-key-em_setup label[data-testid="stRadioOption"] > div > div:first-child{ display:none; }
.st-key-em_setup label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p{
  font-size:.86rem; font-weight:600; color:#e9eefb; margin:0; line-height:1.35;
}
.st-key-em_setup [data-testid="stRadioCaption"] p{
  font-size:.73rem; color:#8296b3; margin:.18rem 0 0; line-height:1.45;
}
.st-key-em_setup [data-testid="stRadioGroup"][aria-orientation="horizontal"]{
  flex-direction:row; flex-wrap:wrap; gap:.4rem;
}
.st-key-em_setup [data-testid="stRadioGroup"][aria-orientation="horizontal"] > div{
  padding:.34rem .68rem; border-radius:999px; flex:0 0 auto;
}
.st-key-em_setup [data-testid="stRadioGroup"][aria-orientation="horizontal"] > div[data-selected="true"]{
  border-color:rgba(45,212,191,.5);
  background:linear-gradient(120deg, rgba(45,212,191,.16), rgba(56,189,248,.06));
  box-shadow:0 12px 26px -22px rgba(45,212,191,.95);
}
.st-key-em_setup [data-testid="stRadioGroup"][aria-orientation="horizontal"] [data-testid="stMarkdownContainer"] p{
  font-size:.78rem; font-weight:500;
}
[data-testid="stAlert"]{
  border-radius:14px !important;
  border:1px solid var(--line) !important;
  background:rgba(13,21,38,.85) !important;
}
[data-testid="stAlert"] p{ font-size:.86rem; }
[data-testid="stExpander"] details{
  background:rgba(13,21,38,.7) !important;
  border:1px solid var(--line) !important;
  border-radius:14px !important;
}
[data-testid="stExpander"] summary p{ font-size:.85rem; font-weight:600; }
[data-testid="stCaptionContainer"] p{ color:var(--dim) !important; font-size:.76rem; }
hr{ border-color:var(--line) !important; }

/* ---------------- shared building blocks ---------------- */
.sec-head{ margin:2.6rem 0 1.15rem; animation:fadeUp .6s ease both; }
.eyebrow{
  display:flex; align-items:center; gap:.6rem;
  font-family:'JetBrains Mono', monospace; font-size:.66rem; font-weight:500;
  letter-spacing:.24em; text-transform:uppercase; color:var(--cyan);
}
.eyebrow::before{
  content:""; width:22px; height:1px; background:linear-gradient(90deg,var(--red),var(--cyan));
}
.eyebrow.gold{ color:var(--gold); }
.eyebrow.teal{ color:var(--teal); }
.sec-title{
  font-family:'Sora', sans-serif; font-weight:700; letter-spacing:-.025em;
  font-size:clamp(1.4rem,2.4vw,2rem); line-height:1.15; margin:.5rem 0 .35rem;
}
.sec-sub{ color:var(--muted); font-size:.93rem; line-height:1.65; max-width:74ch; margin:0; }

.glass{
  border:1px solid var(--line); border-radius:20px;
  background:linear-gradient(170deg, rgba(17,27,49,.72), rgba(8,13,24,.62));
  box-shadow:var(--shadow), 0 1px 0 rgba(255,255,255,.035) inset;
  padding:1.3rem 1.35rem; height:100%;
}
.hover-lift{ transition:transform .3s ease, border-color .3s ease, box-shadow .3s ease; }
.hover-lift:hover{ transform:translateY(-5px); border-color:rgba(56,189,248,.4); box-shadow:0 34px 60px -42px rgba(56,189,248,.8); }

.pill{
  display:inline-flex; align-items:center; gap:.35rem;
  padding:.26rem .6rem; border-radius:999px;
  font-family:'JetBrains Mono', monospace; font-size:.66rem; letter-spacing:.06em;
  border:1px solid var(--line); color:#a9bad4; background:rgba(148,163,184,.07);
  white-space:nowrap;
}
.pill.green{ border-color:rgba(45,212,191,.38); background:rgba(45,212,191,.1); color:#8bf0e1; }
.pill.red{ border-color:rgba(255,77,94,.4); background:rgba(255,77,94,.11); color:#ffa3ac; }
.pill.amber{ border-color:rgba(246,196,83,.38); background:rgba(246,196,83,.1); color:#f8d792; }
.pill.blue{ border-color:rgba(56,189,248,.38); background:rgba(56,189,248,.1); color:#a9e1ff; }

.dot{ width:7px; height:7px; border-radius:50%; display:inline-block; }
.dot.on{ background:var(--teal); box-shadow:0 0 10px var(--teal); animation:blink 2.4s ease-in-out infinite; }
.dot.off{ background:#5b6c86; }
.dot.alert{ background:var(--red); box-shadow:0 0 10px var(--red); animation:blink 1.1s ease-in-out infinite; }

/* ---------------- hero ---------------- */
.hero{
  position:relative; overflow:hidden; border-radius:26px;
  border:1px solid var(--line);
  background:
    radial-gradient(120% 140% at 0% 0%, rgba(255,77,94,.12), transparent 46%),
    radial-gradient(120% 140% at 100% 8%, rgba(56,189,248,.13), transparent 46%),
    linear-gradient(160deg, rgba(17,26,45,.94), rgba(6,10,20,.97));
  padding:2.5rem 2.6rem 2.3rem;
  box-shadow:0 50px 90px -60px #000, 0 1px 0 rgba(255,255,255,.06) inset;
  animation:fadeUp .8s cubic-bezier(.2,.7,.3,1) both;
}
.hero::after{
  content:""; position:absolute; inset:0; pointer-events:none; border-radius:26px;
  background:linear-gradient(120deg, rgba(255,255,255,.06), transparent 30%, transparent 70%, rgba(56,189,248,.06));
}
.hero-grid{ display:grid; grid-template-columns:1.3fr .8fr; gap:2rem; align-items:center; position:relative; z-index:2; }
.orb{ position:absolute; border-radius:50%; filter:blur(72px); opacity:.42; pointer-events:none; animation:float 13s ease-in-out infinite; }
.orb-red{ width:300px; height:300px; background:#e11d48; top:-110px; left:-80px; }
.orb-blue{ width:340px; height:340px; background:#0284c7; bottom:-160px; right:-80px; animation-delay:-5s; }
.orb-teal{ width:200px; height:200px; background:#0d9488; top:40%; right:32%; opacity:.25; animation-delay:-8s; }

.badge{
  display:inline-flex; align-items:center; gap:.55rem;
  padding:.38rem .78rem; border-radius:999px;
  border:1px solid rgba(56,189,248,.3); background:rgba(56,189,248,.08);
  font-family:'JetBrains Mono', monospace; font-size:.63rem; letter-spacing:.17em;
  text-transform:uppercase; color:#bfe9ff;
}
.beacon{
  width:8px; height:8px; border-radius:50%; background:var(--teal);
  box-shadow:0 0 0 0 rgba(45,212,191,.65); animation:beacon 2.2s infinite;
}
@keyframes beacon{
  0%{ box-shadow:0 0 0 0 rgba(45,212,191,.6); }
  70%{ box-shadow:0 0 0 9px rgba(45,212,191,0); }
  100%{ box-shadow:0 0 0 0 rgba(45,212,191,0); }
}
.hero-title{
  font-family:'Sora', sans-serif; font-weight:800;
  font-size:clamp(2.15rem, 4.3vw, 3.6rem); line-height:1.02; letter-spacing:-.035em;
  margin:.95rem 0 .55rem;
}
.grad{
  background:linear-gradient(100deg,#ff9aa4,#ff4d5e 32%,#f6c453 62%,#38bdf8 92%);
  background-size:220% 100%;
  -webkit-background-clip:text; background-clip:text; color:transparent;
  animation:gradShift 9s ease infinite;
}
.hero-kicker{ font-family:'Sora', sans-serif; font-weight:600; font-size:1.02rem; color:#dbe6f8; letter-spacing:.01em; }
.hero-kicker b{ color:#fff; }
.hero-lead{ color:var(--muted); font-size:.97rem; line-height:1.72; max-width:47ch; margin:.7rem 0 1.15rem; }
.hero-tags{ display:flex; flex-wrap:wrap; gap:.45rem; }
.hero-tags span{
  font-family:'JetBrains Mono', monospace; font-size:.66rem; letter-spacing:.05em;
  padding:.32rem .62rem; border-radius:8px;
  border:1px solid rgba(148,163,184,.18); color:#a9bad4; background:rgba(148,163,184,.06);
}

/* radar */
.hero-visual{ display:flex; justify-content:center; align-items:center; }
.radar{
  position:relative; width:330px; height:330px; display:grid; place-items:center;
  animation:float 9s ease-in-out infinite;
}
.radar::before, .radar::after{
  content:""; position:absolute; border-radius:50%;
  border:1px solid rgba(56,189,248,.16);
}
.radar::before{ inset:0; }
.radar::after{ inset:44px; border-style:dashed; border-color:rgba(148,163,184,.14); animation:spin 40s linear infinite; }
.radar-ring{
  position:absolute; width:330px; height:330px; border-radius:50%;
  border:2px solid rgba(56,189,248,.5);
  box-shadow:0 0 24px rgba(56,189,248,.18), 0 0 40px rgba(56,189,248,.08) inset;
  animation:radarPulse 4.4s cubic-bezier(.2,.6,.3,1) infinite;
}
.r2{ animation-delay:1.45s; border-color:rgba(255,77,94,.42); }
.r3{ animation-delay:2.9s; border-color:rgba(246,196,83,.36); }
@keyframes radarPulse{
  0%{ transform:scale(.18); opacity:0; }
  14%{ opacity:.95; }
  100%{ transform:scale(1); opacity:0; }
}
.radar-sweep{
  position:absolute; width:330px; height:330px; border-radius:50%;
  background:conic-gradient(from 0deg, rgba(56,189,248,.4), rgba(56,189,248,.06) 32%, transparent 46%);
  -webkit-mask:radial-gradient(circle, transparent 22%, #000 23%);
  mask:radial-gradient(circle, transparent 22%, #000 23%);
  animation:spin 4.6s linear infinite;
}
.radar-core{
  position:relative; z-index:3; width:118px; height:118px; border-radius:50%;
  display:grid; place-items:center;
  background:radial-gradient(circle at 32% 26%, #1b2942, #080e1c 70%);
  border:1px solid rgba(56,189,248,.42);
  box-shadow:0 0 0 10px rgba(56,189,248,.05), 0 0 46px rgba(56,189,248,.28), 0 0 80px rgba(255,77,94,.12);
  animation:corePulse 3.2s ease-in-out infinite;
}
@keyframes corePulse{
  0%,100%{ box-shadow:0 0 0 10px rgba(56,189,248,.05), 0 0 46px rgba(56,189,248,.25), 0 0 80px rgba(255,77,94,.1); }
  50%{ box-shadow:0 0 0 16px rgba(56,189,248,.03), 0 0 60px rgba(56,189,248,.4), 0 0 100px rgba(255,77,94,.16); }
}
.radar-dot{
  position:absolute; z-index:4; width:8px; height:8px; border-radius:50%;
  top:50%; left:50%; margin:-4px 0 0 -4px;
  background:var(--teal); box-shadow:0 0 12px var(--teal);
}
.d-a{ animation:orbitA 6s linear infinite; }
.d-b{ animation:orbitB 8.5s linear infinite; background:var(--red); box-shadow:0 0 12px var(--red); }
.d-c{ animation:orbitA 11s linear infinite reverse; background:var(--gold); box-shadow:0 0 12px var(--gold); }
@keyframes orbitA{ from{ transform:rotate(0deg) translateX(122px); } to{ transform:rotate(360deg) translateX(122px); } }
@keyframes orbitB{ from{ transform:rotate(120deg) translateX(96px); } to{ transform:rotate(480deg) translateX(96px); } }

/* ---------------- stats ---------------- */
.stats{ display:grid; grid-template-columns:repeat(4,1fr); gap:.85rem; margin-top:1rem; }
.stat{
  position:relative; overflow:hidden; padding:1.05rem 1.15rem; border-radius:16px;
  border:1px solid var(--line);
  background:linear-gradient(180deg, rgba(17,27,49,.75), rgba(8,13,24,.62));
  transition:transform .3s ease, border-color .3s ease;
  animation:fadeUp .7s ease both;
}
.stat:hover{ transform:translateY(-4px); border-color:rgba(56,189,248,.38); }
.stat .num{ font-family:'Sora', sans-serif; font-size:1.75rem; font-weight:700; letter-spacing:-.03em; line-height:1.1; }
.stat .num small{ font-size:.85rem; font-weight:500; color:var(--muted); margin-left:.15rem; }
.stat .lbl{ color:var(--muted); font-size:.76rem; line-height:1.4; margin-top:.15rem; }
.stat::after{
  content:""; position:absolute; left:0; right:0; bottom:0; height:2px;
  background:linear-gradient(90deg,var(--red),var(--gold),var(--cyan));
  transform:scaleX(0); transform-origin:left; transition:transform .45s ease;
}
.stat:hover::after{ transform:scaleX(1); }
.s1 .num{ color:#ff9aa4; } .s2 .num{ color:#a9e1ff; } .s3 .num{ color:#8bf0e1; } .s4 .num{ color:#f8d792; }

/* ---------------- ticker ---------------- */
.ticker{
  overflow:hidden; margin-top:1rem; padding:.62rem 0;
  border-top:1px solid var(--line); border-bottom:1px solid var(--line);
  background:rgba(9,14,26,.45); border-radius:12px;
  -webkit-mask:linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent);
  mask:linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent);
}
.ticker-track{ display:flex; gap:2.6rem; width:max-content; animation:marquee 30s linear infinite; }
.ticker:hover .ticker-track{ animation-play-state:paused; }
.ticker span{
  display:inline-flex; align-items:center; gap:.6rem; white-space:nowrap;
  font-family:'JetBrains Mono', monospace; font-size:.66rem; letter-spacing:.2em;
  text-transform:uppercase; color:#8ea3c2;
}
.ticker span::before{ content:"◆"; font-size:.5rem; color:var(--red); }
@keyframes marquee{ from{ transform:translateX(0); } to{ transform:translateX(-50%); } }

/* ---------------- mode cards ---------------- */
.modes{ display:grid; grid-template-columns:1fr 1fr; gap:1rem; }
.mode{
  position:relative; overflow:hidden; padding:1.5rem 1.55rem; border-radius:20px;
  border:1px solid var(--line);
  background:linear-gradient(165deg, rgba(17,27,49,.7), rgba(8,13,24,.66));
  transition:transform .35s ease, border-color .35s ease, box-shadow .35s ease;
}
.mode::before{
  content:""; position:absolute; top:-60%; right:-20%; width:280px; height:280px;
  border-radius:50%; filter:blur(60px); opacity:.35; transition:opacity .4s ease;
}
.mode.red::before{ background:#e11d48; }
.mode.teal::before{ background:#0d9488; }
.mode:hover{ transform:translateY(-6px); }
.mode.red:hover{ border-color:rgba(255,77,94,.5); box-shadow:0 40px 70px -50px rgba(255,77,94,.95); }
.mode.teal:hover{ border-color:rgba(45,212,191,.5); box-shadow:0 40px 70px -50px rgba(45,212,191,.95); }
.mode:hover::before{ opacity:.55; }
.mode .mnum{
  font-family:'JetBrains Mono', monospace; font-size:.63rem; letter-spacing:.22em;
  text-transform:uppercase;
}
.mode.red .mnum{ color:#ff8f9a; } .mode.teal .mnum{ color:#6ee7d7; }
.mode h3{ font-family:'Sora', sans-serif; font-size:1.22rem; font-weight:700; margin:.35rem 0 .45rem; }
.mode p{ color:var(--muted); font-size:.87rem; line-height:1.6; margin:0; }
.mode ul{ margin:.8rem 0 0; padding:0; list-style:none; display:grid; gap:.42rem; position:relative; z-index:2; }
.mode li{
  position:relative; padding-left:1.1rem; color:#b9c8de; font-size:.83rem; line-height:1.5;
}
.mode li::before{
  content:""; position:absolute; left:0; top:.42rem; width:6px; height:6px; border-radius:50%;
}
.mode.red li::before{ background:var(--red); box-shadow:0 0 9px rgba(255,77,94,.9); }
.mode.teal li::before{ background:var(--teal); box-shadow:0 0 9px rgba(45,212,191,.9); }
.mode .mfoot{ margin-top:1rem; display:flex; gap:.4rem; flex-wrap:wrap; }

/* ---------------- steps / flow ---------------- */
.steps{ display:grid; grid-template-columns:repeat(4,1fr); gap:.8rem; }
.step{
  position:relative; padding:1.1rem 1.05rem; border-radius:16px;
  border:1px solid var(--line); background:rgba(13,20,36,.68);
  transition:transform .3s ease, border-color .3s ease;
  animation:fadeUp .6s ease both;
}
.step:hover{ transform:translateY(-4px); border-color:rgba(246,196,83,.42); }
.step .sn{
  width:30px; height:30px; border-radius:9px; display:grid; place-items:center;
  font-family:'Sora', sans-serif; font-weight:700; font-size:.82rem; color:#fff;
  background:linear-gradient(135deg, rgba(255,77,94,.95), rgba(225,29,72,.7));
  box-shadow:0 10px 20px -10px rgba(255,77,94,.95);
  margin-bottom:.6rem;
}
.step:nth-child(2) .sn{ background:linear-gradient(135deg, rgba(246,196,83,.95), rgba(217,119,6,.7)); box-shadow:0 10px 20px -10px rgba(246,196,83,.9); }
.step:nth-child(3) .sn{ background:linear-gradient(135deg, rgba(56,189,248,.95), rgba(2,132,199,.7)); box-shadow:0 10px 20px -10px rgba(56,189,248,.9); }
.step:nth-child(4) .sn{ background:linear-gradient(135deg, rgba(45,212,191,.95), rgba(13,148,136,.7)); box-shadow:0 10px 20px -10px rgba(45,212,191,.9); }
.step h4{ font-family:'Sora', sans-serif; font-size:.92rem; margin:0 0 .3rem; }
.step p{ color:var(--muted); font-size:.79rem; line-height:1.55; margin:0; }

/* ---------------- generic cards ---------------- */
.card-grid{ display:grid; gap:.85rem; }
.g2{ grid-template-columns:1fr 1fr; }
.g3{ grid-template-columns:repeat(3,1fr); }
.g4{ grid-template-columns:repeat(4,1fr); }
.mini{
  padding:1.05rem 1.1rem; border-radius:16px; border:1px solid var(--line);
  background:linear-gradient(170deg, rgba(17,27,49,.62), rgba(8,13,24,.55));
  transition:transform .3s ease, border-color .3s ease;
  animation:fadeUp .55s ease both;
}
.mini:hover{ transform:translateY(-3px); border-color:rgba(56,189,248,.35); }
.mini .mi{ font-size:1.15rem; line-height:1; margin-bottom:.55rem; }
.mini h4{ font-family:'Sora', sans-serif; font-size:.9rem; margin:0 0 .28rem; }
.mini p{ color:var(--muted); font-size:.79rem; line-height:1.55; margin:0; }
.mini .tag{
  display:inline-block; margin-top:.6rem; font-family:'JetBrains Mono', monospace;
  font-size:.6rem; letter-spacing:.1em; text-transform:uppercase; color:var(--dim);
}

/* ---------------- emergency console ---------------- */
.panel-head{ display:flex; align-items:center; justify-content:space-between; gap:1rem; margin-bottom:.9rem; }
.panel-title{
  font-family:'Sora', sans-serif; font-weight:700; font-size:1rem; letter-spacing:-.01em;
  display:flex; align-items:center; gap:.55rem;
}
.panel-title .pt-ico{
  width:28px; height:28px; border-radius:9px; display:grid; place-items:center;
  background:rgba(255,77,94,.14); border:1px solid rgba(255,77,94,.35); font-size:.85rem;
}
.console{
  border:1px solid var(--line); border-radius:18px;
  background:linear-gradient(180deg, rgba(10,17,32,.9), rgba(6,10,20,.95));
  padding:1.05rem 1.15rem;
}
.console-row{
  display:flex; align-items:center; justify-content:space-between; gap:1rem;
  padding:.52rem 0; border-bottom:1px dashed rgba(148,163,184,.12);
  font-size:.82rem;
}
.console-row:last-child{ border-bottom:none; }
.console-row .k{
  color:var(--dim); font-family:'JetBrains Mono', monospace; font-size:.66rem;
  letter-spacing:.12em; text-transform:uppercase; display:flex; align-items:center; gap:.4rem;
}
.console-row .v{ color:#dbe6f8; font-weight:500; text-align:right; }

/* countdown */
.cd-panel{ text-align:center; padding:.4rem 0 .2rem; animation:fadeIn .3s ease; }
.cd-ring{ position:relative; width:206px; height:206px; margin:0 auto 1rem; }
.cd-ring::before{
  content:""; position:absolute; inset:-13px; border-radius:50%;
  border:1px dashed rgba(255,77,94,.34); animation:spin 14s linear infinite;
}
.cd-ring::after{
  content:""; position:absolute; inset:-2px; border-radius:50%;
  box-shadow:0 0 60px rgba(255,77,94,.3), 0 0 100px rgba(255,77,94,.12) inset;
  animation:cdGlow 1s ease-in-out infinite;
}
@keyframes cdGlow{ 0%,100%{ opacity:.55; } 50%{ opacity:1; } }
.cd-ring svg{ width:100%; height:100%; transform:rotate(-90deg); position:relative; z-index:2; }
.cd-track{ fill:none; stroke:rgba(148,163,184,.14); stroke-width:9; }
.cd-bar{
  fill:none; stroke:#ff4d5e; stroke-width:9; stroke-linecap:round;
  filter:drop-shadow(0 0 8px rgba(255,77,94,.85));
  animation:cdDrain var(--dur, 10s) linear forwards;
}
@keyframes cdDrain{
  from{ stroke-dashoffset:var(--from, 0); }
  to{ stroke-dashoffset:377; }
}
.cd-center{
  position:absolute; inset:0; z-index:3; display:flex; flex-direction:column;
  align-items:center; justify-content:center;
}
.cd-num{
  font-family:'Sora', sans-serif; font-size:3.3rem; font-weight:800; line-height:1;
  color:#fff; text-shadow:0 0 34px rgba(255,77,94,.85);
  animation:pop .5s cubic-bezier(.2,1.5,.4,1) both;
}
.cd-unit{
  font-family:'JetBrains Mono', monospace; font-size:.56rem; letter-spacing:.26em;
  text-transform:uppercase; color:#ff9aa4; margin-top:.3rem;
}
.cd-label{
  font-family:'JetBrains Mono', monospace; font-size:.64rem; letter-spacing:.22em;
  text-transform:uppercase; color:#ffb3bb;
  display:inline-flex; align-items:center; gap:.45rem;
}
.cd-sub{ color:var(--muted); font-size:.8rem; margin:.35rem auto 0; max-width:34ch; line-height:1.55; }
.cd-actions{ display:grid; grid-template-columns:1fr 1fr; gap:.6rem; margin-top:1rem; }

/* standby */
.standby{ text-align:center; padding:1.4rem .5rem 1.1rem; }
.standby-orb{
  width:120px; height:120px; margin:0 auto 1rem; border-radius:50%;
  display:grid; place-items:center; position:relative;
  border:1px solid rgba(148,163,184,.2);
  background:radial-gradient(circle at 32% 26%, #16233a, #070d1a 72%);
}
.standby-orb::before, .standby-orb::after{
  content:""; position:absolute; inset:0; border-radius:50%;
  border:1px solid rgba(56,189,248,.32); animation:radarPulse 3.4s ease-out infinite;
}
.standby-orb::after{ animation-delay:1.7s; }
.standby h4{ font-family:'Sora', sans-serif; font-size:.98rem; margin:0 0 .3rem; }
.standby p{ color:var(--muted); font-size:.8rem; line-height:1.6; margin:0 auto; max-width:32ch; }

/* delivery / result */
.deliver{
  border-radius:18px; padding:1.2rem 1.2rem 1.1rem;
  border:1px solid rgba(45,212,191,.34);
  background:linear-gradient(165deg, rgba(45,212,191,.12), rgba(8,13,24,.85) 62%);
  animation:fadeUp .5s ease both;
}
.deliver.warn{
  border-color:rgba(246,196,83,.36);
  background:linear-gradient(165deg, rgba(246,196,83,.11), rgba(8,13,24,.85) 62%);
}
.deliver.fail{
  border-color:rgba(255,77,94,.38);
  background:linear-gradient(165deg, rgba(255,77,94,.11), rgba(8,13,24,.85) 62%);
}
.deliver-head{ display:flex; align-items:center; gap:.8rem; margin-bottom:.55rem; }
.tick{
  width:48px; height:48px; border-radius:50%; flex:0 0 48px; display:grid; place-items:center;
  background:rgba(45,212,191,.14); border:1px solid rgba(45,212,191,.5);
  animation:tickPop .6s cubic-bezier(.2,1.5,.4,1) both;
}
.tick.warn{ background:rgba(246,196,83,.13); border-color:rgba(246,196,83,.5); }
.tick.fail{ background:rgba(255,77,94,.13); border-color:rgba(255,77,94,.5); }
.tick svg{ width:24px; height:24px; }
.tick svg path{ stroke-dasharray:40; stroke-dashoffset:40; animation:draw .8s .15s ease forwards; }
.deliver h4{ font-family:'Sora', sans-serif; font-size:1rem; margin:0 0 .1rem; }
.deliver .sub{ color:var(--muted); font-size:.76rem; }

.payload{ display:grid; gap:.4rem; margin-top:.85rem; }
.prow{
  display:flex; align-items:flex-start; justify-content:space-between; gap:1rem;
  padding:.5rem .65rem; border-radius:9px;
  background:rgba(148,163,184,.055); border:1px solid rgba(148,163,184,.08);
  font-size:.78rem;
}
.prow .k{
  font-family:'JetBrains Mono', monospace; font-size:.62rem; letter-spacing:.1em;
  text-transform:uppercase; color:var(--dim); white-space:nowrap; padding-top:.12rem;
}
.prow .v{ color:#e2ebf8; text-align:right; line-height:1.45; }
.prow .v.mono{ font-family:'JetBrains Mono', monospace; font-size:.72rem; }

/* ---------------- reporting ---------------- */
.notice{
  display:flex; gap:.75rem; align-items:flex-start;
  padding:.9rem 1.05rem; border-radius:14px;
  border:1px solid rgba(45,212,191,.28);
  background:linear-gradient(120deg, rgba(45,212,191,.09), rgba(9,14,26,.5));
  margin-bottom:1rem;
}
.notice .ni{ font-size:1rem; line-height:1.3; }
.notice p{ margin:0; font-size:.81rem; line-height:1.6; color:#b9c8de; }
.notice b{ color:#e9eefb; }

.report{
  border:1px solid var(--line); border-radius:16px; padding:1rem 1.1rem;
  background:linear-gradient(170deg, rgba(17,27,49,.66), rgba(8,13,24,.6));
  margin-bottom:.7rem; animation:fadeUp .45s ease both;
}
.report .rhead{ display:flex; align-items:center; justify-content:space-between; gap:.8rem; margin-bottom:.45rem; flex-wrap:wrap; }
.report .rid{ font-family:'JetBrains Mono', monospace; font-size:.75rem; color:#9fd8ff; letter-spacing:.05em; }
.report .rdesc{ color:#b9c8de; font-size:.83rem; line-height:1.55; margin:.35rem 0 .6rem; }
.report .rmeta{ display:flex; flex-wrap:wrap; gap:.4rem; }
.report .rbar{ display:flex; gap:3px; margin-top:.65rem; }
.report .rbar i{ flex:1; height:3px; border-radius:3px; background:rgba(148,163,184,.16); }
.report .rbar i.on{ background:linear-gradient(90deg,var(--teal),var(--cyan)); box-shadow:0 0 8px rgba(45,212,191,.7); }

.success-card{
  border:1px solid rgba(45,212,191,.36); border-radius:18px; padding:1.2rem 1.3rem;
  background:linear-gradient(160deg, rgba(45,212,191,.12), rgba(8,13,24,.82) 60%);
  animation:fadeUp .5s ease both; margin-bottom:1rem;
}
.success-card h4{ font-family:'Sora', sans-serif; margin:.1rem 0 .25rem; font-size:1rem; }
.success-card p{ margin:0; color:var(--muted); font-size:.82rem; line-height:1.6; }
.success-card .sid{
  font-family:'JetBrains Mono', monospace; font-size:.78rem; color:#8bf0e1;
  background:rgba(45,212,191,.1); border:1px dashed rgba(45,212,191,.4);
  padding:.3rem .6rem; border-radius:8px; display:inline-block; margin-top:.55rem;
}

/* ---------------- tables / lists ---------------- */
.cmp{ width:100%; border-collapse:separate; border-spacing:0; font-size:.82rem; }
.cmp th, .cmp td{ padding:.7rem .85rem; text-align:left; border-bottom:1px solid var(--line); vertical-align:top; }
.cmp th{
  font-family:'JetBrains Mono', monospace; font-size:.63rem; letter-spacing:.14em;
  text-transform:uppercase; color:var(--dim); font-weight:500; background:rgba(148,163,184,.05);
}
.cmp td:first-child{ color:#dbe6f8; font-weight:500; }
.cmp td{ color:var(--muted); }
.cmp tr:last-child td{ border-bottom:none; }
.cmp .yes{ color:#8bf0e1; }
.cmp .no{ color:#ffa3ac; }

.checklist{ list-style:none; padding:0; margin:0; display:grid; gap:.55rem; }
.checklist li{
  display:flex; gap:.65rem; align-items:flex-start;
  color:#b9c8de; font-size:.84rem; line-height:1.55;
}
.checklist li .ci{
  flex:0 0 20px; width:20px; height:20px; border-radius:6px; display:grid; place-items:center;
  font-size:.65rem; margin-top:.1rem;
}
.checklist.do li .ci{ background:rgba(45,212,191,.14); border:1px solid rgba(45,212,191,.4); color:#8bf0e1; }
.checklist.dont li .ci{ background:rgba(255,77,94,.13); border:1px solid rgba(255,77,94,.4); color:#ffa3ac; }

/* ---------------- timeline ---------------- */
.tl{ position:relative; padding-left:1.7rem; }
.tl::before{
  content:""; position:absolute; left:7px; top:8px; bottom:8px; width:2px; border-radius:2px;
  background:linear-gradient(180deg,var(--red),var(--gold),var(--teal));
  opacity:.55;
}
.tl-item{
  position:relative; margin-bottom:.7rem; padding:.95rem 1.05rem;
  border:1px solid var(--line); border-radius:14px;
  background:rgba(13,20,36,.68);
  transition:transform .3s ease, border-color .3s ease;
  animation:fadeUp .55s ease both;
}
.tl-item:hover{ transform:translateX(4px); border-color:rgba(56,189,248,.35); }
.tl-item::before{
  content:""; position:absolute; left:-1.52rem; top:1.25rem; width:10px; height:10px; border-radius:50%;
  background:var(--cyan); box-shadow:0 0 0 4px rgba(56,189,248,.14), 0 0 14px rgba(56,189,248,.8);
}
.tl-item.gold::before{ background:var(--gold); box-shadow:0 0 0 4px rgba(246,196,83,.14), 0 0 14px rgba(246,196,83,.8); }
.tl-item.teal::before{ background:var(--teal); box-shadow:0 0 0 4px rgba(45,212,191,.14), 0 0 14px rgba(45,212,191,.8); }
.tl-item .tstep{
  font-family:'JetBrains Mono', monospace; font-size:.6rem; letter-spacing:.18em;
  text-transform:uppercase; color:var(--dim);
}
.tl-item h4{ font-family:'Sora', sans-serif; font-size:.94rem; margin:.22rem 0 .3rem; }
.tl-item p{ margin:0; color:var(--muted); font-size:.81rem; line-height:1.6; }
.tl-item .chips{ display:flex; flex-wrap:wrap; gap:.35rem; margin-top:.55rem; }

/* ---------------- metrics ---------------- */
.metric{ margin-bottom:.9rem; }
.metric .mhead{ display:flex; justify-content:space-between; align-items:baseline; gap:1rem; margin-bottom:.35rem; }
.metric .mname{ font-size:.8rem; color:#c9d6ea; }
.metric .mval{ font-family:'JetBrains Mono', monospace; font-size:.72rem; color:var(--dim); }
.mbar{ height:6px; border-radius:6px; background:rgba(148,163,184,.14); overflow:hidden; }
.mbar i{
  display:block; height:100%; border-radius:6px;
  background:linear-gradient(90deg,var(--red),var(--gold),var(--teal));
  box-shadow:0 0 12px rgba(45,212,191,.55);
  animation:barGrow 1.4s cubic-bezier(.2,.8,.3,1) both;
  transform-origin:left;
}

/* ---------------- cta ---------------- */
.cta{
  position:relative; overflow:hidden; text-align:center; border-radius:24px;
  padding:2.3rem 2rem; margin-top:2.4rem;
  border:1px solid rgba(246,196,83,.26);
  background:
    radial-gradient(120% 160% at 50% 0%, rgba(246,196,83,.14), transparent 58%),
    linear-gradient(180deg, rgba(17,26,45,.9), rgba(6,10,20,.96));
  box-shadow:0 50px 90px -60px #000;
  animation:fadeUp .7s ease both;
}
.cta .quote{
  font-family:'Sora', sans-serif; font-weight:700; letter-spacing:-.03em;
  font-size:clamp(1.5rem,3.2vw,2.3rem); line-height:1.15; margin:.6rem 0 .45rem;
}
.cta p{ color:var(--muted); font-size:.9rem; margin:0 auto; max-width:60ch; line-height:1.65; }
.cta .cta-orb{
  position:absolute; width:280px; height:280px; border-radius:50%; filter:blur(80px);
  background:#e11d48; opacity:.25; top:-120px; left:50%; transform:translateX(-50%);
  animation:float 11s ease-in-out infinite;
}

/* ---------------- footer ---------------- */
.footer{
  margin-top:2.6rem; padding-top:1.2rem; border-top:1px solid var(--line);
  display:flex; justify-content:space-between; gap:1rem; flex-wrap:wrap;
  font-family:'JetBrains Mono', monospace; font-size:.62rem; letter-spacing:.1em;
  text-transform:uppercase; color:var(--dim);
}
.footer b{ color:#a9bad4; font-weight:500; }

/* ---------------- animations ---------------- */
@keyframes fadeUp{ from{ opacity:0; transform:translateY(16px); } to{ opacity:1; transform:none; } }
@keyframes fadeIn{ from{ opacity:0; } to{ opacity:1; } }
@keyframes gradShift{
  0%{ background-position:0% 50%; }
  50%{ background-position:100% 50%; }
  100%{ background-position:0% 50%; }
}
@keyframes float{ 0%,100%{ transform:translateY(0); } 50%{ transform:translateY(-12px); } }
@keyframes spin{ to{ transform:rotate(360deg); } }
@keyframes shine{ 0%,55%{ transform:translateX(-130%); } 85%,100%{ transform:translateX(130%); } }
@keyframes pop{ 0%{ transform:scale(.82); opacity:.2; } 100%{ transform:scale(1); opacity:1; } }
@keyframes tickPop{ 0%{ transform:scale(.5); opacity:0; } 100%{ transform:scale(1); opacity:1; } }
@keyframes draw{ to{ stroke-dashoffset:0; } }
@keyframes blink{ 0%,100%{ opacity:1; } 50%{ opacity:.35; } }
@keyframes barGrow{ from{ transform:scaleX(0); } to{ transform:scaleX(1); } }
.d1{ animation-delay:.06s; } .d2{ animation-delay:.12s; } .d3{ animation-delay:.18s; }
.d4{ animation-delay:.24s; } .d5{ animation-delay:.3s; } .d6{ animation-delay:.36s; }

/* ---------------- responsive ---------------- */
@media (max-width: 1100px){
  .hero{ padding:2rem; }
  .hero-grid{ grid-template-columns:1.35fr .65fr; gap:1rem; }
  .radar{ width:270px; height:270px; }
  .radar-ring, .radar-sweep{ width:270px; height:270px; }
  .radar::after{ inset:36px; }
  .stats{ grid-template-columns:repeat(2,1fr); }
  .g4{ grid-template-columns:1fr 1fr; }
  .steps{ grid-template-columns:1fr 1fr; }
}
@media (max-width: 860px){
  [data-testid="stMainBlockContainer"], .block-container{ padding:1.1rem 1rem 3rem; }
  .hero-grid{ grid-template-columns:1fr; }
  .hero-visual{ display:none; }
  .modes{ grid-template-columns:1fr; }
  .g3{ grid-template-columns:1fr; }
  .g2{ grid-template-columns:1fr; }
  .cd-actions{ grid-template-columns:1fr; }
}
@media (max-width: 560px){
  .stats{ grid-template-columns:1fr; }
  .steps{ grid-template-columns:1fr; }
  .g4{ grid-template-columns:1fr; }
  .hero{ padding:1.5rem 1.25rem; border-radius:20px; }
  .sec-head{ margin-top:2rem; }
}
@media (prefers-reduced-motion: reduce){
  *, *::before, *::after{
    animation-duration:.001s !important; animation-iteration-count:1 !important;
    transition-duration:.001s !important;
  }
}
"""
