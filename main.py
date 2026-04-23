from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="Student Placement API")


@app.get("/")
def home():
    return {"API Backend sudah aktif! Silakan tambahkan: /docs untuk dokumentasinya."}


# Load Pipeline 
model_clf = joblib.load('model_clf.pkl')
model_reg = joblib.load('model_reg.pkl')

class StudentData(BaseModel):
    gender: str; branch: str; cgpa: float; tenth_percentage: float; twelfth_percentage: float
    backlogs: int; study_hours_per_day: float; attendance_percentage: float
    projects_completed: int; internships_completed: int; coding_skill_rating: int
    communication_skill_rating: int; aptitude_skill_rating: int; hackathons_participated: int
    certifications_count: int; sleep_hours: float; stress_level: int; part_time_job: str
    family_income_level: str; city_tier: str; internet_access: str; extracurricular_involvement: str

@app.post('/predict')
def predict(data: StudentData):
    df_input = pd.DataFrame([data.dict()])
    
    # Prediksi menggunakan pipeline (langsung panggil .predict)
    placement = model_clf.predict(df_input)[0]
    salary = model_reg.predict(df_input)[0]
    
    return {
        "status": "success",
        "placement_prediction": placement,
        "estimated_salary_lpa": round(float(salary), 2)
    }


    