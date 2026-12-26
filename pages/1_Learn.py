import streamlit as st
import sympy as sp

# ==========================================
# 0. CURRICULUM DATA (SENIOR PHASE & FET)
# ==========================================
LESSONS = {
    "Senior Phase": [
        {
            "id": "sr_1",
            "title": "Variables & Expressions",
            "subtitle": "1 · Start lesson",
            "xp": 60,
            "icon": "⚡",
            "items": [
                {
                    "name": "Linear Balance",
                    "prompt": "Solve for $x$:",
                    "latex": "2x = 14",
                    "ans": "7",
                    "type": "num",
                    "chips": ["5", "7", "9", "12"],
                    "hint": "Divide both sides of the equation by 2.",
                    "solution": "x = 14 / 2 = 7",
                },
                {
                    "name": "Fraction Match",
                    "prompt": "Find the missing numerator $x$:",
                    "latex": "\\frac{x}{8} = \\frac{3}{8}",
                    "ans": "3",
                    "type": "num",
                    "chips": ["2", "3", "6", "8"],
                    "hint": "Denominators match, so x = 3.",
                    "solution": "x = 3",
                },
                {
                    "name": "Two-Step Solve",
                    "prompt": "Solve for $x$:",
                    "latex": "3x + 4 = 19",
                    "ans": "5",
                    "type": "num",
                    "chips": ["4", "5", "6", "8"],
                    "hint": "Subtract 4 first, then divide by 3.",
                    "solution": "3x = 15 → x = 5",
                },
                {
                    "name": "Substitution",
                    "prompt": "Evaluate when $x = 4$:",
                    "latex": "5x - 6",
                    "ans": "14",
                    "type": "num",
                    "chips": ["12", "14", "16", "20"],
                    "hint": "5(4) - 6 = 20 - 6.",
                    "solution": "14",
                },
            ],
        },
        {
            "id": "sr_2",
            "title": "Linear Equations",
            "subtitle": "2 · Equations & balance",
            "xp": 70,
            "icon": "Σ",
            "items": [
                {
                    "name": "Shift Constant",
                    "prompt": "Solve for $x$:",
                    "latex": "x + 9 = 21",
                    "ans": "12",
                    "type": "num",
                    "chips": ["10", "12", "14", "30"],
                    "hint": "Subtract 9 from 21.",
                    "solution": "x = 12",
                },
                {
                    "name": "Negative Coefficient",
                    "prompt": "Solve for $x$:",
                    "latex": "-4x = 24",
                    "ans": "-6",
                    "type": "num",
                    "chips": ["-8", "-6", "6", "20"],
                    "hint": "Divide 24 by -4.",
                    "solution": "x = -6",
                },
                {
                    "name": "Brackets First",
                    "prompt": "Solve for $x$:",
                    "latex": "2(x - 3) = 10",
                    "ans": "8",
                    "type": "num",
                    "chips": ["5", "6", "8", "13"],
                    "hint": "Divide by 2 → x - 3 = 5 → x = 8.",
                    "solution": "x = 8",
                },
                {
                    "name": "Variables Both Sides",
                    "prompt": "Solve for $x$:",
                    "latex": "5x = 2x + 15",
                    "ans": "5",
                    "type": "num",
                    "chips": ["3", "5", "7", "15"],
                    "hint": "3x = 15 → x = 5.",
                    "solution": "x = 5",
                },
            ],
        },
        {
            "id": "sr_3",
            "title": "Exponents & Powers",
            "subtitle": "3 · Index laws",
            "xp": 80,
            "icon": "x²",
            "items": [
                {
                    "name": "Product Law",
                    "prompt": "Evaluate:",
                    "latex": "2^3 \\times 2^2",
                    "ans": "32",
                    "type": "num",
                    "chips": ["12", "20", "32", "64"],
                    "hint": "2^(3+2) = 2^5 = 32.",
                    "solution": "32",
                },
                {
                    "name": "Quotient Law",
                    "prompt": "Evaluate:",
                    "latex": "3^4 \\div 3^2",
                    "ans": "9",
                    "type": "num",
                    "chips": ["3", "6", "9", "27"],
                    "hint": "3^(4-2) = 3^2 = 9.",
                    "solution": "9",
                },
                {
                    "name": "Power Sum",
                    "prompt": "Evaluate:",
                    "latex": "5^2 + 2^3",
                    "ans": "33",
                    "type": "num",
                    "chips": ["17", "25", "31", "33"],
                    "hint": "25 + 8 = 33.",
                    "solution": "33",
                },
                {
                    "name": "Index Equation",
                    "prompt": "Solve for $x$:",
                    "latex": "2^x = 16",
                    "ans": "4",
                    "type": "num",
                    "chips": ["3", "4", "6", "8"],
                    "hint": "2^4 = 16.",
                    "solution": "x = 4",
                },
            ],
        },
        {
            "id": "sr_4",
            "title": "Triangles & Pythagoras",
            "subtitle": "4 · Right-angled geometry",
            "xp": 90,
            "icon": "△",
            "items": [
                {
                    "name": "3-4-5 Triad",
                    "prompt": "Find hypotenuse $c$:",
                    "latex": "c = \\sqrt{3^2 + 4^2}",
                    "ans": "5",
                    "type": "num",
                    "chips": ["5", "7", "12", "25"],
                    "hint": "√(9 + 16) = √25.",
                    "solution": "5",
                },
                {
                    "name": "5-12-13 Triad",
                    "prompt": "Find hypotenuse $c$:",
                    "latex": "c = \\sqrt{5^2 + 12^2}",
                    "ans": "13",
                    "type": "num",
                    "chips": ["10", "13", "15", "17"],
                    "hint": "√(25 + 144) = √169.",
                    "solution": "13",
                },
                {
                    "name": "Scaled Triad",
                    "prompt": "Find hypotenuse $c$:",
                    "latex": "c = \\sqrt{6^2 + 8^2}",
                    "ans": "10",
                    "type": "num",
                    "chips": ["8", "10", "12", "14"],
                    "hint": "√(36 + 64) = √100.",
                    "solution": "10",
                },
                {
                    "name": "Missing Leg",
                    "prompt": "Find leg $b$:",
                    "latex": "b = \\sqrt{15^2 - 9^2}",
                    "ans": "12",
                    "type": "num",
                    "chips": ["6", "9", "12", "18"],
                    "hint": "√(225 - 81) = √144.",
                    "solution": "12",
                },
            ],
        },
    ],
    "FET Advanced": [
        {
            "id": "fet_1",
            "title": "Polynomial Differentiation",
            "subtitle": "1 · Start lesson",
            "xp": 80,
            "icon": "⚡",
            "items": [
                {
                    "name": "Power Rule I",
                    "prompt": "Find $\\frac{dy}{dx}$:",
                    "latex": "y = 3x^2",
                    "ans": "6*x",
                    "type": "sym",
                    "chips": ["6*x", "3*x", "9*x^2", "6"],
                    "hint": "Multiply 2 by 3 and lower the power to 1.",
                    "solution": "6*x",
                },
                {
                    "name": "Power Rule II",
                    "prompt": "Find $\\frac{dy}{dx}$:",
                    "latex": "y = 4x^3",
                    "ans": "12*x^2",
                    "type": "sym",
                    "chips": ["12*x^2", "7*x^2", "12*x^3", "4*x^2"],
                    "hint": "3 × 4 = 12, new power is 2.",
                    "solution": "12*x^2",
                },
                {
                    "name": "Sum Rule",
                    "prompt": "Find $\\frac{d}{dx}$:",
                    "latex": "2x^3 + 5x",
                    "ans": "6*x^2 + 5",
                    "type": "sym",
                    "chips": ["6*x^2 + 5", "6*x^2", "2*x^2 + 5", "6*x + 5"],
                    "hint": "Differentiate each term separately.",
                    "solution": "6*x^2 + 5",
                },
                {
                    "name": "Point Slope",
                    "prompt": "Evaluate $f'(2)$ for $f(x) = x^2$:",
                    "latex": "f'(2)",
                    "ans": "4",
                    "type": "num",
                    "chips": ["2", "4", "6", "8"],
                    "hint": "f'(x) = 2x → f'(2) = 4.",
                    "solution": "4",
                },
            ],
        },
        {
            "id": "fet_2",
            "title": "Functions & Graphs",
            "subtitle": "2 · Turning points & shifts",
            "xp": 90,
            "icon": "∫",
            "items": [
                {
                    "name": "Function Output",
                    "prompt": "Find $f(3)$ for $f(x) = 2x^2 - 1$:",
                    "latex": "f(3)",
                    "ans": "17",
                    "type": "num",
                    "chips": ["11", "17", "18", "19"],
                    "hint": "2(9) - 1 = 17.",
                    "solution": "17",
                },
                {
                    "name": "Y-Intercept",
                    "prompt": "y-intercept of $y = 3(x-2)^2 + 5$:",
                    "latex": "y(0)",
                    "ans": "17",
                    "type": "num",
                    "chips": ["5", "11", "17", "21"],
                    "hint": "3(-2)^2 + 5 = 17.",
                    "solution": "17",
                },
                {
                    "name": "Turning X",
                    "prompt": "x-value of turning point for $y=(x+4)^2-3$:",
                    "latex": "x_{tp}",
                    "ans": "-4",
                    "type": "num",
                    "chips": ["-4", "-3", "3", "4"],
                    "hint": "x + 4 = 0 → x = -4.",
                    "solution": "-4",
                },
                {
                    "name": "Turning Y",
                    "prompt": "y-value of turning point for $y=(x+4)^2-3$:",
                    "latex": "y_{tp}",
                    "ans": "-3",
                    "type": "num",
                    "chips": ["-4", "-3", "3", "4"],
                    "hint": "Vertical shift is -3.",
                    "solution": "-3",
                },
            ],
        },
        {
            "id": "fet_3",
            "title": "Factorising Quadratics",
            "subtitle": "3 · Roots & factors",
            "xp": 100,
            "icon": "x²",
            "items": [
                {
                    "name": "Largest Root",
                    "prompt": "Largest root of:",
                    "latex": "x^2 - 5x + 6 = 0",
                    "ans": "3",
                    "type": "num",
                    "chips": ["2", "3", "5", "6"],
                    "hint": "(x - 2)(x - 3) = 0.",
                    "solution": "3",
                },
                {
                    "name": "Difference of Squares",
                    "prompt": "Positive root of:",
                    "latex": "x^2 - 9 = 0",
                    "ans": "3",
                    "type": "num",
                    "chips": ["-3", "3", "6", "9"],
                    "hint": "x = ±3.",
                    "solution": "3",
                },
                {
                    "name": "Mixed Signs",
                    "prompt": "Positive root of:",
                    "latex": "x^2 + x - 12 = 0",
                    "ans": "3",
                    "type": "num",
                    "chips": ["2", "3", "4", "6"],
                    "hint": "(x + 4)(x - 3) = 0.",
                    "solution": "3",
                },
                {
                    "name": "Sum of Roots",
                    "prompt": "Sum of roots of:",
                    "latex": "x^2 - 7x + 10 = 0",
                    "ans": "7",
                    "type": "num",
                    "chips": ["5", "7", "10", "12"],
                    "hint": "2 + 5 = 7.",
                    "solution": "7",
                },
            ],
        },
        {
            "id": "fet_4",
            "title": "Sequences & Series",
            "subtitle": "4 · Arithmetic & geometric",
            "xp": 110,
            "icon": "∑",
            "items": [
                {
                    "name": "Common Difference",
                    "prompt": "Next term in $3, 7, 11, 15, \\dots$:",
                    "latex": "T_5",
                    "ans": "19",
                    "type": "num",
                    "chips": ["17", "18", "19", "21"],
                    "hint": "Add 4 each time.",
                    "solution": "19",
                },
                {
                    "name": "Common Ratio",
                    "prompt": "Next term in $2, 6, 18, \\dots$:",
                    "latex": "T_4",
                    "ans": "54",
                    "type": "num",
                    "chips": ["24", "36", "54", "72"],
                    "hint": "Multiply by 3.",
                    "solution": "54",
                },
                {
                    "name": "Arithmetic Sum",
                    "prompt": "Sum of first 4 terms of $2, 4, 6, 8$:",
                    "latex": "S_4",
                    "ans": "20",
                    "type": "num",
                    "chips": ["16", "18", "20", "24"],
                    "hint": "2 + 4 + 6 + 8.",
                    "solution": "20",
                },
                {
                    "name": "Nth Term",
                    "prompt": "Find $T_6$ for $T_n = 3n + 1$:",
                    "latex": "T_6",
                    "ans": "19",
                    "type": "num",
                    "chips": ["16", "18", "19", "21"],
                    "hint": "3(6) + 1 = 19.",
                    "solution": "19",
                },
            ],
        },
    ],
}

