# Medical Diagnosis Expert System

print("Medical Diagnosis Expert System")
print("-------------------------------")

fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()
headache = input("Do you have headache? (yes/no): ").lower()
stomach = input("Do you have stomach pain? (yes/no): ").lower()

if fever == "yes" and cough == "yes":
    print("Diagnosis: You may have Flu.")

elif fever == "no" and cough == "yes":
    print("Diagnosis: You may have Bronchitis.")

elif fever == "yes" and headache == "no":
    print("Diagnosis: You may have Common Cold.")

elif fever == "no" and headache == "yes":
    print("Diagnosis: You may have Migraine.")

elif fever == "yes" and headache == "yes":
    print("Diagnosis: You may have Viral Fever.")

elif cough == "yes" and headache == "yes":
    print("Diagnosis: You may have Sinus Infection.")

elif cough == "yes" and stomach == "yes":
    print("Diagnosis: You may have Gastroenteritis.")

elif headache == "yes" and stomach == "yes":
    print("Diagnosis: You may have Food Poisoning.")

elif fever == "yes" and stomach == "yes":
    print("Diagnosis: You may have Typhoid.")

elif fever == "no" and cough == "no" and headache == "no" and stomach == "no":
    print("Diagnosis: You are healthy.")
    
else:
    print("Diagnosis: Please consult a doctor.")