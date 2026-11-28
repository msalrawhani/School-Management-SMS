# ==========================================================
# School Management System (SMS) - Core Application (OOP)
# Features: RBAC Security, Grading/GPA, Attendance, Tuition
# ==========================================================

from datetime import datetime


class StaffUser:
    def __init__(self, user_id, full_name, role, department):
        self.user_id = user_id
        self.full_name = full_name
        self.role = role
        self.department = department


class Student:
    def __init__(self, student_id, full_name, grade_level, guardian_phone):
        self.student_id = student_id
        self.full_name = full_name
        self.grade_level = grade_level
        self.guardian_phone = guardian_phone
        self.grades = {}
        self.attendance_log = []


class SchoolManagementSystem:
    def __init__(self, school_name):
        self.school_name = school_name
        self.staff = {}
        self.students = {}
        self.tuition_records = {}

    def add_staff(self, user):
        self.staff[user.user_id] = user

    def enroll_student(self, staff_user, student, annual_tuition):
        if staff_user.role not in ["School Admin", "Registrar"]:
            raise PermissionError(f"Access Denied: {staff_user.role} cannot enroll students.")
        self.students[student.student_id] = student
        self.tuition_records[student.student_id] = {
            "total": annual_tuition,
            "paid": 0.0,
            "balance": annual_tuition
        }
        print(f"[ENROLLED] {student.full_name} (ID: {student.student_id}, Grade: {student.grade_level})")

    def record_grade(self, staff_user, student_id, subject, score):
        if staff_user.role not in ["School Admin", "Teacher"]:
            raise PermissionError(f"Access Denied: {staff_user.role} cannot enter grades.")
        if student_id not in self.students:
            raise ValueError("Student ID not found.")
        if not (0 <= score <= 100):
            raise ValueError("Score must be between 0 and 100.")

        letter = (
            "A" if score >= 90 else
            "B" if score >= 80 else
            "C" if score >= 70 else
            "D" if score >= 60 else "F"
        )
        self.students[student_id].grades[subject] = {"score": score, "grade": letter}
        print(f"[GRADE RECORDED] {self.students[student_id].full_name} | {subject}: {score} ({letter})")

    def mark_attendance(self, staff_user, student_id, status):
        if staff_user.role not in ["School Admin", "Teacher"]:
            raise PermissionError(f"Access Denied: {staff_user.role} cannot mark attendance.")
        if student_id not in self.students:
            raise ValueError("Student ID not found.")

        entry = {"date": datetime.now().strftime("%Y-%m-%d"), "status": status}
        self.students[student_id].attendance_log.append(entry)
        print(f"[ATTENDANCE] {self.students[student_id].full_name} -> {status} ({entry['date']})")

    def pay_tuition(self, staff_user, student_id, amount):
        if staff_user.role not in ["School Admin", "Accountant"]:
            raise PermissionError(f"Access Denied: {staff_user.role} cannot process tuition payments.")
        if student_id not in self.tuition_records:
            raise ValueError("Tuition record not found.")

        record = self.tuition_records[student_id]
        record["paid"] += amount
        record["balance"] = max(0.0, record["total"] - record["paid"])
        print(f"[TUITION PAYMENT] {self.students[student_id].full_name} Paid: ${amount:.2f} | Remaining Balance: ${record['balance']:.2f}")


# --- System Execution & Simulation ---
if __name__ == "__main__":
    sms = SchoolManagementSystem("Al-Noor International Academy")

    # 1. Setup Staff (RBAC)
    admin = StaffUser(1, "Prof. Khalid Al-Mansoor", "School Admin", "Administration")
    registrar = StaffUser(2, "Mona Al-Sharif", "Registrar", "Admissions")
    teacher = StaffUser(3, "Youssef Al-Harbi", "Teacher", "Mathematics & Science")
    accountant = StaffUser(4, "Huda Al-Otaibi", "Accountant", "Finance")

    for s in [admin, registrar, teacher, accountant]:
        sms.add_staff(s)

    # 2. Execute Academic & Financial Workflow
    s1 = Student("S101", "Omar Al-Rawhani", "Grade 10", "+967-771111111")
    sms.enroll_student(registrar, s1, annual_tuition=1200.00)
    sms.mark_attendance(teacher, "S101", "Present")
    sms.record_grade(teacher, "S101", "Mathematics", 94)
    sms.record_grade(teacher, "S101", "Physics", 88)
    sms.pay_tuition(accountant, "S101", 700.00)
