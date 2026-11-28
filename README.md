# 🏨 Hostel Management System (CLI)

## 1. Introduction

The **Hostel Management System** is a command-line-based application developed to simplify hostel room and student management.

It allows hostel administrators to manage rooms, register students, allocate and change rooms, clear room allocations at the end of each semester, and handle room-related complaints.

The application provides a simple text-based interface where users interact with the system through menu-driven options.

## 2. Main Features

### 1. Add Room
- Add new rooms to the hostel.
- Assign unique room numbers.
- Specify total bed capacity.
- Track available and occupied beds.

### 2. Add Student
- Register new students.
- Store student name, roll number, department, and contact details.
- Allocate rooms to students.
- Maintain student records.

### 3. Clear All Rooms at the End of Semester
- Clear all active room allocations.
- Update room occupancy.
- Make all beds available.
- Preserve previous allocation history.

### 4. Change Room
- Change a student's currently allocated room.
- Check availability of the requested room.
- Update the student's room allocation.
- Update occupancy of both rooms.
- Maintain room change history.

### 5. Room Complaint Management
- Allow students to submit room-related complaints.
- Store complaint descriptions.
- Categorize complaints such as electricity, water, furniture, and cleaning.
- View submitted complaints.
- Update complaint status.
- Track pending and resolved complaints.

## 3. Technology Stack

- **Programming Language:** Python
- **Interface:** Command Line Interface (CLI)
- **Database:** SQLite
- **Database Connectivity:** Python `sqlite3`
- **Version Control:** Git and GitHub

## 4. Main Menu

Example command-line interface:

```text
====================================
       HOSTEL MANAGEMENT SYSTEM
====================================

1. Add Room
2. Add Student
3. View Rooms
4. View Students
5. Change Room
6. Clear All Rooms (End of Semester)
7. Submit Room Complaint
8. View Complaints
9. Update Complaint Status
10. Exit

====================================
Enter your choice:
```

## 5. Database Tables

| Table | Purpose |
|---|---|
| Students | Stores student information |
| Rooms | Stores room details and capacity |
| Room_Allocation | Maintains room allocation records |
| Complaints | Stores room-related complaints |
| Room_History | Maintains previous room allocations |

## 6. Project Structure

```text
hostel-management/
│
├── main.py
│
├── database/
│   └── hostel.db
│
├── modules/
│   ├── room.py
│   ├── student.py
│   ├── allocation.py
│   └── complaint.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Future Improvements

- Search students using roll number.
- Automatic room allocation.
- Room availability reports.
- Complaint priority management.
- Export student records to CSV.
- Admin login and authentication.

## 8. Conclusion

The Hostel Management System provides a simple and efficient way to manage hostel activities through a command-line interface.

It reduces manual record keeping and demonstrates practical implementation of Python programming, object-oriented programming, database management, exception handling, and CRUD operations.

**Project Type:** CLI-Based Application  
**Language:** Python  
**Database:** SQLite  
**Status:** Under Development
