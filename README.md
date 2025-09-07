# Campus Event Management System

## About the Project
This is my submission for the Webknot Campus Drive.  
I built a basic system that helps colleges manage events. It lets admins create events, students register, attendance be tracked, and feedback collected. I also added some simple reports so colleges can check event popularity and student participation.

---

## Features
- Multiple colleges can create and manage their own events  
- Students can register (no duplicate registrations)  
- Attendance can only be marked for registered students  
- Feedback with rating (1–5) and optional comment  
- Reports for registrations, attendance %, feedback average, and top active students  

---

## Tech Stack
- *Backend:* Node.js with Express  
- *Database:* SQLite  
- *Testing:* curl / Postman  
- *Reports:* SQL queries (screenshots included)  

I chose SQLite because it is small and easy to use for a prototype. It can be switched to PostgreSQL or MySQL later if needed.

---

## Setup Instructions

### Prerequisites
- Node.js installed  
- SQLite installed  

### Steps
1. Go to the prototype folder  
2. Install dependencies  
   ```bash
   npm install     ### Top Active Students
I ran the query for the top 3 most active students.  
The results showed that:
- Rahul Sharma (ECE, IIT Bangalore) attended all 4 registered events  
- Priya Nair (Civil, Pune University) attended all 4 registered events  
- Amit Verma (ECE, Pune University) attended 3 out of 4 events  

CSV file: /reports/top_active_students.csv  
Screenshot: /screenshots/top-active-students.png