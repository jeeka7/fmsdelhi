import streamlit as st

# --- App Configuration ---
st.set_page_config(page_title="FMS Delhi Score Calculator", page_icon="🎓", layout="wide")

# --- Header ---
st.title("🎓 Flexible FMS Delhi Composite Score Calculator")
st.markdown("This tool calculates your FMS composite score. You can adjust the maximum marks for each section to match the specific CAT year pattern.")
st.info(
    "**FMS Weightage (Fixed):** VARC: **40%**, DILR: **30%**, QA: **30%**"
)

st.markdown("---")

# --- User Inputs for Exam Structure ---
st.header("Step 1: Set the CAT Exam Structure")
st.write("Enter the maximum possible score for each section based on the CAT paper you took.")

col1, col2, col3 = st.columns(3)
with col1:
    max_varc_marks = st.number_input("Max VARC Marks", min_value=1, value=72, help="E.g., for CAT 2023, this was 72 (24 questions * 3).")
with col2:
    max_dilr_marks = st.number_input("Max DILR Marks", min_value=1, value=60, help="E.g., for CAT 2023, this was 60 (20 questions * 3).")
with col3:
    max_qa_marks = st.number_input("Max QA Marks", min_value=1, value=66, help="E.g., for CAT 2023, this was 66 (22 questions * 3).")

st.markdown("---")

# --- User Inputs for Personal Scores ---
st.header("Step 2: Enter Your Scores")

c1, c2, c3 = st.columns(3)
with c1:
    varc_score = st.number_input(
        "Your VARC Score",
        min_value=-float(max_varc_marks / 3),
        max_value=float(max_varc_marks),
        value=40.0,
        step=0.1
    )
with c2:
    dilr_score = st.number_input(
        "Your DILR Score",
        min_value=-float(max_dilr_marks / 3),
        max_value=float(max_dilr_marks),
        value=25.0,
        step=0.1
    )
with c3:
    qa_score = st.number_input(
        "Your QA Score",
        min_value=-float(max_qa_marks / 3),
        max_value=float(max_qa_marks),
        value=30.0,
        step=0.1
    )

# --- Gender Bonus ---
is_woman_candidate = st.checkbox("Check this box if you are a woman candidate (for +5 marks bonus)")

st.markdown("---")

# --- Calculation and Display ---
if st.button("Calculate My Composite Score", type="primary"):
    # Calculate individual weighted components
    varc_component = (varc_score / max_varc_marks) * 40
    dilr_component = (dilr_score / max_dilr_marks) * 30
    qa_component = (qa_score / max_qa_marks) * 30

    # Calculate the initial composite score
    composite_score = varc_component + dilr_component + qa_component
    final_score = composite_score

    st.subheader("📊 Your Score Breakdown")
    sc1, sc2, sc3 = st.columns(3)
    sc1.metric("VARC Weighted Score", f"{varc_component:.3f}", help="Your VARC score contributes this much to the total.")
    sc2.metric("DILR Weighted Score", f"{dilr_component:.3f}", help="Your DILR score contributes this much to the total.")
    sc3.metric("QA Weighted Score", f"{qa_component:.3f}", help="Your QA score contributes this much to the total.")

    st.markdown("---")

    # Display final score with or without bonus
    if is_woman_candidate:
        final_score += 5
        st.success(f"**Initial Composite Score:** `{composite_score:.3f}` | **Gender Bonus:** `+5`")
        st.header(f"🏆 Your Final Composite Score: {final_score:.3f}")
    else:
        st.header(f"🏆 Your Composite Score: {composite_score:.3f}")

    # --- Analysis based on past cut-offs ---
    st.subheader("💡 Analysis")
    general_cutoff = 49.363 # Based on previous data
    if final_score >= general_cutoff:
        st.balloons()
        st.success(f"**Excellent!** Your score of **{final_score:.3f}** is above the recent General category cut-off of {general_cutoff}. You have a strong chance of receiving an interview call.")
    elif is_woman_candidate and composite_score >= (general_cutoff - 5):
         st.balloons()
         st.success(f"**Well Done!** Your initial score of **{composite_score:.3f}** is above the effective cut-off of {general_cutoff - 5:.3f} for women candidates. With the bonus, your final score is **{final_score:.3f}**, giving you a strong chance.")
    else:
        st.warning(f"Your score is currently below the recent General category cut-off of {general_cutoff}. To improve, focus heavily on the **VARC section**, as it has the highest weightage (40%).")

st.markdown("---")
st.error("**Disclaimer:** This is an estimation tool. Actual cut-offs for the FMS Delhi admission cycle may vary.")
