from datetime import timedelta
from models.db_service import DBService

class MealRepo:
    def __init__(self):
        self.db = DBService()

    def create_meal_allocations(self,user_paying_type,order_details,created_by):
        """
        Create meal allocations for an employee over a date range.
        Returns a single list of all allocation outcomes with type tags.
        """
        results = []

        emp_id = order_details["emp_id"]
        emp_name = order_details["emp_name"]
        start_date = order_details["start_date"]
        end_date = order_details["end_date"]
       
        meal_map = {
            "Breakfast": order_details.get("breakfast", 0),
            "Lunch": order_details.get("lunch", 0),
            "Dinner": order_details.get("dinner", 0),
        }

        delta = (end_date - start_date).days + 1

        for i in range(delta):
            day = start_date + timedelta(days=i)

            for meal_type, count in meal_map.items():
                if count > 0:
                    exists, msg = self.db.validate_meal_information(emp_id, day, meal_type)

                    if exists:
                        results.append({
                            "type": "error",
                            "message": f"{day} {meal_type}: {msg}"
                        })
                    else:
                        success, msg_add = self.db.add_meal_allocation(
                            emp_id, emp_name, day, meal_type,
                            user_paying_type, "Ordered", created_by
                        )
                        results.append({
                            "type": "success" if success else "error",
                            "message": f"{day} {meal_type}: {msg_add}"
                        })

        return results

    def get_meal_allocations_filtered(self, emp_id, date):
        try:
            # Convert date to string YYYY-MM-DD
            if hasattr(date, "strftime"):
                date = date.strftime("%Y-%m-%d")

            # CALL DB LAYER
            db_success, db_result = self.db.get_meal_allocations_filtered(emp_id, date)

            # If DB query failed
            if not db_success:
                return False, db_result   # db_result contains the error message

            # If DB returned no rows
            if db_result is None:
                return True, []

            # Validate rows must be a list
            if not isinstance(db_result, list):
                return False, "Invalid DB result format"

            # Everything OK
            return True, db_result

        except Exception as e:
            return False, str(e)
    
    def get_meal_allocations_on_status(self, emp_id, status, pay_category, meal_category):
        try:

            # CALL DB LAYER
            db_success, db_result = self.db.get_meal_allocations_on_status(emp_id, status, pay_category, meal_category)

            # If DB query failed
            if not db_success:
                return False, db_result

            # If DB returned no rows
            if db_result is None:
                return True, []

            # Validate rows must be a list
            if not isinstance(db_result, list):
                return False, "Invalid DB result format"

            # Everything OK
            return True, db_result

        except Exception as e:
            return False, str(e)

    def get_meal_allocations_for_recieved(self, emp_id, date):
        try:

            # CALL DB LAYER
            db_success, db_result = self.db.get_meal_allocations_for_recieved(emp_id, date)

           

            # If DB query failed
            if not db_success:
                return False, db_result

            # If DB returned no rows
            if db_result is None:
                return True, []

            # Validate rows must be a list
            if not isinstance(db_result, list):
                return False, "Invalid DB result format"

            return True, db_result

        except Exception as e:
            return False, str(e)
