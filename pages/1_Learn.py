import time
import streamlit as st
import sympy as sp
import math_engine as me

st.markdown(
    "<span style='color:#06b6d4; font-size:11px; font-weight:bold;'>YOUR LEARNING SPACE</span>",
    unsafe_allow_html=True,
)
st.markdown("<h2 style='margin-top:0;'>Choose a learning phase</h2>", unsafe_allow_html=True)
st.markdown(
    "<p style='color:#94a3b8; font-size:13px;'>Choose a lesson to begin your learning path.</p>",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    if st.button("Σ Senior Phase (Gr 7-9)"):
        st.session_state.phase = "Senior Phase"
        st.session_state.curr_q = None
        st.rerun()
with col2:
    if st.button("∫ FET Advanced (Gr 10-12)"):
        st.session_state.phase = "FET Advanced"
        st.session_state.curr_q = None
        st.rerun()

phase = st.session_state.get("phase", "Senior Phase")
accent = "#fbbf24" if phase == "Senior Phase" else "#f43f5e"
label = "GRADES 7–9 · LEARNING PATH" if phase == "Senior Phase" else "GRADES 10–12 · LEARNING PATH"
unit_title = "Variables & Expressions" if phase == "Senior Phase" else "Calculus & Quadratics"

st.markdown(
    f"""
<div style="background:#13112b; border:1px solid #232046; border-radius:16px; padding:20px; margin:18px 0;">
    <span style="color:{accent}; font-size:10px; font-weight:bold; letter-spacing:1px;">{label}</span>
    <h3 style="margin:5px 0;">{unit_title}</h3>
    <div style="background:#1e1b40; border-radius:8px; height:8px; margin:12px 0;">
        <div style="width:25%; background:{accent}; height:100%; border-radius:8px;"></div>
    </div>
    <div style="display:flex; justify-content:space-between; font-size:11px; color:#94a3b8;">
        <span>1 / 4 lessons complete</span>
        <span>25%</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Winding S-curve path (SVG trail + offset nodes)
st.markdown(
    """
<div style="position:relative; width:100%; max-width:360px; height:390px; margin:10px auto 22px auto;">
  <svg viewBox="0 0 360 390" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none;">
    <path d="M 180 48 C 295 85, 295 125, 255 150 C 185 190, 75 195, 95 250 C 115 300, 255 295, 265 342"
          fill="none" stroke="#2a2654" stroke-width="14" stroke-linecap="round" />
    <path d="M 180 48 C 295 85, 295 125, 255 150"
          fill="none" stroke="#10b981" stroke-width="14" stroke-linecap="round" />
  </svg>

  <div style="position:absolute; left:50%; top:16px; transform:translateX(-50%); width:64px; height:64px;
              background:#10b981; border-radius:20px; display:flex; align-items:center; justify-content:center;
              font-size:26px; color:#fff; border:3px solid #ecfdf5; box-shadow:0 0 18px rgba(16,185,129,0.45);">✔</div>

  <div style="position:absolute; left:71%; top:118px; transform:translateX(-50%); width:72px; height:72px;
              background:linear-gradient(135deg,#fbbf24,#f59e0b); border-radius:22px; display:flex;
              align-items:center; justify-content:center; font-size:30px; color:#111827; border:3px solid #fff;
              box-shadow:0 0 24px rgba(251,191,36,0.65);">⚡</div>

  <div style="position:absolute; left:26%; top:218px; transform:translateX(-50%); width:62px; height:62px;
              background:#1e1b40; border-radius:18px; display:flex; align-items:center; justify-content:center;
              font-size:22px; color:#94a3b8; border:2px solid #332e66;">🔒</div>

  <div style="position:absolute; left:74%; top:310px; transform:translateX(-50%); width:62px; height:62px;
              background:#1e1b40; border-radius:18px; display:flex; align-items:center; justify-content:center;
              font-size:22px; color:#94a3b8; border:2px solid #332e66;">🔒</div>
</div>
""",
    unsafe_allow_html=True,
)

if "curr_q" not in st.session_state or st.session_state.curr_q is None:
    st.session_state.curr_q = (
        me.generate_senior_question() if phase == "Senior Phase" else me.generate_fet_question()
    )

q = st.session_state.curr_q
st.write(q["prompt"])
st.latex(q["latex"])

with st.form("learn_form", clear_on_submit=True):
    ans = st.text_input("Your answer", placeholder="Type your answer")
    if st.form_submit_button("Check answer"):
        try:
            if q.get("type") == "symbolic":
                correct = sp.simplify(sp.sympify(ans) - sp.sympify(q["answer_str"])) == 0
            else:
                correct = float(ans) == float(q["answer"])
        except Exception:
            correct = False

        if correct:
            st.success("Correct! +20 XP")
            st.session_state.xp = st.session_state.get("xp", 0) + 20
            st.session_state.curr_q = None
            time.sleep(0.5)
            st.rerun()
        else:
            st.error("Incorrect. Try again!")
            
