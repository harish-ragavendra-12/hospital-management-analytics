--Patient Analytics

-- Total Patients
SELECT COUNT(*) AS total_patients FROM patients;

-- Average Age
SELECT ROUND(AVG(age),2) AS average_age FROM patients;

-- Gender Distribution
SELECT gender,
       COUNT(*) AS patient_count
FROM patients
GROUP BY gender;

-- Top Disease
SELECT disease,
       COUNT(*) AS patient_count
FROM patients
GROUP BY disease
ORDER BY patient_count DESC
LIMIT 1;

-- Patients by City
SELECT city, COUNT(*) FROM patients GROUP BY city ORDER BY COUNT(*) DESC;


--Doctor Analytics

--Total doctors
SELECT COUNT(*) AS total_doctors FROM doctors;

--Doctors per Department
SELECT d.department_name,
       COUNT(doc.doctor_id) AS total_doctors
FROM departments d
JOIN doctors doc
ON d.department_id = doc.department_id
GROUP BY d.department_name
ORDER BY total_doctors DESC;

--Average Experience
SELECT ROUND(AVG(experience_years), 2) AS average_experience FROM doctors;

--Patients Handled Per Doctor
SELECT d.doctor_name,
       COUNT(p.patient_id) AS total_patients
FROM doctors d
LEFT JOIN patients p
ON d.doctor_id = p.doctor_id
GROUP BY d.doctor_name
ORDER BY total_patients DESC;


--Department Analytics

--Total departments
SELECT COUNT(*) AS total_departments FROM departments;

--Doctors per department
SELECT dep.department_name,
       COUNT(d.doctor_id) AS total_doctors
FROM departments dep
LEFT JOIN doctors d
ON dep.department_id = d.department_id
GROUP BY dep.department_name;

--Patients per department
SELECT dep.department_name,
       COUNT(p.patient_id) AS total_patients
FROM departments dep
LEFT JOIN doctors d
    ON dep.department_id = d.department_id
LEFT JOIN patients p
    ON d.doctor_id = p.doctor_id
GROUP BY dep.department_name
ORDER BY total_patients DESC;


--Appointment Analytics

--Total appointments
SELECT COUNT(*) AS total_appointments FROM appointments;

--Appointment status distribution
SELECT appointment_status,
       COUNT(*)
FROM appointments
GROUP BY appointment_status;

--Monthly appointments
SELECT DATE_TRUNC('month', appointment_date) AS month,
COUNT(*) AS total_appointments
FROM appointments
GROUP BY month
ORDER BY month;


--Revenue Analytics

--Total revenue
SELECT ROUND(SUM(total_amount),2) AS total_revenue FROM bills;

--Revenue by Payment Method
SELECT payment_method, ROUND(SUM(total_amount),2) AS revenue FROM bills GROUP BY payment_method ORDER BY revenue DESC;

--Paid vs Pending Bills
SELECT payment_status,
       COUNT(*) AS total_bills
FROM bills
GROUP BY payment_status;

--Monthly Revenue
SELECT DATE_TRUNC('month', bill_date) AS month,
ROUND(SUM(total_amount),2) AS revenue
FROM bills
GROUP BY month
ORDER BY month;
