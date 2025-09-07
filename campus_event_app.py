#!/usr/bin/env python3
"""
Campus Event Management System
Main Application File

This application provides a complete event management system for colleges,
including student registration, attendance tracking, and comprehensive reporting.

Author: Campus Event Management Team
Date: September 6, 2025
"""

import sqlite3
import json
from datetime import datetime, timedelta
import random
import pandas as pd
import sys
import os

class CampusEventManager:
    """Main application class for Campus Event Management System"""

    def __init__(self, db_path='campus_events.db'):
        self.db_path = db_path
        self.initialize_database()

    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)

    def initialize_database(self):
        """Initialize database with tables and sample data"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Create tables
        cursor.executescript("""
        CREATE TABLE IF NOT EXISTS colleges (
            college_id INTEGER PRIMARY KEY AUTOINCREMENT,
            college_name TEXT NOT NULL,
            location TEXT,
            contact_email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS events (
            event_id INTEGER PRIMARY KEY AUTOINCREMENT,
            college_id INTEGER,
            event_name TEXT NOT NULL,
            event_type TEXT,
            description TEXT,
            start_date DATE,
            end_date DATE,
            venue TEXT,
            max_capacity INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (college_id) REFERENCES colleges(college_id)
        );

        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            college_id INTEGER,
            student_name TEXT NOT NULL,
            email TEXT UNIQUE,
            roll_number TEXT,
            department TEXT,
            year INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (college_id) REFERENCES colleges(college_id)
        );

        CREATE TABLE IF NOT EXISTS registrations (
            registration_id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER,
            student_id INTEGER,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Registered',
            FOREIGN KEY (event_id) REFERENCES events(event_id),
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            UNIQUE(event_id, student_id)
        );

        CREATE TABLE IF NOT EXISTS attendance (
            attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
            registration_id INTEGER,
            check_in_time TIMESTAMP,
            check_out_time TIMESTAMP,
            attended BOOLEAN DEFAULT 0,
            FOREIGN KEY (registration_id) REFERENCES registrations(registration_id)
        );

        CREATE TABLE IF NOT EXISTS feedback (
            feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
            registration_id INTEGER,
            rating INTEGER,
            comments TEXT,
            feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (registration_id) REFERENCES registrations(registration_id)
        );
        """)

        conn.commit()
        conn.close()
        print("Database initialized successfully!")

    def register_student(self, event_id, student_id):
        """Register a student for an event"""
        conn = self.get_connection()
        cursor = conn.cursor()

        try:
            # Check event capacity
            cursor.execute("""
            SELECT max_capacity, 
                   (SELECT COUNT(*) FROM registrations 
                    WHERE event_id = ? AND status = 'Registered') as current_registrations
            FROM events WHERE event_id = ?
            """, (event_id, event_id))

            result = cursor.fetchone()
            if not result:
                return {'success': False, 'message': 'Event not found'}

            max_capacity, current_registrations = result
            status = 'Registered' if current_registrations < max_capacity else 'Waitlisted'

            cursor.execute("""
            INSERT INTO registrations (event_id, student_id, status)
            VALUES (?, ?, ?)
            """, (event_id, student_id, status))

            registration_id = cursor.lastrowid
            conn.commit()

            return {
                'success': True,
                'registration_id': registration_id,
                'status': status,
                'message': f'Successfully {status.lower()}'
            }

        except sqlite3.IntegrityError:
            return {'success': False, 'message': 'Already registered for this event'}
        except Exception as e:
            return {'success': False, 'message': str(e)}
        finally:
            conn.close()

if __name__ == "__main__":
    print("Campus Event Management System - Main Application")
    print("Run with: python campus_event_app.py")
