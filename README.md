# 🎓 School Management System (SMS)

A comprehensive **School Management System** engineered to automate academic administration, student enrollment, teacher assignments, automated grading/GPA calculations, attendance tracking, and tuition fee management. This repository includes both the **Relational Database Schema (SQL)** and the **Core Business Logic Prototype (Python)**.

---

## 🚀 Key Features & Architecture

* **Role-Based Access Control (RBAC):** Secures operations across distinct school roles (`School Admin`, `Teacher`, `Accountant`, `Registrar`).
* **Student & Class Management:** Manages student records, grade levels, classroom sections, and subject enrollments.
* **Automated Grading & Transcripts:** Records exam scores, calculates weighted averages, and assigns academic letter grades (`A`, `B`, `C`, `D`, `F`).
* **Attendance Tracking:** Logs daily student attendance statuses (`Present`, `Absent`, `Late`, `Excused`).
* **Tuition & Fee Billing:** Tracks annual tuition fees, partial payments, and outstanding balances.

---

## 🗄️ Database Schema (`sms_database_schema.sql`)

Designed using **3NF Relational Database Principles** with 7 interconnected tables and strict foreign key constraints:

| Table Name | Description |
| :--- | :--- |
| **`Staff_Users`** | Manages school staff accounts, departments, and RBAC roles. |
| **`Students`** | Stores student profiles, guardian contacts, and enrollment dates. |
| **`Classes_Sections`** | Organizes academic grade levels, sections, and homeroom teachers. |
| **`Subjects`** | Defines curriculum subjects, credit hours, and assigned teachers. |
| **`Grades`** | Stores exam scores, total marks, and calculated letter grades. |
| **`Attendance`** | Records daily attendance logs per student and class session. |
| **`Tuition_Fees`** | Manages student fee invoices, payments, and balances. |

---

## 💻 Core Application (`sms_core_app.py`)

Built with **Object-Oriented Python (OOP)** to simulate core school workflows:
* Enforces RBAC permissions before modifying grades or financial records.
* Automatically evaluates student grades and generates academic reports.
* Dynamically updates student tuition fee balances upon payment.

### How to Run Locally
1. Ensure **Python 3.8+** is installed on your machine.
2. Clone this repository or download `sms_core_app.py`.
3. Run the application via terminal or any IDE (e.g., PyCharm):
   ```bash
   python sms_core_app.py
