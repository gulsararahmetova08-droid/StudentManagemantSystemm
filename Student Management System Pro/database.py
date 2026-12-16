
import mysql.connector
from mysql.connector import Error


class Database:

    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="12348",
                database="student_management",
                port=3306,
                connection_timeout=5,
                use_pure=True
            )

            return self.connection.is_connected()

        except Error as e:
            print("Database connection error:", e)
            return False

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def get_students(self):
        if not self.connect():
            return []

        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM students ORDER BY id DESC")
            result = cursor.fetchall()
            cursor.close()
            return result

        except Error as e:
            print("Error loading students:", e)
            return []

        finally:
            self.close()

    def add_student(self, full_name, age, email, course):
        if not self.connect():
            return False

        try:
            cursor = self.connection.cursor()
            query = """
                INSERT INTO students (full_name, age, email, course)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (full_name, age, email, course))
            self.connection.commit()
            cursor.close()
            return True

        except Error as e:
            print("Error adding student:", e)
            return False

        finally:
            self.close()

    def update_student(self, student_id, full_name, age, email, course):
        if not self.connect():
            return False

        try:
            cursor = self.connection.cursor()
            query = """
                UPDATE students
                SET full_name=%s, age=%s, email=%s, course=%s
                WHERE id=%s
            """
            cursor.execute(
                query,
                (full_name, age, email, course, student_id)
            )
            self.connection.commit()
            cursor.close()
            return True

        except Error as e:
            print("Error updating student:", e)
            return False

        finally:
            self.close()

    def delete_student(self, student_id):
        if not self.connect():
            return False

        try:
            cursor = self.connection.cursor()
            cursor.execute(
                "DELETE FROM students WHERE id=%s",
                (student_id,)
            )
            self.connection.commit()
            cursor.close()
            return True

        except Error as e:
            print("Error deleting student:", e)
            return False

        finally:
            self.close()

    def get_stats(self):
        if not self.connect():
            return {"students": 0, "courses": 0}

        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM students")
            students = cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(DISTINCT course) FROM students "
                "WHERE course IS NOT NULL AND course != ''"
            )
            courses = cursor.fetchone()[0]

            cursor.close()

            return {
                "students": students,
                "courses": courses
            }

        except Error as e:
            print("Error loading statistics:", e)
            return {"students": 0, "courses": 0}

        finally:
            self.close()