# ==========================================
# 1. PHASE PALETTES (GOLD VS CRIMSON-ROSE)
# ==========================================
PHASE_THEMES = {
    "Senior Phase": {
        "accent": "#fbbf24",
        "accent_bright": "#fde047",
        "accent_bg": "rgba(251, 191, 36, 0.16)",
        "accent_glow": "rgba(251, 191, 36, 0.30)",
        "ribbon": "rgba(251, 191, 36, 0.25)",
        "btn_grad": "linear-gradient(90deg, #d97706, #fbbf24)",
        "btn_text": "#090b14",
        "grade_label": "GRADES 7–9 · LEARNING PATH",
    },
    "FET Advanced": {
        "accent": "#f43f5e",
        "accent_bright": "#fb7185",
        "accent_bg": "rgba(244, 63, 94, 0.16)",
        "accent_glow": "rgba(244, 63, 94, 0.32)",
        "ribbon": "rgba(244, 63, 94, 0.28)",
        "btn_grad": "linear-gradient(90deg, #be123c, #f43f5e)",
        "btn_text": "#fff1f2",
        "grade_label": "GRADES 10–12 · LEARNING PATH",
    },
}

# ==========================================
# 2. SESSION STATE DEFAULTS
# ==========================================
defaults = {
    "phase": "Senior Phase",
    "done_units": [],
    "done_steps": {},
    "sheet_idx": None,
    "runner_unit": None,
    "runner_step": 0,
    "runner_feedback": None,
    "show_hint": False,
    "xp": 0,
    "keys": 5,
    "streak": 1,
    "correct": 0,
    "lang": "EN",
}
for k, v in defaults.items():
    st.session_state.setdefault(k, v)

