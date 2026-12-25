import time
import streamlit as st
import sympy as sp
import math_engine as me

# ==========================================
# LESSON CATALOGUE (EXERCISES PER PHASE)
# ==========================================
LESSONS = {
    "Senior Phase": [
        {
            "id": "sr_1",
            "title": "Variables & Expressions",
            "subtitle": "Linear equations & substitution",
            "xp_reward": 40,
            "questions": [
                {"prompt": "Solve for $x$:", "latex": "2x = 14", "answer": 7, "type": "numeric"},
                {"prompt": "Find the missing numerator $x$:", "latex": "\\frac{x}{8} = \\frac{3}{8}", "answer": 3, "type": "numeric"},
                {"prompt": "Solve for $x$:", "latex": "3x + 4 = 19", "answer": 5, "type": "numeric"},
                {"prompt": "Evaluate when $x = 4$:", "latex": "5x - 6", "answer": 14, "type": "numeric"},
            ],
        },
        {
            "id": "sr_2",
            "title": "Exponents & Powers",
            "subtitle": "Product & quotient laws",
            "xp_reward": 50,
            "questions": [
                {"prompt": "Simplify:", "latex": "2^3 \\times 2^2", "answer": 32, "type": "numeric"},
                {"prompt": "Simplify:", "latex": "3^4 \\div 3^2", "answer": 9, "type": "numeric"},
                {"prompt": "Evaluate:", "latex": "5^2 + 2^3", "answer": 33, "type": "numeric"},
                {"prompt": "Solve for $x$ if $2^x = 16$:", "latex": "2^x = 16", "answer": 4, "type": "numeric"},
            ],
        },
        {
            "id": "sr_3",
            "title": "Triangles & Pythagoras",
            "subtitle": "Right-angled side lengths",
            "xp_reward": 60,
            "questions": [
                {"prompt": "Find hypotenuse $c$:", "latex": "c = \\sqrt{3^2 + 4^2}", "answer": 5, "type": "numeric"},
                {"prompt": "Find hypotenuse $c$:", "latex": "c = \\sqrt{5^2 + 12^2}", "answer": 13, "type": "numeric"},
                {"prompt": "Find hypotenuse $c$:", "latex": "c = \\sqrt{6^2 + 8^2}", "answer": 10, "type": "numeric"},
                {"prompt": "Find missing leg $b$ if $a=9, c=15$:", "latex": "b = \\sqrt{15^2 - 9^2}", "answer": 12, "type": "numeric"},
            ],
        },
        {
            "id": "sr_4",
            "title": "Ratios & Proportions",
            "subtitle": "Equivalent fractions & scaling",
            "xp_reward": 60,
            "questions": [
                {"prompt": "Solve for $x$:", "latex": "\\frac{x}{12} = \\frac{3}{4}", "answer": 9, "type": "numeric"},
                {"prompt": "Solve for $x$:", "latex": "\\frac{5}{x} = \\frac{15}{21}", "answer": 7, "type": "numeric"},
                {"prompt": "Share 60 in ratio $2:3$ (larger part):", "latex": "60 \\times \\frac{3}{5}", "answer": 36, "type": "numeric"},
                {"prompt": "Solve for $x$:", "latex": "4:6 = x:9", "answer": 6, "type": "numeric"},
            ],
        },
    ],
    "FET Advanced": [
        {
            "id": "fet_1",
            "title": "Derivatives Basics",
            "subtitle": "Power rule & differentiation",
            "xp_reward": 60,
            "questions": [
                {"prompt": "Find $\\frac{dy}{dx}$:", "latex": "y = 3x^2", "answer_str": "6*x", "type": "symbolic"},
                {"prompt": "Find $\\frac{dy}{dx}$:", "latex": "y = 4x^3", "answer_str": "12*x^2", "type": "symbolic"},
                {"prompt": "Find $\\frac{dy}{dx}$:", "latex": "y = 5x^4", "answer_str": "20*x^3", "type": "symbolic"},
                {"prompt": "Evaluate $f'(2)$ for $f(x)=x^2$:", "latex": "f'(2)", "answer": 4, "type": "numeric"},
            ],
        },
        {
            "id": "fet_2",
            "title": "Quadratic Roots",
            "subtitle": "Factorising & solutions",
            "xp_reward": 70,
            "questions": [
                {"prompt": "Largest root of:", "latex": "x^2 - 5x + 6 = 0", "answer": 3, "type": "numeric"},
                {"prompt": "Positive root of:", "latex": "x^2 - 9 = 0", "answer": 3, "type": "numeric"},
                {"prompt": "Largest root of:", "latex": "x^2 + x - 12 = 0", "answer": 3, "type": "numeric"},
                {"prompt": "Sum of roots of:", "latex": "x^2 - 7x + 10 = 0", "answer": 7, "type": "numeric"},
            ],
        },
        {
            "id": "fet_3",
            "title": "Functions & Shifts",
            "subtitle": "Translations & intercepts",
            "xp_reward": 70,
            "questions": [
                {"prompt": "Find $f(3)$ for $f(x)=2x^2-1$:", "latex": "f(3)", "answer": 17, "type": "numeric"},
                {"prompt": "y-intercept of $y=3(x-2)^2+5$:", "latex": "y(0)", "answer": 17, "type": "numeric"},
                {"prompt": "Turning point x-value of $y=(x+4)^2-3$:", "latex": "x_tp", "answer": -4, "type": "numeric"},
                {"prompt": "Turning point y-value of $y=(x+4)^2-3$:", "latex": "y_tp", "answer": -3, "type": "numeric"},
            ],
        },
        {
            "id": "fet_4",
            "title": "Calculus Challenge",
            "subtitle": "Mixed symbolic practice",
            "xp_reward": 90,
            "questions": [
                {"prompt": "Find $\\frac{d}{dx}$:", "latex": "2x^3 + 5x", "answer_str": "6*x^2 + 5", "type": "symbolic"},
                {"prompt": "Find $\\frac{d}{dx}$:", "latex": "7x^2 - 4x", "answer_str": "14*x - 4", "type": "symbolic"},
                {"prompt": "Slope of $y=x^2$ at $x=5$:", "latex": "m", "answer": 10, "type": "numeric"},
                {"prompt": "Find $\\frac{d}{dx}$:", "latex": "x^5", "answer_str": "5*x^4", "type": "symbolic"},
            ],
        },
    ],
}

