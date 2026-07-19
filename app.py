import random
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Numeral — The Guessing Game",
    page_icon="🎯",
    layout="centered",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600&family=Inter:wght@300;400;500&display=swap');

/* ---------- base ---------- */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0f0f0f;
    color: #e8e3d8;
}
[data-testid="stAppViewContainer"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ---------- hero title ---------- */
.hero {
    text-align: center;
    padding: 3rem 0 1rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3.2rem;
    font-weight: 600;
    letter-spacing: .04em;
    color: #e8e3d8;
    line-height: 1.1;
    margin: 0;
}
.hero-sub {
    font-size: .85rem;
    font-weight: 300;
    letter-spacing: .18em;
    text-transform: uppercase;
    color: #7a7468;
    margin-top: .6rem;
}
.rule {
    width: 48px;
    height: 1px;
    background: #c9a96e;
    margin: 1.4rem auto;
}

/* ---------- stat strip ---------- */
.stat-strip {
    display: flex;
    justify-content: center;
    gap: 3rem;
    margin: 0 auto 2rem;
}
.stat-item { text-align: center; }
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    color: #c9a96e;
    line-height: 1;
}
.stat-label {
    font-size: .7rem;
    letter-spacing: .14em;
    text-transform: uppercase;
    color: #7a7468;
    margin-top: .25rem;
}

/* ---------- guess card ---------- */
.guess-card {
    background: #161616;
    border: 1px solid #2a2a2a;
    border-radius: 2px;
    padding: 2rem 2.4rem 1.6rem;
    max-width: 420px;
    margin: 0 auto;
}

