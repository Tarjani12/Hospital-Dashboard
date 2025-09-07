import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
data = pd.read_csv(r'D:\Projects\Hospital_Dashboard\data\hospital_data.csv')


# Create outputs folder if it doesn't exist
os.makedirs('../outputs', exist_ok=True)

# -----------------------------
# 1. Total Patients & Emergency Cases
# -----------------------------
total_patients = len(data)
emergency_cases = data[data['Emergency'] == 'Yes'].shape[0]

print(f"Total Patients: {total_patients}")
print(f"Emergency Cases: {emergency_cases}")

# -----------------------------
# 2. Age Distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(data['Age'], bins=10, color='skyblue', edgecolor='black')
plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")
plt.savefig('../outputs/age_distribution.png')
plt.close()

# -----------------------------
# 3. Disease-wise Patient Count
# -----------------------------
disease_count = data['Disease'].value_counts()
plt.figure(figsize=(8,5))
disease_count.plot(kind='bar', color='orange')
plt.title("Disease-wise Patient Count")
plt.xlabel("Disease")
plt.ylabel("Number of Patients")
plt.savefig('../outputs/disease_count.png')
plt.close()

# -----------------------------
# 4. Gender Distribution
# -----------------------------
gender_count = data['Gender'].value_counts()
plt.figure(figsize=(6,6))
gender_count.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['lightblue','pink'])
plt.title("Gender Distribution")
plt.ylabel("")
plt.savefig('../outputs/gender_distribution.png')
plt.close()

# -----------------------------
# 5. Doctor-wise Patient Allocation
# -----------------------------
doctor_count = data['Doctor'].value_counts()
plt.figure(figsize=(8,5))
doctor_count.plot(kind='bar', color='green')
plt.title("Patients per Doctor")
plt.xlabel("Doctor")
plt.ylabel("Number of Patients")
plt.savefig('../outputs/doctor_allocation.png')
plt.close()

# -----------------------------
# 6. Emergency Cases Visualization
# -----------------------------
emergency_count = data['Emergency'].value_counts()
plt.figure(figsize=(6,6))
emergency_count.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['red','lightgreen'])
plt.title("Emergency vs Non-Emergency Cases")
plt.ylabel("")
plt.savefig('../outputs/emergency_cases.png')
plt.close()

print("Dashboard charts saved in the 'outputs/' folder!")
