import streamlit as st
import random

st.set_page_config(page_title="Biomedical Case Study Generator", layout="wide")

st.title("🩺 Biomedical Case Study Generator")
st.write("Generate realistic educational biomedical case studies.")

# User Inputs
disease = st.selectbox(
    "Select Disease",
    ["Diabetes", "Hypertension", "Asthma", "Dengue", "Pneumonia"]
)

age = st.number_input("Age", min_value=1, max_value=100, value=30)

gender = st.selectbox("Gender", ["Male", "Female"])

# Generate Button
if st.button("Generate Case Study"):

    history = {
        "Diabetes": [
            "A patient presented with excessive thirst, frequent urination, increased appetite and fatigue for the past three weeks. The patient also reported unexplained weight loss and a family history of diabetes."
        ],
        "Hypertension": [
            "The patient complained of headaches, dizziness and blurred vision for two months. Daily stress, lack of exercise and high salt intake were reported."
        ],
        "Asthma": [
            "The patient experienced recurrent wheezing, chest tightness and shortness of breath, especially during the night and after physical activity."
        ],
        "Dengue": [
            "The patient presented with sudden high fever, severe muscle pain, headache, nausea and skin rash after recent mosquito exposure."
        ],
        "Pneumonia": [
            "The patient reported productive cough, fever, chills, chest pain while breathing and difficulty in breathing for one week."
        ]
    }

    symptoms = {
        "Diabetes":["Frequent urination","Excessive thirst","Fatigue","Weight loss","Blurred vision"],
        "Hypertension":["Headache","Dizziness","Blurred vision","Fatigue"],
        "Asthma":["Shortness of breath","Chest tightness","Wheezing","Persistent cough"],
        "Dengue":["High fever","Joint pain","Muscle pain","Skin rash"],
        "Pneumonia":["Fever","Chest pain","Cough","Difficulty breathing"]
    }

    diagnosis = {
        "Diabetes":"Type 2 Diabetes Mellitus",
        "Hypertension":"Stage 1 Hypertension",
        "Asthma":"Bronchial Asthma",
        "Dengue":"Dengue Fever",
        "Pneumonia":"Community Acquired Pneumonia"
    }

    treatment = {
        "Diabetes":"Metformin therapy, regular blood glucose monitoring, healthy diet, weight reduction and daily exercise.",
        "Hypertension":"Reduce salt intake, regular exercise, antihypertensive medication and stress management.",
        "Asthma":"Bronchodilator inhaler, corticosteroids, avoid allergens and regular follow-up.",
        "Dengue":"Hydration therapy, paracetamol, platelet monitoring and adequate rest.",
        "Pneumonia":"Antibiotics, hydration, oxygen support if required and complete medication course."
    }

    bp = random.choice(["120/80 mmHg","130/85 mmHg","140/90 mmHg"])
    pulse = random.randint(72,95)
    temp = random.choice(["98.6°F","99.8°F","100.4°F","101.2°F"])

    st.header("🩺 Clinical Case Study")

    st.subheader("Patient Information")
    st.write(f"**Age:** {age} years")
    st.write(f"**Gender:** {gender}")

    st.subheader("Patient History")
    st.write(history[disease][0])

    st.subheader("Chief Complaints")
    for item in symptoms[disease]:
        st.write("•", item)

    st.subheader("Medical History")
    st.write("""
The patient has no previous major surgical history.
Lifestyle assessment revealed limited physical activity and irregular dietary habits.
Family history suggests a possible hereditary predisposition.
The patient denied smoking but occasionally consumed processed foods.
No known drug allergies were reported.
""")

    st.subheader("Physical Examination")
    st.write(f"""
- Blood Pressure: {bp}
- Pulse Rate: {pulse} bpm
- Temperature: {temp}
- Respiratory Rate: 18 breaths/min
- Oxygen Saturation: 98%
- Body Mass Index: 27.5 kg/m²
""")

    st.subheader("Laboratory Findings")

    if disease=="Diabetes":
        st.write("""
- Fasting Blood Sugar: 182 mg/dL
- Random Blood Sugar: 268 mg/dL
- HbA1c: 8.7%
- Urine Glucose: Positive
- Serum Creatinine: Normal
""")

    elif disease=="Hypertension":
        st.write("""
- Blood Pressure: 150/95 mmHg
- ECG: Mild Left Ventricular Hypertrophy
- Total Cholesterol: 225 mg/dL
""")

    elif disease=="Asthma":
        st.write("""
- Peak Expiratory Flow Rate: Reduced
- Oxygen Saturation: 95%
- Chest X-ray: Normal
""")

    elif disease=="Dengue":
        st.write("""
- Platelet Count: 95,000/µL
- NS1 Antigen: Positive
- White Blood Cell Count: Low
""")

    else:
        st.write("""
- Chest X-ray: Right Lower Lobe Consolidation
- White Blood Cell Count: Elevated
- C-Reactive Protein: Elevated
""")

    st.subheader("Clinical Assessment")
    st.write(f"""
Based on the patient's history, symptoms, physical examination and laboratory findings,
the physician diagnosed the patient with **{diagnosis[disease]}**.
Early diagnosis and timely treatment are important to prevent disease progression
and reduce the risk of long-term complications.
""")

    st.subheader("Treatment Plan")
    st.write(treatment[disease])

    st.subheader("Patient Education")
    st.write("""
The patient was advised to follow the prescribed medications regularly,
maintain a healthy diet, perform daily physical activity,
attend follow-up appointments, monitor symptoms carefully,
and seek immediate medical care if the condition worsens.
""")

    st.subheader("Outcome")
    st.write("""
After four weeks of treatment, the patient's symptoms improved significantly.
Follow-up evaluation showed better clinical status and improved laboratory values.
Long-term monitoring was recommended to ensure continued recovery.
""")

    st.subheader("Discussion Questions")
    st.write("""
1. What are the key clinical symptoms?
2. Which laboratory findings support the diagnosis?
3. What complications can occur if untreated?
4. Explain the importance of early diagnosis.
5. What lifestyle modifications should be recommended?
6. Which investigations confirm the diagnosis?
7. How should the patient be monitored during follow-up?
""")