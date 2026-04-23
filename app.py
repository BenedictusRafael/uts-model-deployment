import streamlit as st
import requests

st.set_page_config(page_title="Placement Predictor", layout="wide")
st.title("Student Placement & Salary Predictor")

with st.sidebar:
    st.header("Identitas Dasar")
    gender = st.selectbox("Gender", ["Male", "Female"])
    branch = st.selectbox("Branch", ["IT", "CSE", "ECE", "ME", "Other"])
    city_tier = st.selectbox("City Tier", ["Tier 1", "Tier 2", "Tier 3"])

st.subheader("Performa Akademik & Skill")
col1, col2, col3 = st.columns(3)
with col1:
    cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)
    backlogs = st.number_input("Backlogs", 0, 10, 0)
with col2:
    coding = st.slider("Coding Skill", 1, 5, 3)
    projects = st.number_input("Projects Completed", 0, 20, 2)
with col3:
    intern = st.number_input("Internships", 0, 5, 1)
    comm = st.slider("Comm Skill", 1, 5, 3)

if st.button("Prediksi Sekarang"):
    # Payload
    payload = {
        "gender": gender, "branch": branch, "cgpa": cgpa,
        "tenth_percentage": 75.0, "twelfth_percentage": 75.0, 
        "backlogs": backlogs, "study_hours_per_day": 6.0, "attendance_percentage": 90.0,
        "projects_completed": projects, "internships_completed": intern,
        "coding_skill_rating": coding, "communication_skill_rating": comm,
        "aptitude_skill_rating": 4, "hackathons_participated": 1,
        "certifications_count": 2, "sleep_hours": 7.0, "stress_level": 3,
        "part_time_job": "No", "family_income_level": "Medium",
        "city_tier": city_tier, "internet_access": "Yes",
        "extracurricular_involvement": "Medium"
    }
    
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        res = response.json()
        
        st.success(f"**Status:** {res['placement_prediction']}")
        st.info(f"**Estimasi Gaji:** {res['estimated_salary_lpa']} LPA")
    except Exception as e:
        st.error(f"Gagal terhubung ke API: {e}")