st.session_state.setdefault("phase", "Senior Phase")
st.session_state.setdefault("completed_lessons", ["sr_1"])
st.session_state.setdefault("active_lesson_idx", None)
st.session_state.setdefault("xp", 0)

phase = st.session_state.phase
lessons = LESSONS[phase]
accent = "#fbbf24" if phase == "Senior Phase" else "#f43f5e"

# ==========================================
# VIEW A: FULL EXERCISE SHEET FOR TAPPED NODE
# ==========================================
if st.session_state.active_lesson_idx is not None:
    idx = st.session_state.active_lesson_idx
    lesson = lessons[idx]

    if st.button("← Back to Learning Path"):
        st.session_state.active_lesson_idx = None
        st.rerun()

    st.markdown(
        f"""
        <div style="background:#13112b; border:1px solid {accent}; border-radius:16px; padding:18px; margin:12px 0;">
            <span style="color:{accent}; font-size:11px; font-weight:bold;">{phase.upper()} · EXERCISE {idx + 1}</span>
            <h2 style="margin:4px 0;">{lesson['title']}</h2>
            <p style="color:#94a3b8; margin:0; font-size:13px;">{lesson['subtitle']} · Reward: +{lesson['xp_reward']} XP</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form(f"exercise_sheet_{lesson['id']}"):
        responses = []
        for q_idx, q in enumerate(lesson["questions"], start=1):
            st.markdown(
                f"<div style='background:#13112b; border:1px solid #232046; border-radius:14px; padding:14px; margin-top:12px;'>"
                f"<b style='color:#06b6d4;'>Question {q_idx}</b> — {q['prompt']}</div>",
                unsafe_allow_html=True,
            )
            st.latex(q["latex"])
            val = st.text_input(
                f"Answer for Q{q_idx}",
                key=f"ans_{lesson['id']}_{q_idx}",
                placeholder="Type your answer",
            )
            responses.append((q, val))

        submitted = st.form_submit_button("Check All Answers")

    if submitted:
        score = 0
        for q_idx, (q, val) in enumerate(responses, start=1):
            ok = False
            try:
                if q.get("type") == "symbolic":
                    ok = sp.simplify(sp.sympify(val) - sp.sympify(q["answer_str"])) == 0
                else:
                    ok = float(val.strip()) == float(q["answer"])
            except Exception:
                ok = False

            if ok:
                score += 1
                st.success(f"Q{q_idx}: Correct")
            else:
                expected = q.get("answer_str") if q.get("type") == "symbolic" else q.get("answer")
                st.error(f"Q{q_idx}: Incorrect (Expected: {expected})")

        total = len(lesson["questions"])
        st.info(f"Exercise Score: {score} / {total}")

        if score == total:
            if lesson["id"] not in st.session_state.completed_lessons:
                st.session_state.completed_lessons.append(lesson["id"])
                st.session_state.xp += lesson["xp_reward"]
                st.success(f"Exercise complete! +{lesson['xp_reward']} XP and next node unlocked.")
            else:
                st.success("Exercise mastered again!")
    st.stop()

# ==========================================
# VIEW B: WINDING PATH MAP
# ==========================================
st.markdown(
    "<span style='color:#06b6d4; font-size:11px; font-weight:bold;'>YOUR LEARNING SPACE</span>",
    unsafe_allow_html=True,
)
st.markdown("<h2 style='margin-top:0;'>Choose a learning phase</h2>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    if st.button("Σ Senior Phase (Gr 7-9)"):
        st.session_state.phase = "Senior Phase"
        st.rerun()
with c2:
    if st.button("∫ FET Advanced (Gr 10-12)"):
        st.session_state.phase = "FET Advanced"
        st.rerun()

done_count = sum(1 for l in lessons if l["id"] in st.session_state.completed_lessons)
pct = int((done_count / len(lessons)) * 100)

st.markdown(
    f"""
    <div style="background:#13112b; border:1px solid #232046; border-radius:16px; padding:18px; margin:16px 0;">
        <span style="color:{accent}; font-size:10px; font-weight:bold;">{phase.upper()} · LEARNING PATH</span>
        <h3 style="margin:4px 0;">Tap any unlocked node to open its exercise</h3>
        <div style="background:#1e1b40; border-radius:8px; height:8px; margin:10px 0;">
            <div style="width:{pct}%; background:{accent}; height:100%; border-radius:8px;"></div>
        </div>
        <div style="display:flex; justify-content:space-between; font-size:11px; color:#94a3b8;">
            <span>{done_count} / {len(lessons)} exercises complete</span>
            <span>{pct}%</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Visual SVG curve behind interactive node buttons
st.markdown(
    """
    <div style="position:relative; width:100%; max-width:360px; height:64px; margin:-8px auto -56px auto; pointer-events:none;">
      <svg viewBox="0 0 360 420" style="width:100%; height:420px; overflow:visible;">
        <path d="M 180 35 C 295 75, 295 115, 255 145 C 185 185, 75 190, 95 245 C 115 295, 255 295, 265 350"
              fill="none" stroke="#2a2654" stroke-width="14" stroke-linecap="round" />
      </svg>
    </div>
    """,
    unsafe_allow_html=True,
)

# Offset columns so each node sits along the S-curve and opens its exercise sheet
offsets = [
    (1, 1, 1),  # centered
    (1, 2, 0),  # right
    (0, 2, 1),  # left
    (1, 2, 0),  # right
]

for i, lesson in enumerate(lessons):
    is_done = lesson["id"] in st.session_state.completed_lessons
    prev_done = i == 0 or lessons[i - 1]["id"] in st.session_state.completed_lessons
    unlocked = is_done or prev_done

    icon = "✔" if is_done else ("⚡" if unlocked else "🔒")
    left_w, mid_w, right_w = offsets[i % len(offsets)]
    cols = st.columns([max(left_w, 0.2), max(mid_w, 1.2), max(right_w, 0.2)])

    with cols[1]:
        label = f"{icon} {i + 1}. {lesson['title']}"
        if st.button(label, key=f"node_btn_{lesson['id']}", disabled=not unlocked):
            st.session_state.active_lesson_idx = i
            st.rerun()
        st.caption(f"{len(lesson['questions'])} questions · +{lesson['xp_reward']} XP")
        
