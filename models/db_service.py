import mysql.connector
from mysql.connector import Error
import datetime

class DBService:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="testdb"
            )
            self.cursor = self.conn.cursor()
            self.create_tables()
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            self.conn = None
            self.cursor = None

    def create_tables(self):
        try:
            # Users table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100),
                    company VARCHAR(100),
                    plant VARCHAR(100),
                    email VARCHAR(100)
                )
            """)
            # Meal allocations table
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS tbl_meal_allocations (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    employee_id VARCHAR(255) NOT NULL,
                    employee_name VARCHAR(255) NOT NULL,
                    date DATE NOT NULL,
                    meal_type VARCHAR(255) NOT NULL,
                    pay_category VARCHAR(255) NOT NULL,
                    status VARCHAR(255) NOT NULL,
                    created_at DATETIME NOT NULL,
                    created_by VARCHAR(255) NOT NULL
                )
            """)
            self.conn.commit()
            return True, None
        except Error as e:
            self.conn.rollback()
            return False, str(e)

    # ---------------- User CRUD ----------------

    def add_user(self, name, company, plant, email):
        try:
            self.cursor.execute(
                "INSERT INTO users (name, company, plant, email) VALUES (%s,%s,%s,%s)",
                (name, company, plant, email)
            )
            self.conn.commit()
            return True, None
        except Error as e:
            self.conn.rollback()
            return False, str(e)

    def get_users(self):
        try:
            self.cursor.execute("SELECT * FROM users")
            return True, self.cursor.fetchall()
        except Error as e:
            return False, str(e)

    def delete_user(self, user_id):
        try:
            self.cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
            self.conn.commit()
            return True, None
        except Error as e:
            self.conn.rollback()
            return False, str(e)
    
    def get_user_by_employee_id(self, employee_id):
        """
        Fetch a user by their employee_id.
        Returns:
            (True, user_data) if found,
            (False, "User not found") if not found,
            (False, error_message) if there was a DB error
        """
        try:
            
            self.cursor.execute(
                "SELECT * FROM tbl_employees WHERE employee_id=%s",
                (employee_id,)  # <-- important
            )
            result = self.cursor.fetchone()
           
            if result:
                return True, result
            else:
                return False, "User not found"
        except Error as e:
            return False, str(e)

    def get_configuration_type(self, category_name):
        """
        Fetch a configuration detail by category name.
        Returns:
            (True, config_info) if found,
            (False, "Config not found") if not found,
            (False, error_message) if there was a DB error
        """
        try:
            
            self.cursor.execute(
                "SELECT * FROM tbl_master_employee_category WHERE category_name=%s",
                (category_name,)  # <-- important
            )
            result = self.cursor.fetchone()
           
            if result:
                return True, result
            else:
                return False, "Config not found"
        except Error as e:
            return False, str(e)

    # ---------------- Meal Allocations CRUD ----------------

    def add_meal_allocation(self, employee_id, employee_name, date, meal_type, pay_category, status, created_by):
        try:
            created_at = datetime.datetime.now()

            self.cursor.execute("""
                INSERT INTO tbl_meal_allocations
                (employee_id, employee_name, date, meal_type, pay_category, status, created_at, created_by)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (employee_id, employee_name, date, meal_type, pay_category, status, created_at, created_by))

            self.conn.commit()
            return True, "Meal allocation added successfully"

        except Error as e:
            self.conn.rollback()
            return False, str(e)

    def get_meal_allocations(self, employee_id=None):
        try:
            if employee_id:
                self.cursor.execute("SELECT * FROM tbl_meal_allocations WHERE employee_id=%s", (employee_id,))
            else:
                self.cursor.execute("SELECT * FROM tbl_meal_allocations")
            return True, self.cursor.fetchall()
        except Error as e:
            return False, str(e)

    def update_meal_allocation_status(self, allocation_id, status):
        try:
            self.cursor.execute(
                "UPDATE tbl_meal_allocations SET status=%s WHERE id=%s",
                (status, allocation_id)
            )
            self.conn.commit()
            return True, None
        except Error as e:
            self.conn.rollback()
            return False, str(e)

    def delete_meal_allocation(self, allocation_id):
        try:
            self.cursor.execute("DELETE FROM tbl_meal_allocations WHERE id=%s", (allocation_id,))
            self.conn.commit()
            return True, None
        except Error as e:
            self.conn.rollback()
            return False, str(e)

    def get_meal_allocations_filtered(self, employee_id=None, date=None):
        """
        Fetch meal allocations filtered by optional employee_id and date (varchar column).
        """

        try:
            # Case 1: Filter by employee AND date
            if employee_id and date:
                query = """
                    SELECT * FROM tbl_meal_allocations
                    WHERE employee_id = %s AND date = %s
                """
                params = (employee_id, date)
            
            # Case 2: Filter only by employee ID
            elif employee_id:
                query = """
                    SELECT * FROM tbl_meal_allocations
                    WHERE employee_id = %s
                """
                params = (employee_id,)

            # Case 3: Filter only by date
            elif date:
                query = """
                    SELECT * FROM tbl_meal_allocations
                    WHERE date = %s
                """
                params = (date,)

            # Case 4: No filters → return all
            else:
                query = "SELECT * FROM tbl_meal_allocations"
                params = ()

            self.cursor.execute(query, params)
            data = self.cursor.fetchall()

            return True, data

        except Error as e:
            return False, str(e)

    def validate_meal_information(self, employee_id, date, meal_type):
        """
        Checks if a single meal allocation exists for the given employee, date, and meal type.
        
        Returns:
            (True, row) if found
            (False, "No meal allocation found") if not found
            (False, str(e)) on database error
        """
        try:
            query = """
                SELECT * FROM tbl_meal_allocations 
                WHERE employee_id=%s AND date=%s AND meal_type=%s
            """
            self.cursor.execute(query, (employee_id, date, meal_type))
            row = self.cursor.fetchone()

            if row:
                return True, "Meal allocation found."
            else:
                return False, "No meal allocation found."

        except Error as e:
            return False, "Couldnt find details."

    def get_meal_allocations_on_status(
        self,
        employee_id=None,
        status=None,
        pay_category=None,
        meal_category=None
    ):
        """
        Fetch meal allocations filtered by ANY combination of:
        employee_id, status, pay_category, meal_category.
        Only non-None parameters will be applied as filters.
        """

        try:
            query = "SELECT * FROM tbl_meal_allocations WHERE 1=1"
            params = []

            # Dynamically add filters
            if employee_id is not None:
                query += " AND employee_id = %s"
                params.append(employee_id)

            if status is not None:
                query += " AND status = %s"
                params.append(status)

            if pay_category is not None:
                query += " AND pay_category = %s"
                params.append(pay_category)

            if meal_category is not None:
                query += " AND meal_type = %s"
                params.append(meal_category)

            self.cursor.execute(query, tuple(params))
            data = self.cursor.fetchall()

            return True, data

        except Error as e:
            return False, str(e)

    def get_meal_allocations_for_recieved(self,employee_id=None,date= None):
        """
        Fetch meal allocations filtered by optional employee_id and date (varchar column).
        """
      
        try:
            if employee_id and date:
                query = """
                    SELECT * FROM tbl_meal_allocations
                    WHERE employee_id = %s AND date= %s 
                """
                params = (employee_id, date)

            self.cursor.execute(query, params)
            data = self.cursor.fetchall()

           
            return True, data

        except Error as e:
            return False, str(e)
