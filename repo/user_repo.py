from datetime import timedelta
from models.db_service import DBService

class UserRepo:
    def __init__(self):
        self.db = DBService()

    def get_user_details(self, emp_id):
        try:
            # CALL DB LAYER
            db_success, db_result = self.db.get_user_by_employee_id(emp_id)

            # If DB query failed
            if not db_success:
                return False, db_result

            # If DB returned no rows
            if db_result is None:
                return True, []

            # Validate rows must be a list
            if not isinstance(db_result, tuple):
                return False, "Invalid DB result format"

            # Everything OK
            return True, db_result

        except Exception as e:
            return False, str(e)

    def get_user_category_info(self, category_name):
        try:
            # CALL DB LAYER
            db_success, db_result = self.db.get_configuration_type(category_name)

            # If DB query failed
            if not db_success:
                return False, db_result

            # If DB returned no rows
            if db_result is None:
                return True, []

            # Validate rows must be a list
            if not isinstance(db_result, tuple):
                return False, "Invalid DB result format"

            # Everything OK
            return True, db_result

        except Exception as e:
            return False, str(e)
