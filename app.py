import streamlit as st
import requests
import os
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Exam Score Predictor",
    page_icon=":material/school:",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# FASTAPI CONFIGURATION
# --------------------------------------------------

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/predict")

# --------------------------------------------------
# EXAMPLE STUDENT PROFILES
# --------------------------------------------------

PRESETS = {
    "Average Student": {
        "hours": 15, "attendance": 85, "prev": 75, "sleep": 7, "activity": 3, "tutoring": 2,
        "motivation": "Medium", "teacher": "Medium", "resources": "Medium",
        "school": "Public", "internet": "Yes", "extra": "Yes",
        "parent_inv": "Medium", "parent_edu": "College", "income": "Medium",
        "peer": "Positive", "distance": "Near", "disability": "No", "gender": "Female"
    },
    "Struggling Student": {
        "hours": 6, "attendance": 62, "prev": 54, "sleep": 5, "activity": 1, "tutoring": 0,
        "motivation": "Low", "teacher": "Low", "resources": "Low",
        "school": "Public", "internet": "No", "extra": "No",
        "parent_inv": "Low", "parent_edu": "High School", "income": "Low",
        "peer": "Negative", "distance": "Far", "disability": "No", "gender": "Male"
    },
    "Top Student": {
        "hours": 28, "attendance": 96, "prev": 89, "sleep": 8, "activity": 5, "tutoring": 4,
        "motivation": "High", "teacher": "High", "resources": "High",
        "school": "Private", "internet": "Yes", "extra": "Yes",
        "parent_inv": "High", "parent_edu": "Postgraduate", "income": "High",
        "peer": "Positive", "distance": "Near", "disability": "No", "gender": "Female"
    }
}

if "preset_name" not in st.session_state:
    st.session_state.preset_name = "Average Student"

p = PRESETS[st.session_state.preset_name]

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');

:root {
    --bg-page: #FAF9F6;
    --bg-surface: #FFFFFF;
    --bg-subtle: #F3F2EE;
    --border-hairline: #E2E0D8;
    --border-strong: #C9C6BC;
    --text-primary: #18181B;
    --text-secondary: #52525B;
    --text-muted: #71717A;
    --accent-forest: #1B4332;
    --accent-forest-hover: #143326;
    --accent-tint: #ECF3F0;
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: var(--text-primary);
}

/* Blend Streamlit's native header & Deploy button seamlessly into the page */
header[data-testid="stHeader"] {
    background-color: var(--bg-page);
}

.stApp {
    background-color: var(--bg-page);
}

.block-container {
    max-width: 1200px;
    padding-top: 3.25rem;
    padding-bottom: 4rem;
}

/* Top Site Header Bar */
.site-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--border-hairline);
    margin-bottom: 28px;
}

.site-brand {
    display: flex;
    align-items: center;
    gap: 10px;
}

.brand-mark {
    width: 28px;
    height: 28px;
    background-color: var(--accent-forest);
    color: #FFFFFF;
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Newsreader', serif;
    font-weight: 600;
    font-size: 1.05rem;
}

.brand-title {
    font-size: 0.95rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}

.brand-divider {
    color: var(--border-strong);
    margin: 0 4px;
}

.brand-section {
    font-size: 0.88rem;
    color: var(--text-muted);
}

.meta-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    color: var(--text-secondary);
    background-color: var(--bg-subtle);
    border: 1px solid var(--border-hairline);
    padding: 4px 10px;
    border-radius: 4px;
}

/* Page Title Area */
.page-header {
    margin-bottom: 24px;
}

.page-title {
    font-family: 'Newsreader', Georgia, serif;
    font-size: 2.35rem;
    font-weight: 500;
    letter-spacing: -0.025em;
    line-height: 1.15;
    color: var(--text-primary);
    margin: 0 0 8px 0;
}

.page-lead {
    font-size: 0.96rem;
    color: var(--text-secondary);
    max-width: 680px;
    line-height: 1.55;
    margin: 0;
}

