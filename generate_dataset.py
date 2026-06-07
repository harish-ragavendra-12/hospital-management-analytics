import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import timedelta
from pathlib import Path

# ----------------------------------------
# Setup
# ----------------------------------------

fake = Faker()
random.seed(42)
np.random.seed(42)

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# ----------------------------------------
# Departments
# ----------------------------------------

departments = pd.DataFrame({
    "department_id": range(1, 11),
    "department_name": [
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Pediatrics",
        "Dermatology",
        "Oncology",
        "ENT",
        "General Medicine",
        "Urology",
        "Gynecology"
    ]
})

departments.to_csv(DATA_DIR / "departments.csv", index=False)

# ----------------------------------------
# Doctors
# ----------------------------------------

doctors = []

for doctor_id in range(1, 51):
    doctors.append({
        "doctor_id": doctor_id,
        "doctor_name": fake.name(),
        "age": random.randint(30, 65),
        "gender": random.choice(["Male", "Female"]),
        "mobile_no": str(fake.unique.random_number(digits=10, fix_len=True)),
        "mail_id": fake.unique.email(),
        "department_id": random.randint(1, 10),
        "experience_years": random.randint(1, 35),
        "joining_date": fake.date_between(start_date="-15y", end_date="today")
    })

doctors_df = pd.DataFrame(doctors)
doctors_df.to_csv(DATA_DIR / "doctors.csv", index=False)

# ----------------------------------------
# Patients
# ----------------------------------------

diseases = [
    "Diabetes",
    "Hypertension",
    "Heart Disease",
    "Asthma",
    "Migraine",
    "Arthritis",
    "Cancer",
    "Fever",
    "Kidney Stone",
    "Skin Allergy"
]

patients = []

for patient_id in range(1, 1001):

    admission_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    discharge_date = admission_date + timedelta(
        days=random.randint(1, 20)
    )

    patients.append({
        "patient_id": patient_id,
        "patient_name": fake.name(),
        "age": random.randint(1, 90),
        "gender": random.choice(["Male", "Female"]),
        "mobile_no": str(fake.unique.random_number(digits=10, fix_len=True)),
        "mail_id": fake.unique.email(),
        "city": fake.city(),
        "disease": random.choice(diseases),
        "doctor_id": random.randint(1, 50),
        "admission_date": admission_date,
        "discharge_date": discharge_date,
        "treatment_cost": round(random.uniform(1000, 100000), 2),
        "insurance_status": random.choice(["Yes", "No"])
    })

patients_df = pd.DataFrame(patients)
patients_df.to_csv(DATA_DIR / "patients.csv", index=False)

# ----------------------------------------
# Appointments
# ----------------------------------------

appointments = []

for appointment_id in range(1, 5001):
    appointments.append({
        "appointment_id": appointment_id,
        "patient_id": random.randint(1, 1000),
        "doctor_id": random.randint(1, 50),
        "appointment_date": fake.date_time_between(
            start_date="-2y",
            end_date="now"
        ),
        "appointment_status": random.choice([
            "Scheduled",
            "Completed",
            "Cancelled"
        ])
    })

appointments_df = pd.DataFrame(appointments)
appointments_df.to_csv(DATA_DIR / "appointments.csv", index=False)

# ----------------------------------------
# Treatments
# ----------------------------------------

treatment_names = [
    "Heart Surgery",
    "Physiotherapy",
    "Dialysis",
    "Chemotherapy",
    "Vaccination",
    "MRI Scan"
]

treatments = []

for treatment_id in range(1, 3001):
    treatments.append({
        "treatment_id": treatment_id,
        "patient_id": random.randint(1, 1000),
        "doctor_id": random.randint(1, 50),
        "treatment_name": random.choice(treatment_names),
        "treatment_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        ),
        "treatment_cost": round(random.uniform(5000, 150000), 2)
    })

treatments_df = pd.DataFrame(treatments)
treatments_df.to_csv(DATA_DIR / "treatments.csv", index=False)

# ----------------------------------------
# Prescriptions
# ----------------------------------------

medicines = [
    "Paracetamol",
    "Amoxicillin",
    "Metformin",
    "Ibuprofen",
    "Aspirin",
    "Cetirizine"
]

prescriptions = []

for prescription_id in range(1, 4001):
    prescriptions.append({
        "prescription_id": prescription_id,
        "patient_id": random.randint(1, 1000),
        "doctor_id": random.randint(1, 50),
        "medicine_name": random.choice(medicines),
        "dosage": random.choice([
            "1 Tablet",
            "2 Tablets",
            "5 ml",
            "10 ml"
        ]),
        "duration_days": random.randint(3, 30),
        "prescription_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        )
    })

prescriptions_df = pd.DataFrame(prescriptions)
prescriptions_df.to_csv(DATA_DIR / "prescriptions.csv", index=False)

# ----------------------------------------
# Bills
# ----------------------------------------

bills = []

for bill_id in range(1, 2001):
    bills.append({
        "bill_id": bill_id,
        "patient_id": random.randint(1, 1000),
        "bill_date": fake.date_between(
            start_date="-2y",
            end_date="today"
        ),
        "total_amount": round(random.uniform(1000, 200000), 2),
        "payment_method": random.choice([
            "Cash",
            "Card",
            "UPI",
            "Insurance"
        ]),
        "payment_status": random.choice([
            "Paid",
            "Pending"
        ])
    })

bills_df = pd.DataFrame(bills)
bills_df.to_csv(DATA_DIR / "bills.csv", index=False)

# ----------------------------------------
# Users
# ----------------------------------------

users = []

users.append({
    "user_id": 1,
    "username": "admin",
    "password_hash": "admin123",
    "role": "Admin",
    "created_at": fake.date_time_this_year()
})

for i in range(2, 61):
    users.append({
        "user_id": i,
        "username": f"user{i}",
        "password_hash": "password123",
        "role": random.choice([
            "Doctor",
            "Receptionist",
            "Accountant"
        ]),
        "created_at": fake.date_time_this_year()
    })

users_df = pd.DataFrame(users)
users_df.to_csv(DATA_DIR / "users.csv", index=False)

# ----------------------------------------
# Completed
# ----------------------------------------

print("All datasets generated successfully!")
print("Files created inside ./data folder")