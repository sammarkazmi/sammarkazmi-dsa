import json
import os
import random

class HospitalSystem:
    def __init__(self):
        self.patients = []
        self.filename = "hospital_data.json"
        self.load_data()
    
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.patients = json.load(f)
                print(f"Loaded {len(self.patients)} patients")
            except:
                self.create_demo_data()
        else:
            self.create_demo_data()
    
    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump(self.patients, f, indent=2)
        print("Data saved")
    
    def create_demo_data(self):
        names = ["Ahmed Khan", "Fatima Ali", "Muhammad Usman", "Ayesha Malik", 
                "Bilal Shah", "Sara Ahmed", "Hamza Butt", "Zara Hussain",
                "Omar Farooq", "Hira Aslam", "Usman Ghani", "Maryam Akhtar",
                "Ali Raza", "Sana Khan", "Hassan Ali"]
        
        diseases = ["Fever", "Diabetes", "Hypertension", "Asthma", "COVID-19", 
                   "Typhoid", "Dengue", "Hepatitis", "Migraine", "Arthritis"]
        
        contacts = ["0300-1234567", "0321-2345678", "0333-3456789", "0345-4567890",
                   "0312-5678901", "0305-6789012", "0322-7890123", "0336-8901234"]
        
        self.patients = []
        for i in range(1, 16):
            patient = {
                'id': f"P{str(i).zfill(4)}",
                'name': random.choice(names),
                'contact': random.choice(contacts),
                'age': random.randint(10, 80),
                'disease': random.choice(diseases)
            }
            self.patients.append(patient)
        
        self.patients = sorted(self.patients, key=lambda x: x['id'])
        self.save_data()
        print(f"Created {len(self.patients)} demo patients")
    
    def binary_search(self, patient_id):
        left = 0
        right = len(self.patients) - 1
        steps = 0
        
        while left <= right:
            steps += 1
            mid = (left + right) // 2
            
            if self.patients[mid]['id'] == patient_id:
                return self.patients[mid], steps
            elif self.patients[mid]['id'] < patient_id:
                left = mid + 1
            else:
                right = mid - 1
        
        return None, steps
    
    def display_patients(self):
        if not self.patients:
            print("\nNo patients found")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<8} {'Name':<15} {'Age':<5} {'Contact':<15} {'Disease':<15}")
        print("="*70)
        for p in self.patients:
            print(f"{p['id']:<8} {p['name']:<15} {p['age']:<5} {p['contact']:<15} {p['disease']:<15}")
        print(f"\nTotal: {len(self.patients)} patients")
    
    def search_patient(self):
        if not self.patients:
            print("\nNo patients to search")
            return
        
        pid = input("\nEnter Patient ID (e.g., P0001): ").strip().upper()
        
        result, steps = self.binary_search(pid)
        
        print("\n" + "="*50)
        print("SEARCH RESULTS")
        print("="*50)
        
        if result:
            print("\nPatient Found!")
            print(f"Name: {result['name']}")
            print(f"Age: {result['age']}")
            print(f"Contact: {result['contact']}")
            print(f"Disease: {result['disease']}")
            print(f"\nBinary Search took {steps} comparisons")
        else:
            print(f"\nNo patient found with ID: {pid}")
            print(f"Binary Search took {steps} comparisons")
    
    def add_patient(self):
        print("\nADD NEW PATIENT")
        
        if self.patients:
            max_id = max(int(p['id'][1:]) for p in self.patients)
            new_id = f"P{str(max_id + 1).zfill(4)}"
        else:
            new_id = "P0001"
        
        print(f"Generated ID: {new_id}")
        
        name = input("Name: ").strip()
        if not name:
            print("Name required")
            return
        
        contact = input("Contact (03XX-XXXXXXX): ").strip()
        if not contact:
            print("Contact required")
            return
        
        try:
            age = int(input("Age: "))
            if age < 0 or age > 150:
                print("Invalid age")
                return
        except:
            print("Age must be a number")
            return
        
        disease = input("Disease: ").strip()
        if not disease:
            print("Disease required")
            return
        
        patient = {
            'id': new_id,
            'name': name,
            'contact': contact,
            'age': age,
            'disease': disease
        }
        
        self.patients.append(patient)
        self.patients = sorted(self.patients, key=lambda x: x['id'])
        self.save_data()
        print(f"Patient {new_id} added successfully!")
    
    def update_patient(self):
        if not self.patients:
            print("\nNo patients to update")
            return
        
        pid = input("\nEnter Patient ID to update: ").strip().upper()
        patient, _ = self.binary_search(pid)
        
        if not patient:
            print(f"Patient {pid} not found")
            return
        
        print(f"\nCurrent: {patient['name']}, {patient['age']} yrs, {patient['disease']}")
        print("Press Enter to keep current value")
        
        name = input(f"New Name ({patient['name']}): ").strip()
        if name:
            patient['name'] = name
        
        contact = input(f"New Contact ({patient['contact']}): ").strip()
        if contact:
            patient['contact'] = contact
        
        age = input(f"New Age ({patient['age']}): ").strip()
        if age:
            try:
                patient['age'] = int(age)
            except:
                print("Invalid age, keeping old value")
        
        disease = input(f"New Disease ({patient['disease']}): ").strip()
        if disease:
            patient['disease'] = disease
        
        self.patients = sorted(self.patients, key=lambda x: x['id'])
        self.save_data()
        print("Patient updated successfully!")
    
    def delete_patient(self):
        if not self.patients:
            print("\nNo patients to delete")
            return
        
        pid = input("\nEnter Patient ID to delete: ").strip().upper()
        patient, _ = self.binary_search(pid)
        
        if not patient:
            print(f"Patient {pid} not found")
            return
        
        print(f"\nAre you sure you want to delete: {patient['name']}?")
        confirm = input("Type 'yes' to confirm: ").strip().lower()
        
        if confirm == 'yes':
            self.patients.remove(patient)
            self.save_data()
            print(f"Patient {pid} deleted")
        else:
            print("Deletion cancelled")

def main():
    system = HospitalSystem()
    
    while True:
        print("\n" + "="*50)
        print("HOSPITAL MANAGEMENT SYSTEM")
        print("="*50)
        print("1. View All Patients")
        print("2. Search Patient (Binary Search)")
        print("3. Add Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter choice (1-6): ").strip()
        
        if choice == '1':
            system.display_patients()
        elif choice == '2':
            system.search_patient()
        elif choice == '3':
            system.add_patient()
        elif choice == '4':
            system.update_patient()
        elif choice == '5':
            system.delete_patient()
        elif choice == '6':
            print("\nGoodbye!")
            system.save_data()
            break
        else:
            print("Invalid choice! Please enter 1-6")

if __name__ == "__main__":
    main()