/* Segmented Tabs for Examples & Radio Buttons */
div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: inline-flex;
    flex-direction: row;
    gap: 4px;
    background-color: var(--bg-subtle);
    padding: 3px;
    border-radius: 7px;
    border: 1px solid var(--border-hairline);
}

div[data-testid="stRadio"] > div[role="radiogroup"] > label {
    background-color: transparent;
    padding: 5px 12px;
    border-radius: 5px;
    margin: 0 !important;
    cursor: pointer;
    border: 1px solid transparent;
    transition: background-color 0.12s ease;
}

div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
    display: none;
}

div[data-testid="stRadio"] > div[role="radiogroup"] > label p {
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    color: var(--text-secondary) !important;
    margin: 0 !important;
}

div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {
    background-color: var(--bg-surface) !important;
    border-color: var(--border-hairline) !important;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
}

div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) p {
    color: var(--text-primary) !important;
    font-weight: 600 !important;
}

/* Form Container */
div[data-testid="stForm"] {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 10px;
    padding: 24px 26px;
}

/* Minimal Underline Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 20px;
    background-color: transparent;
    border-bottom: 1px solid var(--border-hairline) !important;
    padding-bottom: 0;
}

.stTabs [data-baseweb="tab"] {
    padding: 10px 2px;
    font-size: 0.88rem;
    font-weight: 500;
    color: var(--text-muted);
    background-color: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
}

.stTabs [aria-selected="true"] {
    color: var(--text-primary) !important;
    font-weight: 600 !important;
    border-bottom: 2px solid var(--accent-forest) !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    display: none;
}

/* Widget Labels */
div[data-testid="stWidgetLabel"] p {
    color: var(--text-primary);
    font-weight: 500;
    font-size: 0.84rem;
}

/* Slider Accent Override */
div[data-testid="stSlider"] div[role="slider"] {
    background-color: var(--accent-forest) !important;
    border-color: var(--accent-forest) !important;
}

/* Primary Action Button */
.stFormSubmitButton > button {
    background-color: var(--accent-forest);
    color: #FFFFFF;
    border: 1px solid var(--accent-forest);
    border-radius: 7px;
    padding: 0.68rem 1.25rem;
    font-weight: 500;
    font-size: 0.9rem;
    letter-spacing: -0.01em;
    transition: background-color 0.15s ease;
}

.stFormSubmitButton > button:hover {
    background-color: var(--accent-forest-hover);
    border-color: var(--accent-forest-hover);
    color: #FFFFFF;
}

/* Right-Hand Result Sheet */
.report-sheet {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 10px;
    overflow: hidden;
}

.report-header {
    background-color: var(--bg-subtle);
    padding: 14px 22px;
    border-bottom: 1px solid var(--border-hairline);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.report-header-title {
    font-size: 0.76rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-secondary);
}

.status-tag {
    font-size: 0.74rem;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 4px;
}

.report-body {
    padding: 24px 22px;
}

.score-row {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: 14px;
}

.score-number {
    font-family: 'Newsreader', Georgia, serif;
    font-size: 3.6rem;
    font-weight: 600;
    line-height: 1;
    color: var(--text-primary);
    letter-spacing: -0.03em;
}

.score-denom {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.95rem;
    color: var(--text-muted);
    margin-left: 4px;
}

.delta-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 4px 8px;
    border-radius: 5px;
    background-color: var(--bg-subtle);
    border: 1px solid var(--border-hairline);
}

.meter-track {
    width: 100%;
    height: 6px;
    background-color: var(--bg-subtle);
    border-radius: 3px;
    overflow: hidden;
    margin-bottom: 20px;
}

.meter-fill {
    height: 100%;
    border-radius: 3px;
}

/* Summary Table */
.spec-table {
    width: 100%;
    border-top: 1px solid var(--border-hairline);
    margin-top: 8px;
}

.spec-row {
    display: flex;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid var(--border-hairline);
    font-size: 0.84rem;
}