/* ---------- history ---------- */
.history-row {
    display: flex;
    align-items: center;
    gap: .8rem;
    padding: .45rem 0;
    border-bottom: 1px solid #1e1e1e;
    font-size: .82rem;
}
.history-num {
    font-family: 'Playfair Display', serif;
    font-size: 1.1rem;
    color: #e8e3d8;
    width: 2.5rem;
    text-align: center;
}
.tag {
    font-size: .68rem;
    letter-spacing: .12em;
    text-transform: uppercase;
    padding: .15rem .55rem;
    border-radius: 2px;
}
.tag-high { background: #2a1a1a; color: #c97070; border: 1px solid #3d2020; }
.tag-low  { background: #1a2226; color: #70a8c9; border: 1px solid #20303d; }

/* ---------- feedback banner ---------- */
.feedback {
    text-align: center;
    padding: .9rem 1.2rem;
    border-radius: 2px;
    font-size: .85rem;
    letter-spacing: .06em;
    margin-top: 1rem;
}
.fb-high { background: #1e1010; border: 1px solid #3d2020; color: #c97070; }
.fb-low  { background: #101418; border: 1px solid #20303d; color: #70a8c9; }

/* ---------- end screens ---------- */
.end-screen {
    text-align: center;
    padding: 2.5rem 1rem;
}
.end-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    color: #c9a96e;
    margin-bottom: .5rem;
}
.end-sub { color: #7a7468; font-size: .85rem; letter-spacing: .1em; text-transform: uppercase; }
.the-number {
    font-family: 'Playfair Display', serif;
    font-size: 5rem;
    color: #e8e3d8;
    line-height: 1;
    margin: 1rem 0;
}

/* ---------- streamlit widget overrides ---------- */
div[data-testid="stNumberInput"] input {
    background: #0f0f0f !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 2px !important;
    color: #e8e3d8 !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 1.4rem !important;
    text-align: center !important;
    padding: .6rem !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: #c9a96e !important;
    box-shadow: none !important;
}
/* hide stepper arrows */
div[data-testid="stNumberInput"] button { display: none !important; }

div[data-testid="stButton"] button {
    background: #c9a96e !important;
    color: #0f0f0f !important;
    border: none !important;
    border-radius: 2px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: .75rem !important;
    font-weight: 500 !important;
    letter-spacing: .16em !important;
    text-transform: uppercase !important;
    padding: .65rem 2rem !important;
    width: 100% !important;
    transition: background .2s !important;
}
div[data-testid="stButton"] button:hover {
    background: #d4b87e !important;
}
</style>
""", unsafe_allow_html=True)

MAX_CHANCES = 5

# ── Session state init ────────────────────────────────────────────────────────
def init():
    st.session_state.number   = random.randint(1, 100)
    st.session_state.count    = 0
    st.session_state.history  = []   # list of (guess, "high"|"low")
    st.session_state.status   = "playing"   # "playing" | "won" | "lost"
    st.session_state.last_fb  = None  # "high" | "low"

if "number" not in st.session_state:
    init()

s = st.session_state

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <p class="hero-sub">A game of deduction</p>
  <h1 class="hero-title">Numeral</h1>
  <div class="rule"></div>
</div>
""", unsafe_allow_html=True)

# ── Stat strip ────────────────────────────────────────────────────────────────
chances_left = MAX_CHANCES - s.count
st.markdown(f"""
<div class="stat-strip">
  <div class="stat-item">
    <div class="stat-num">{chances_left}</div>
    <div class="stat-label">Chances left</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">{s.count}</div>
    <div class="stat-label">Guesses made</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">1–100</div>
    <div class="stat-label">Range</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── End screens ───────────────────────────────────────────────────────────────
if s.status == "won":
    st.balloons()
    st.markdown(f"""
    <div class="end-screen">
      <div class="end-title">Well played.</div>
      <div class="end-sub">You found it in {s.count} {'guess' if s.count == 1 else 'guesses'}</div>
      <div class="the-number">{s.number}</div>
      <div class="end-sub">was the number</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Play again"):
        init()
        st.rerun()
    st.stop()

if s.status == "lost":
    st.snow()
    st.markdown(f"""
    <div class="end-screen">
      <div class="end-title" style="color:#c97070;">Out of guesses.</div>
      <div class="end-sub">The number was</div>
      <div class="the-number">{s.number}</div>
      <div class="end-sub">Better luck next time</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("Try again"):
        init()
        st.rerun()
    st.stop()

# ── Guess card ────────────────────────────────────────────────────────────────
st.markdown('<div class="guess-card">', unsafe_allow_html=True)

# History
if s.history:
    for guess, direction in reversed(s.history):
        tag_cls  = "tag-high" if direction == "high" else "tag-low"
        tag_text = "Too high" if direction == "high" else "Too low"
        st.markdown(f"""
        <div class="history-row">
          <span class="history-num">{guess}</span>
          <span class="tag {tag_cls}">{tag_text}</span>
        </div>""", unsafe_allow_html=True)
    st.markdown("<div style='height:.6rem'></div>", unsafe_allow_html=True)

# Input
guess_val = st.number_input(
    "Your guess",
    min_value=1, max_value=100,
    value=None,
    placeholder="Enter 1 – 100",
    label_visibility="collapsed",
    key=f"guess_input_{s.count}",
)

if st.button("Submit guess"):
    if guess_val is None:
        st.warning("Enter a number between 1 and 100.")
    else:
        guess_int = int(guess_val)
        s.count += 1
        if guess_int == s.number:
            s.status = "won"
            st.rerun()
        elif guess_int > s.number:
            s.history.append((guess_int, "high"))
            s.last_fb = "high"
        else:
            s.history.append((guess_int, "low"))
            s.last_fb = "low"

        if s.count >= MAX_CHANCES and s.status == "playing":
            s.status = "lost"
        st.rerun()

# Inline feedback (latest only, before history fills)
if s.last_fb == "high":
    st.markdown('<div class="feedback fb-high">Too high — guess lower</div>', unsafe_allow_html=True)
elif s.last_fb == "low":
    st.markdown('<div class="feedback fb-low">Too low — guess higher</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<p style="text-align:center; color:#3a3a3a; font-size:.72rem;
   letter-spacing:.1em; text-transform:uppercase; margin-top:3rem;">
  Numeral &nbsp;·&nbsp; 1 in 100
</p>
""", unsafe_allow_html=True)