phase = st.session_state.phase
units = LESSONS[phase]
theme = PHASE_THEMES[phase]

accent = theme["accent"]
accent_bright = theme["accent_bright"]
accent_bg = theme["accent_bg"]
accent_glow = theme["accent_glow"]
ribbon_stroke = theme["ribbon"]
btn_grad = theme["btn_grad"]
btn_text = theme["btn_text"]
grade_label = theme["grade_label"]

sr_active = phase == "Senior Phase"
fet_active = phase == "FET Advanced"

# ==========================================
# 3. THEME CSS (PHASE-LOCKED ACCENTS)
# ==========================================
st.markdown(
    f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');
      .stApp {{
        background: radial-gradient(circle at 50% 0%, #11152c 0%, #050814 58%, #040610 100%);
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
        padding-bottom: 92px;
      }}
      .om-pills {{ display:flex; gap:8px; flex-wrap:wrap; }}
      .om-pill {{
        border-radius:999px; padding:5px 11px; font-size:12px; font-weight:700;
        border:1px solid rgba(255,255,255,0.12); background:rgba(19,18,39,0.9);
      }}
      .om-phase-banner {{
        background:linear-gradient(180deg, {accent_bg} 0%, rgba(16,15,34,0.94) 100%);
        border:1.6px solid {accent}; border-radius:20px; padding:20px 22px; margin:12px 0 22px 0;
        box-shadow:0 0 26px {accent_glow};
      }}
      .om-prog-track {{
        height:6px; background:rgba(255,255,255,0.12); border-radius:999px;
        overflow:hidden; margin:12px 0 6px 0;
      }}
      .om-prog-fill {{
        height:100%; background:{btn_grad}; border-radius:999px;
      }}
      .om-path-stage {{
        position:relative; max-width:440px; margin:0 auto 24px auto; padding:8px 0 18px 0;
      }}
      .om-path-svg {{
        position:absolute; left:0; top:24px; width:100%; height:92%;
        pointer-events:none; z-index:0;
      }}
      .om-node-card {{
        position:relative; z-index:1; border-radius:22px; padding:18px 16px;
        text-align:center; backdrop-filter:blur(8px);
      }}
      .om-node-active {{
        background:linear-gradient(180deg, {accent_bg} 0%, rgba(17,15,35,0.96) 100%);
        border:1.8px solid {accent};
        box-shadow:0 0 28px {accent_glow};
      }}
      .om-node-done {{
        background:linear-gradient(180deg, rgba(16,185,129,0.16) 0%, rgba(17,15,35,0.96) 100%);
        border:1.8px solid #34d399;
      }}
      .om-node-locked {{
        background:rgba(16,15,33,0.90);
        border:1px solid rgba(255,255,255,0.08);
      }}
      .om-icon-box {{
        width:50px; height:50px; border-radius:14px; margin:0 auto 10px auto;
        display:flex; align-items:center; justify-content:center; font-size:22px; font-weight:800;
      }}
      .om-sheet {{
        background:linear-gradient(180deg, #171533 0%, #0d0c1f 100%);
        border:1.8px solid {accent}; border-radius:22px; padding:18px;
        margin:12px 0 20px 0; box-shadow:0 16px 36px rgba(0,0,0,0.55);
      }}
      .om-sheet-row {{
        display:flex; justify-content:space-between; align-items:center;
        background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.08);
        border-radius:12px; padding:10px 12px; margin-top:8px; font-size:13px;
      }}
      /* Phase selector buttons tinted to each track's signature color */
      div[data-testid="stHorizontalBlock"] .stButton > button {{
        border-radius:999px !important;
        font-weight:700 !important;
      }}
      .om-bottom-nav {{
        position:fixed; left:0; right:0; bottom:0; z-index:999;
        display:flex; justify-content:space-around; align-items:center;
        background:#070a14; border-top:1px solid rgba(255,255,255,0.09);
        padding:8px 6px 10px 6px;
      }}
      .om-nav-item {{
        display:flex; flex-direction:column; align-items:center; gap:3px;
        text-decoration:none; color:#94a3b8; font-size:11px; font-weight:600;
        padding:6px 12px; border-radius:14px;
      }}
      .om-nav-active {{
        background:#38bdf8; color:#050814 !important; font-weight:800;
      }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Top HUD pills + EN/AF toggle
h_left, h_right = st.columns([4, 1])
with h_left:
    st.markdown(
        f"""
        <div class="om-pills">
          <span class="om-pill" style="color:#fbbf24;border-color:rgba(251,191,36,0.45);">🪙 {st.session_state.xp} XP</span>
          <span class="om-pill" style="color:#38bdf8;border-color:rgba(56,189,248,0.45);">🔑 {st.session_state.keys}</span>
          <span class="om-pill" style="color:#fb923c;border-color:rgba(251,146,60,0.45);">🔥 {st.session_state.streak}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with h_right:
    if st.button(st.session_state.lang, key="lang_toggle"):
        st.session_state.lang = "AF" if st.session_state.lang == "EN" else "EN"
        st.rerun()

# ==========================================
# 4. STEP-BY-STEP EXERCISE RUNNER
# ==========================================
if st.session_state.runner_unit is not None:
    u_idx = st.session_state.runner_unit
    unit = units[u_idx]
    step = st.session_state.runner_step
    total_steps = len(unit["items"])
    item = unit["items"][step]
    pct_step = int(((step + 1) / total_steps) * 100)

    c_back, c_bar = st.columns([1.2, 4.8])
    with c_back:
        if st.button("✕ Exit", key="exit_runner"):
            st.session_state.runner_unit = None
            st.session_state.runner_step = 0
            st.session_state.runner_feedback = None
            st.session_state.show_hint = False
            st.rerun()
    with c_bar:
        st.markdown(
            f"<div class='om-prog-track'><div class='om-prog-fill' style='width:{pct_step}%;'></div></div>"
            f"<small style='color:#94a3b8;'>{unit['title']} · {step + 1}/{total_steps}</small>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="om-phase-banner">
          <span style="color:{accent};font-size:11px;font-weight:800;letter-spacing:1px;">{phase.upper()} · {item['name'].upper()}</span>
          <h3 style="margin:6px 0 4px 0;">{item['prompt']}</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.latex(item["latex"])

    draft_key = f"draft_{unit['id']}_{step}"
    st.session_state.setdefault(draft_key, "")

    chip_cols = st.columns(len(item["chips"]))
    for c_i, chip in enumerate(item["chips"]):
        if chip_cols[c_i].button(chip, key=f"chip_{unit['id']}_{step}_{c_i}"):
            st.session_state[draft_key] = chip
            st.session_state.runner_feedback = None
            st.rerun()

    ans = st.text_input("Your answer", key=draft_key, placeholder="Type your answer")

    b_check, b_hint = st.columns([3, 1])
    with b_check:
        if st.button("Check answer", key="check_step", use_container_width=True):
            ok = False
            try:
                if item.get("type") == "sym":
                    ok = sp.simplify(sp.sympify(ans) - sp.sympify(item["ans"])) == 0
                else:
                    ok = float(ans.strip()) == float(item["ans"])
            except Exception:
                ok = False

            if ok:
                st.session_state.correct += 1
                st.session_state.done_steps.setdefault(unit["id"], set()).add(step)
                st.session_state.runner_feedback = ("ok", f"Correct! Worked solution: {item['solution']}")
            else:
                st.session_state.runner_feedback = ("err", "Not quite yet — try a hint or another chip.")
    with b_hint:
        if st.button("Hint", key="toggle_hint", use_container_width=True):
            st.session_state.show_hint = not st.session_state.show_hint

    if st.session_state.show_hint:
        st.info(item["hint"])

    fb = st.session_state.runner_feedback
    if fb:
        kind, msg = fb
        if kind == "ok":
            st.success(msg)
            if step + 1 < total_steps:
                if st.button("Continue →", key="next_step", use_container_width=True):
                    st.session_state.runner_step += 1
                    st.session_state.runner_feedback = None
                    st.session_state.show_hint = False
                    st.rerun()
            else:
                if st.button(f"Complete Lesson (+{unit['xp']} XP)", key="finish_unit", use_container_width=True):
                    if unit["id"] not in st.session_state.done_units:
                        st.session_state.done_units.append(unit["id"])
                        st.session_state.xp += unit["xp"]
                    st.session_state.runner_unit = None
                    st.session_state.runner_step = 0
                    st.session_state.runner_feedback = None
                    st.session_state.show_hint = False
                    st.rerun()
        else:
            st.error(msg)
            st.caption(f"Solution: {item['solution']}")
    st.stop()

# ==========================================
# 5. PHASE HEADER & PROGRESS BANNER
# ==========================================
st.markdown("<span style='color:#38bdf8;font-size:11px;font-weight:800;letter-spacing:1.2px;'>YOUR LEARNING SPACE</span>", unsafe_allow_html=True)
st.markdown("<h1 style='margin:4px 0 6px 0;font-size:32px;'>Choose a learning phase</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8;margin:0 0 14px 0;font-size:14px;'>Choose a lesson to begin your learning path.</p>", unsafe_allow_html=True)

p1, p2 = st.columns([1.15, 1.15])
with p1:
    sr_bg = "rgba(251,191,36,0.18)" if sr_active else "rgba(19,18,39,0.85)"
    sr_border = "#fbbf24" if sr_active else "rgba(251,191,36,0.28)"
    st.markdown(
        f"<div style='border:1.5px solid {sr_border};background:{sr_bg};border-radius:999px;padding:2px 6px;margin-bottom:-46px;pointer-events:none;text-align:center;color:#fbbf24;font-weight:800;font-size:13px;'>Σ Senior Phase</div>",
        unsafe_allow_html=True,
    )
    if st.button("Σ Senior Phase", key="btn_sr", use_container_width=True):
        st.session_state.phase = "Senior Phase"
        st.session_state.sheet_idx = None
        st.rerun()
with p2:
    fet_bg = "rgba(244,63,94,0.18)" if fet_active else "rgba(19,18,39,0.85)"
    fet_border = "#f43f5e" if fet_active else "rgba(244,63,94,0.28)"
    st.markdown(
        f"<div style='border:1.5px solid {fet_border};background:{fet_bg};border-radius:999px;padding:2px 6px;margin-bottom:-46px;pointer-events:none;text-align:center;color:#fb7185;font-weight:800;font-size:13px;'>∫ FET Advanced</div>",
        unsafe_allow_html=True,
    )
    if st.button("∫ FET Advanced", key="btn_fet", use_container_width=True):
        st.session_state.phase = "FET Advanced"
        st.session_state.sheet_idx = None
        st.rerun()

done_count = sum(1 for u in units if u["id"] in st.session_state.done_units)
pct = int((done_count / len(units)) * 100)
active_unit = units[min(done_count, len(units) - 1)]

st.markdown(
    f"""
    <div class="om-phase-banner">
      <div style="color:{accent};font-size:11px;font-weight:800;letter-spacing:1.2px;">{grade_label}</div>
      <h2 style="margin:6px 0 2px 0;">{active_unit['title']}</h2>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:#cbd5e1;">
        <span>{done_count} / {len(units)} lessons complete</span>
        <span>{pct}%</span>
      </div>
      <div class="om-prog-track"><div class="om-prog-fill" style="width:{pct}%;"></div></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 6. EXERCISE SHEET POPUP (WHEN TAPPED)
# ==========================================
if st.session_state.sheet_idx is not None:
    s_idx = st.session_state.sheet_idx
    s_unit = units[s_idx]
    done_set = st.session_state.done_steps.get(s_unit["id"], set())

    st.markdown(
        f"""
        <div class="om-sheet">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="color:{accent};font-size:11px;font-weight:800;letter-spacing:1px;">{phase.upper()} · EXERCISE SHEET</span>
            <span style="color:{accent_bright};font-size:12px;font-weight:700;">+{s_unit['xp']} XP</span>
          </div>
          <h3 style="margin:6px 0 2px 0;">{s_unit['title']}</h3>
          <small style="color:#94a3b8;">{len(s_unit['items'])} questions in this exercise</small>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for idx_q, it in enumerate(s_unit["items"]):
        mark = "✓" if idx_q in done_set else f"{idx_q + 1}"
        col_m = "#34d399" if idx_q in done_set else accent
        st.markdown(
            f"""
            <div class="om-sheet-row">
              <span><b style="color:{col_m};margin-right:8px;">{mark}</b>{it['name']}</span>
              <span style="color:#94a3b8;font-family:monospace;">{it['latex']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c_start, c_close = st.columns([2, 1])
    with c_start:
        if st.button("▶ Start Exercise", key="start_sheet", use_container_width=True):
            st.session_state.runner_unit = s_idx
            st.session_state.runner_step = 0
            st.session_state.runner_feedback = None
            st.session_state.show_hint = False
            st.session_state.sheet_idx = None
            st.rerun()
    with c_close:
        if st.button("Close", key="close_sheet", use_container_width=True):
            st.session_state.sheet_idx = None
            st.rerun()

# ==========================================
# 7. WINDING S-CURVE PATH & STAGGERED CARDS
# ==========================================
st.markdown(
    f"""
    <div class="om-path-stage">
      <svg class="om-path-svg" viewBox="0 0 400 720" preserveAspectRatio="none">
        <path d="M 200 60 C 350 130, 355 210, 295 270 C 215 345, 75 360, 105 450 C 135 535, 315 545, 225 655"
              fill="none" stroke="{ribbon_stroke}" stroke-width="22" stroke-linecap="round" />
      </svg>
    """,
    unsafe_allow_html=True,
)

layout_cols = [
    [0.4, 2.2, 0.4],
    [1.2, 2.2, 0.0],
    [0.0, 2.2, 1.2],
    [0.6, 2.2, 0.6],
]

for i, unit in enumerate(units):
    is_done = unit["id"] in st.session_state.done_units
    unlocked = is_done or i == 0 or units[i - 1]["id"] in st.session_state.done_units

    cols = st.columns(layout_cols[i % len(layout_cols)])
    with cols[1]:
        if is_done:
            card_cls = "om-node-card om-node-done"
            icon_style = "background:rgba(52,211,153,0.18);color:#34d399;border:1.5px solid #34d399;"
            glyph = "✓"
            sub = "Completed"
            sub_col = "#34d399"
        elif unlocked:
            card_cls = "om-node-card om-node-active"
            icon_style = f"background:{accent_bg};color:{accent_bright};border:1.5px solid {accent};"
            glyph = unit["icon"]
            sub = unit["subtitle"]
            sub_col = accent_bright
        else:
            card_cls = "om-node-card om-node-locked"
            icon_style = f"background:{accent_bg};opacity:0.45;color:{accent};border:1px solid rgba(255,255,255,0.09);"
            glyph = "🔒"
            sub = "Complete the lesson before this one to unlock it."
            sub_col = "#64748b"

        st.markdown(
            f"""
            <div class="{card_cls}">
              <div class="om-icon-box" style="{icon_style}">{glyph}</div>
              <div style="font-weight:800;font-size:15px;color:#f8fafc;">{unit['title']}</div>
              <div style="font-size:11px;color:{sub_col};margin-top:4px;line-height:1.35;">{sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        btn_txt = "Open Exercise Sheet" if unlocked else "Locked"
        if st.button(btn_txt, key=f"open_unit_{unit['id']}", disabled=not unlocked, use_container_width=True):
            st.session_state.sheet_idx = i
            st.rerun()

    if i < len(units) - 1:
        st.markdown("<div style='height:26px;'></div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 8. FIXED BOTTOM NAVIGATION BAR
# ==========================================
st.markdown(
    """
    <div class="om-bottom-nav">
      <a class="om-nav-item" href="/" target="_self">🏠<span>Home</span></a>
      <a class="om-nav-item om-nav-active" href="/Learn" target="_self">🎓<span>Learn</span></a>
      <a class="om-nav-item" href="/Practice" target="_self">📖<span>Practice</span></a>
      <a class="om-nav-item" href="/Papers_&_Memos" target="_self">📄<span>Papers</span></a>
      <a class="om-nav-item" href="/Memos" target="_self">✅<span>Memos</span></a>
      <a class="om-nav-item" href="/Board_&_Profile" target="_self">🏆<span>Board</span></a>
      <a class="om-nav-item" href="/Profile" target="_self">👤<span>Profile</span></a>
    </div>
    """,
    unsafe_allow_html=True,
)