.spec-row:last-child {
    border-bottom: none;
    padding-bottom: 0;
}

.spec-key {
    color: var(--text-secondary);
}

.spec-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--text-primary);
}

/* Tips Section */
.notes-panel {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 10px;
    padding: 20px 22px;
    margin-top: 16px;
}

.notes-heading {
    font-size: 0.84rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.note-line {
    font-size: 0.84rem;
    line-height: 1.5;
    color: var(--text-secondary);
    padding: 8px 0;
    border-top: 1px solid var(--border-hairline);
}

.note-line:first-of-type {
    border-top: none;
    padding-top: 0;
}

/* Empty State Sheet */
.placeholder-sheet {
    background-color: var(--bg-surface);
    border: 1px solid var(--border-hairline);
    border-radius: 10px;
    padding: 40px 26px;
}

.footer-bar {
    margin-top: 56px;
    padding-top: 18px;
    border-top: 1px solid var(--border-hairline);
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: var(--text-muted);
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# TOP NAVIGATION BAR & HEADER
# --------------------------------------------------

st.markdown("""
<div class="site-topbar">
    <div class="site-brand">
        <div class="brand-mark">S</div>
        <span class="brand-title">Student Analytics</span>
        <span class="brand-divider">/</span>
        <span class="brand-section">Exam Score Predictor</span>
    </div>
    <div class="meta-pill">19 STUDENT FACTORS</div>
</div>

<div class="page-header">
    <h1 class="page-title">Exam Score Predictor</h1>
    <p class="page-lead">
        Enter a student's study habits, school support, and personal details to predict their final exam score.
    </p>
</div>
""", unsafe_allow_html=True)

# Example Student Switcher
preset_options = list(PRESETS.keys())
selected_preset = st.radio(
    "Example Student",
    options=preset_options,
    index=preset_options.index(st.session_state.preset_name),
    horizontal=True,
    label_visibility="collapsed"
)
if selected_preset != st.session_state.preset_name:
    st.session_state.preset_name = selected_preset
    st.rerun()

st.write("")

# --------------------------------------------------
# MAIN TWO-COLUMN WORKSPACE
# --------------------------------------------------

left_col, right_col = st.columns([1.6, 1], gap="large")

with left_col:
    with st.form("prediction_form"):
        tab1, tab2, tab3 = st.tabs([
            "Study & Health",
            "School & Support",
            "Home & Background"
        ])

        # TAB 1: STUDY & HEALTH
        with tab1:
            st.write("")
            c1, c2 = st.columns(2, gap="large")
            with c1:
                hours_studied = st.slider(
                    "Study Hours per Week",
                    min_value=0, max_value=45, value=p["hours"]
                )
                attendance = st.slider(
                    "Class Attendance (%)",
                    min_value=0, max_value=100, value=p["attendance"]
                )
                previous_scores = st.slider(
                    "Previous Exam Score",
                    min_value=0, max_value=100, value=p["prev"]
                )

            with c2:
                sleep_hours = st.slider(
                    "Sleep per Night (hours)",
                    min_value=3, max_value=12, value=p["sleep"]
                )
                physical_activity = st.slider(
                    "Exercise per Week (hours)",
                    min_value=0, max_value=15, value=p["activity"]
                )
                tutoring_sessions = st.number_input(
                    "Tutoring Sessions per Month",
                    min_value=0, max_value=20, value=p["tutoring"]
                )

        # TAB 2: SCHOOL & SUPPORT
        with tab2:
            st.write("")
            c1, c2 = st.columns(2, gap="large")
            with c1:
                motivation_level = st.radio(
                    "Motivation Level",
                    options=["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(p["motivation"]),
                    horizontal=True
                )
                teacher_quality = st.radio(
                    "Teacher Quality",
                    options=["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(p["teacher"]),
                    horizontal=True
                )
                access_to_resources = st.radio(
                    "Access to Study Resources",
                    options=["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(p["resources"]),
                    horizontal=True
                )

            with c2:
                school_type = st.radio(
                    "School Type",
                    options=["Public", "Private"],
                    index=["Public", "Private"].index(p["school"]),
                    horizontal=True
                )
                internet_access = st.radio(
                    "Internet at Home",
                    options=["No", "Yes"],
                    index=["No", "Yes"].index(p["internet"]),
                    horizontal=True
                )
                extracurricular_activities = st.radio(
                    "After-School Activities",
                    options=["No", "Yes"],
                    index=["No", "Yes"].index(p["extra"]),
                    horizontal=True
                )

        # TAB 3: HOME & BACKGROUND
        with tab3:
            st.write("")
            c1, c2 = st.columns(2, gap="large")
            with c1:
                parental_involvement = st.selectbox(
                    "Parent Involvement",
                    ["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(p["parent_inv"])
                )
                parental_education_level = st.selectbox(
                    "Parent Education Level",
                    ["High School", "College", "Postgraduate"],
                    index=["High School", "College", "Postgraduate"].index(p["parent_edu"])
                )
                family_income = st.selectbox(
                    "Family Income",
                    ["Low", "Medium", "High"],
                    index=["Low", "Medium", "High"].index(p["income"])
                )
                peer_influence = st.selectbox(
                    "Influence of Friends",
                    ["Negative", "Neutral", "Positive"],
                    index=["Negative", "Neutral", "Positive"].index(p["peer"])
                )

            with c2:
                distance_from_home = st.selectbox(
                    "Distance from Home to School",
                    ["Near", "Moderate", "Far"],
                    index=["Near", "Moderate", "Far"].index(p["distance"])
                )
                learning_disabilities = st.radio(
                    "Learning Disability",
                    options=["No", "Yes"],
                    index=["No", "Yes"].index(p["disability"]),
                    horizontal=True
                )
                gender = st.radio(
                    "Gender",
                    options=["Female", "Male"],
                    index=["Female", "Male"].index(p["gender"]),
                    horizontal=True
                )

        st.write("")
        submitted = st.form_submit_button(
            "Predict Exam Score",
            use_container_width=True
        )

# --------------------------------------------------
# RIGHT COLUMN: RESULT SHEET
# --------------------------------------------------

with right_col:
    if submitted or st.session_state.preset_name != "Average Student":
        input_data = {
            "Hours_Studied": hours_studied,
            "Attendance": attendance,
            "Parental_Involvement": parental_involvement,
            "Access_to_Resources": access_to_resources,
            "Extracurricular_Activities": extracurricular_activities,
            "Sleep_Hours": sleep_hours,
            "Previous_Scores": previous_scores,
            "Motivation_Level": motivation_level,
            "Internet_Access": internet_access,
            "Tutoring_Sessions": tutoring_sessions,
            "Family_Income": family_income,
            "Teacher_Quality": teacher_quality,
            "School_Type": school_type,
            "Peer_Influence": peer_influence,
            "Physical_Activity": physical_activity,
            "Learning_Disabilities": learning_disabilities,
            "Parental_Education_Level": parental_education_level,
            "Distance_from_Home": distance_from_home,
            "Gender": gender
        }

        # Send the student's input to the FastAPI backend.
        try:
            response = requests.post(API_URL, json=input_data, timeout=10)
            response.raise_for_status()
            prediction = float(response.json()["predicted_exam_score"])

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the prediction API. "
                "Make sure the FastAPI server is running."
            )
            st.stop()

        except requests.exceptions.Timeout:
            st.error("The prediction API took too long to respond. Please try again.")
            st.stop()

        except requests.exceptions.HTTPError:
            st.error(
                f"The prediction API returned an error "
                f"({response.status_code}): {response.text}"
            )
            st.stop()

        except (requests.exceptions.RequestException, KeyError, ValueError) as error:
            st.error(f"Could not get a valid prediction from the API: {error}")
            st.stop()

        clamped_score = max(0.0, min(100.0, prediction))
        delta = prediction - previous_scores

        if clamped_score >= 85:
            standing = "High Score"
            tag_bg = "#ECF3F0"
            tag_fg = "#1B4332"
            bar_hex = "#1B4332"
        elif clamped_score >= 70:
            standing = "Good Score"
            tag_bg = "#EFF6FF"
            tag_fg = "#1E40AF"
            bar_hex = "#2563EB"
        else:
            standing = "Needs Extra Help"
            tag_bg = "#FEF3C7"
            tag_fg = "#92400E"
            bar_hex = "#B45309"

        delta_str = f"+{delta:.1f}" if delta >= 0 else f"{delta:.1f}"
        delta_color = "#1B4332" if delta >= 0 else "#991B1B"

        st.markdown(
            f"""
            <div class="report-sheet">
                <div class="report-header">
                    <span class="report-header-title">Predicted Result</span>
                    <span class="status-tag" style="background:{tag_bg}; color:{tag_fg};">{standing}</span>
                </div>
                <div class="report-body">
                    <div class="score-row">
                        <div>
                            <span class="score-number">{prediction:.1f}</span>
                            <span class="score-denom">/ 100</span>
                        </div>
                        <div class="delta-badge" style="color:{delta_color};">
                            {delta_str} vs last exam
                        </div>
                    </div>
                    <div class="meter-track">
                        <div class="meter-fill" style="width:{clamped_score}%; background:{bar_hex};"></div>
                    </div>
                    <div class="spec-table">
                        <div class="spec-row">
                            <span class="spec-key">Study Time</span>
                            <span class="spec-val">{hours_studied} hrs/week</span>
                        </div>
                        <div class="spec-row">
                            <span class="spec-key">Attendance</span>
                            <span class="spec-val">{attendance}%</span>
                        </div>
                        <div class="spec-row">
                            <span class="spec-key">Previous Exam</span>
                            <span class="spec-val">{previous_scores} / 100</span>
                        </div>
                        <div class="spec-row">
                            <span class="spec-key">Sleep & Tutoring</span>
                            <span class="spec-val">{sleep_hours}h sleep · {tutoring_sessions} sessions</span>
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Simple Helpful Tips
        notes = []
        if attendance < 80:
            notes.append(f"Attendance is at <strong>{attendance}%</strong>. Going to class more often (90%+) usually leads to a much better score.")
        if hours_studied < 14:
            notes.append(f"Studying <strong>{hours_studied} hours</strong> a week is fairly low. Aiming for 15–20 hours can help raise the final score.")
        if sleep_hours < 6:
            notes.append(f"Getting only <strong>{sleep_hours} hours</strong> of sleep makes it harder to focus. Try to get 7–8 hours per night.")
        if tutoring_sessions == 0 and clamped_score < 75:
            notes.append("Adding 2 or 3 tutoring sessions a month could help with difficult topics.")
        if not notes:
            notes.append("Good study hours, strong attendance, and healthy sleep habits are helping keep this score high.")

        notes_html = "".join([f'<div class="note-line">{n}</div>' for n in notes[:3]])

        st.markdown(
            f"""
            <div class="notes-panel">
                <div class="notes-heading">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#1B4332" stroke-width="2.2">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/>
                    </svg>
                    Helpful Tips
                </div>
                {notes_html}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            """
            <div class="placeholder-sheet">
                <div style="font-family:'Newsreader',serif; font-size:1.3rem; color:#18181B; margin-bottom:8px;">
                    Ready to predict
                </div>
                <p style="font-size:0.86rem; color:#52525B; line-height:1.55; margin:0;">
                    Fill in the student's details on the left—or choose an example student above—and click <strong>Predict Exam Score</strong> to see the result.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    f"""
    <div class="footer-bar">
        <span>Student Analytics · Exam Score Predictor</span>
        <span>Powered by FastAPI · Estimate based on past student data</span>
    </div>
    """,
    unsafe_allow_html=True
)

