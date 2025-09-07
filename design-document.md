# Campus Event Management System — Design Document

*Author:* Arlyn Fernandes  
*Date:* 07/09/2025  
*Version:* 1.0

---

## 1. Overview
This system is built to help colleges manage events more easily.  
Colleges can create events, students can register, attendance can be marked, and feedback can be collected. The system also provides reports for admins to understand participation and engagement.

---

## 2. Objectives
- Create and manage events for multiple colleges  
- Register students for events  
- Track attendance of participants  
- Collect feedback from students  
- Generate useful reports (registrations, attendance %, feedback, active students)  

---

## 3. Assumptions and Constraints
- A student belongs to only one college  
- Events are unique per college  
- Each event has a fixed capacity (if set)  
- Only registered students can have attendance and feedback  
- Dates are stored in ISO format (YYYY-MM-DD)  
- SQLite is used for this prototype  

---

## 4. Stakeholders
- Webknot reviewers (assignment evaluators)  
- College administrators (event creators)  
- Students (participants)  

---

## 5. Architecture
*Main parts of the system:*
1. Database (SQLite)  
2. API server (Node.js + Express)  
3. Testing client (curl / Postman)  
4. Reports (SQL queries run on the DB)  

*ER Diagram:* saved in /design/er-diagram.png

---

## 6. Data Model
The main entities are:  
- Colleges  
- Students  
- Events  
- Registrations  
- Attendance  
- Feedback  

**Database Schema (schema.sql):**
```sql
CREATE TABLE colleges (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE students (
  id INTEGER PRIMARY KEY,
  college_id INTEGER NOT NULL,
  name TEXT NOT NULL,
  email TEXT,
  roll TEXT,
  FOREIGN KEY(college_id) REFERENCES colleges(id)
);

CREATE TABLE events (
  id INTEGER PRIMARY KEY,
  college_id INTEGER NOT NULL,
  title TEXT NOT NULL,
  type TEXT,
  start_date TEXT,
  end_date TEXT,
  capacity INTEGER,
  cancelled INTEGER DEFAULT 0,
  FOREIGN KEY(college_id) REFERENCES colleges(id)
);

CREATE TABLE registrations (
  id INTEGER PRIMARY KEY,
  event_id INTEGER NOT NULL,
  student_id INTEGER NOT NULL,
  registered_at TEXT DEFAULT (datetime('now')),
  UNIQUE(event_id, student_id),
  FOREIGN KEY(event_id) REFERENCES events(id),
  FOREIGN KEY(student_id) REFERENCES students(id)
);

CREATE TABLE attendance (
  id INTEGER PRIMARY KEY,
  registration_id INTEGER NOT NULL,
  checked_in_at TEXT DEFAULT (datetime('now')),
  FOREIGN KEY(registration_id) REFERENCES registrations(id)
);

CREATE TABLE feedback (
  id INTEGER PRIMARY KEY,
  registration_id INTEGER NOT NULL,
  rating INTEGER CHECK(rating BETWEEN 1 AND 5),
  comment TEXT,
  FOREIGN KEY(registration_id) REFERENCES registrations(id)
);