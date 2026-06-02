#A  PYTHON SCRIPT THAT GENERATES FAKE STUDENT DATA AND SAVES TO BOTTH CSV AND JSON

import csv
import json 
import random

first_names = [
    "Adeyemi", "Adegunju", "Bashola", "Chukwu", "damilola", "daniel", "don",
    "enoch", "emeka", "faith", "grace", "happiness", "ifeoluwa", "joseph",
    "king", "loveth", "moses", "nkechi", "oluwasayo", "precious", 
    "Quadri", "Ruth", "Samuel", "Tobiloba",
    "Uche", "Vivian", "Wale", "Xena", "Yewande", "Zara"
]

last_names = [
    "Adeogun", "Balogun", "Chukwu", "Dike", "Eze",
    "Fashola", "Gbenga", "Haruna", "Ibrahim", "Johnson",
    "Kolawole", "Lawal", "Musa", "Nwachukwu", "Okafor",
    "Peters", "Quadri", "Rasheed", "Salami", "Taiwo",
    "Usman", "Vincent", "Williams", "Xavier", "Yusuf", "Zubair"
]

Grades = ["A", "B", "C", "D", "E", "F"]
Grade_weight = [35, 25, 20, 15, 10, 5]

Departments = [
    "Computer Science", "Engineering", "Medicine",
    "Law", "Business Administration", "Mathematics",
    "Physics", "Biochemistry", "Psychology", "Economics"
]

def generate_gpa(grade):
    gpa_range = {
        "A" : (4.5, 5.0),
        "B": (3.5, 4.4),
        "C": (2.5, 3.4),
        "D": (1.5, 2.4),
        "E": (0.5, 1.4),
        "F": (0.0, 0.4),
    }
    low, high = gpa_range[grade]
    return round(random.uniform(low, high), 2)


def generate_student(student_id):
    first = random.choice(first_names)
    last = random.choice(last_names)
    grade = random.choices(Grades, weights=Grade_weight, k=1)[0]
    gpa = generate_gpa(grade)
    age = random.randint(16, 28)
    year = random.randint(1,5)
    dept = random.choice(Departments)

    return{
        "student_id": f"STU{student_id:04d}",
        "name": f"{first} {last}",
        "age": age,
        "grade": grade,
        "gpa": gpa,
        "year_of_study": year,
        "department": dept,
        "passed": grade not in ("F",),

    }


def generate_students(n=50):
    return [generate_student(i+1) for i in range(n)]

def save_to_csv(students, filepath="students.csv"):
    if not students:
        return
    fieldnames = students[0].keys()
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)
    print(f"CSV saved {filepath} ({len(students)} records)")


def save_to_json(students, filepath="students.json"):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)
    print(f"JSON saved to {filepath} ({len(students)} records)")


def print_summary(students):
    total= len(students)
    passed = sum(1 for s in students if s ["passed"])
    avg_gpa = sum(s["gpa"] for s in students) / total
    print("Summary")
    print("─" * 35)
    print(f" Total students : {total}")
    print(f" Passed    : {passed}")
    print(f" Average GPA  : {avg_gpa:.2f}")
    

if __name__ == "__main__":
    NUM_STUDENTS = 50
    print(f" Generating {NUM_STUDENTS} fake student records...\n")
    students = generate_students(NUM_STUDENTS)
    save_to_csv(students, "students.csv")
    save_to_json(students, "students.json")
    print_summary(students)

    print(" Preview (first 3 records):")
    print("─" * 35)
    for s in students[:3]:
        print(f"  {s['student_id']} | {s['name']:<22} | Age {s['age']} | "
              f"Grade {s['grade']} | GPA {s['gpa']} | {s['department']}")

     


