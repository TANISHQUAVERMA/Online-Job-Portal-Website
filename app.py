import streamlit as st
import pandas as pd
from database import *
from ml_recommendation import recommend_jobs
from utils import *

# Create DB tables on startup
create_tables()

# Premium page config
st.set_page_config(page_title="AI Job Portal", layout="wide")


# ============================
# PREMIUM UI CSS
# ============================
st.markdown("""
<style>

.block-container {
    padding-top: 1.5rem;
}

/* Sidebar premium look */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f0f0f, #1b1b1b);
    padding: 25px;
}

.sidebar-title {
    font-size: 28px;
    font-weight: 800;
    color: white;
    margin-bottom: 20px;
}

/* Radio buttons */
.stRadio > label {
    font-size: 18px !important;
    font-weight: 600 !important;
    color: #e0e0e0 !important;
}

/* Main container */
.container-box {
    background: #ffffff10;
    padding: 35px;
    border-radius: 18px;
    margin-top: 15px;
    box-shadow: 0px 0px 30px #00000050;
}

/* Inputs */
.stTextInput > div > div > input, .stTextArea textarea {
    background-color: #202020 !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #333 !important;
    font-size: 16px !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #ff4b2b, #ff416c);
    color: white;
    padding: 10px 20px;
    font-size: 17px;
    border-radius: 12px;
    border: none;
    font-weight: 600;
    transition: 0.3s;
    margin-top: 12px;
}
.stButton > button:hover {
    transform: scale(1.06);
}

/* Job Cards */
.job-card {
    background: #181818;
    padding: 22px;
    border-radius: 15px;
    color: white;
    box-shadow: 0px 0px 15px #00000070;
    margin-bottom: 20px;
}
.job-title {
    font-size: 20px;
    font-weight: 700;
}
.job-company {
    font-size: 16px;
    opacity: 0.8;
}
.job-skills {
    margin-top: 10px;
    font-size: 15px;
    opacity: 0.6;
}

</style>
""", unsafe_allow_html=True)


# ============================
# SIDEBAR MENU (Premium)
# ============================
st.sidebar.markdown('<div class="sidebar-title">🚀 Premium Job Portal</div>', unsafe_allow_html=True)

choice = st.sidebar.radio(
    "",
    ["🏠 Login", "📝 Register", "➕ Post Job", "📄 View Jobs", "🤖 AI Job Recommendations"]
)


# ============================
# MAIN TITLE
# ============================
st.title("🧠 AI Powered Online Job Portal")


# ============================
# LOGIN PAGE
# ============================
if choice == "🏠 Login":
    st.markdown("## 🔐 Login to Your Account")

    st.markdown('<div class="container-box">', unsafe_allow_html=True)

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = validate_user(email, password)
        if user:
            st.success(f"Welcome {user[1]} ({user[4]}) 🎉")
        else:
            st.error("Invalid Email or Password ❌")

    st.markdown('</div>', unsafe_allow_html=True)


# ============================
# REGISTER PAGE
# ============================
elif choice == "📝 Register":
    st.markdown("## 📝 Create New Account")

    st.markdown('<div class="container-box">', unsafe_allow_html=True)

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Job Seeker", "Recruiter"])

    if st.button("Register"):
        add_user(name, email, password, role)
        st.success("Account Created Successfully! 🎉")

    st.markdown('</div>', unsafe_allow_html=True)


# ============================
# POST JOB PAGE
# ============================
elif choice == "➕ Post Job":
    st.markdown("## 🏢 Recruiter - Post New Job")

    st.markdown('<div class="container-box">', unsafe_allow_html=True)

    title = st.text_input("Job Title")
    company = st.text_input("Company Name")
    skills = st.text_area("Required Skills")
    desc = st.text_area("Job Description")

    if st.button("Post Job"):
        add_job(title, company, skills, desc)
        st.success("Job Posted Successfully! 🚀")

    st.markdown('</div>', unsafe_allow_html=True)


# ============================
# VIEW JOBS PAGE
# ============================
elif choice == "📄 View Jobs":
    st.markdown("## 💼 Available Job Listings")

    job_df = get_jobs()

    for _, row in job_df.iterrows():
        st.markdown(f"""
        <div class="job-card">
            <div class="job-title">{row['title']}</div>
            <div class="job-company">🏢 {row['company']}</div>
            <div class="job-skills">🛠 Skills: {row['skills']}</div>
            <p style="margin-top:10px;">{row['description']}</p>
        </div>
        """, unsafe_allow_html=True)


# ============================
# AI JOB RECOMMENDATION PAGE
# ============================
elif choice == "🤖 AI Job Recommendations":
    st.markdown("## 🤖 AI Job Recommendations")

    st.markdown('<div class="container-box">', unsafe_allow_html=True)

    skills = st.text_area("Enter Your Skills (e.g. Python, Machine Learning, SQL)")

    if st.button("Recommend Jobs"):
        job_df = get_jobs()
        results = recommend_jobs(skills, job_df)

        st.success("Top Recommended Jobs 🔍")
        st.dataframe(results)

    st.markdown('</div>', unsafe_allow_html=True)
