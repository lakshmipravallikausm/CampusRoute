
import sqlite3
import os

# Database configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_DIR = os.path.join(BASE_DIR, "database")
DATABASE_PATH = os.path.join(DATABASE_DIR, "campusroute.db")


def get_db_connection():
    """Create and return a database connection."""

    os.makedirs(DATABASE_DIR, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    """Initialize CampusRoute database and tables."""

    connection = get_db_connection()
    cursor = connection.cursor()

    # Locations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            building TEXT,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Departments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            building TEXT,
            floor TEXT,
            description TEXT
        )
    """)

    # Route search history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS route_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Insert sample campus locations
    cursor.execute("SELECT COUNT(*) FROM locations")

    if cursor.fetchone()[0] == 0:

        locations = [
            ("Main Gate", "Entrance", "Entrance Block",
             "Main entrance of the college"),

            ("Library", "Library", "Central Block",
             "College central library"),

            ("Computer Lab", "Laboratory", "IT Block",
             "Computer science and programming laboratory"),

            ("Science Lab", "Laboratory", "Science Block",
             "Science practical laboratory"),

            ("Admin Office", "Office", "Administrative Block",
             "College administration office"),

            ("Canteen", "Food", "Student Block",
             "Student food and refreshment area"),

            ("Auditorium", "Event Hall", "Central Block",
             "College events and seminars"),

            ("Principal Office", "Office", "Administrative Block",
             "Principal office"),

            ("Classrooms", "Academic", "Academic Block",
             "Student classrooms"),

            ("Parking Area", "Parking", "Outside Block",
             "Vehicle parking area")
        ]

        cursor.executemany("""
            INSERT INTO locations
            (name, category, building, description)
            VALUES (?, ?, ?, ?)
        """, locations)

    # Insert sample departments
    cursor.execute("SELECT COUNT(*) FROM departments")

    if cursor.fetchone()[0] == 0:

        departments = [
            ("Computer Science Engineering", "IT Block",
             "First Floor", "Computer Science department"),

            ("Information Technology", "IT Block",
             "Second Floor", "Information Technology department"),

            ("Electronics and Communication", "Academic Block",
             "First Floor", "ECE department"),

            ("Mechanical Engineering", "Academic Block",
             "Second Floor", "Mechanical department"),

            ("Civil Engineering", "Science Block",
             "Ground Floor", "Civil engineering department"),

            ("Electrical Engineering", "Science Block",
             "First Floor", "Electrical engineering department")
        ]

        cursor.executemany("""
            INSERT INTO departments
            (name, building, floor, description)
            VALUES (?, ?, ?, ?)
        """, departments)

    connection.commit()
    connection.close()

    print("CampusRoute database initialized successfully!")


if __name__ == "__main__":
    init_db()
