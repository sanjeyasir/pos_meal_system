from models.db_service import DBService
from repo.meal_repo import MealRepo

class MealController:
    def __init__(self):
        self.db = DBService()
        
    def create_meal_order(self,user_paying_type,order_details, created_by):
        repo = MealRepo()

        print(order_details)

        # Validate employee once
        emp_id = order_details.get("emp_id")
        
        print(emp_id)
        
        exists, error = self.db.get_user_by_employee_id(emp_id)

        if not exists:
            return {
                "success": False,
                "success_items": [],
                "error_items": [f"Employee does not exist: {error}"]
            }

        # Delegate batch creation to repo
        # user_paying_type refers to free, not paid, half paid
        return repo.create_meal_allocations(user_paying_type, order_details, created_by)

    def list_meal_allocations(self, employee_id=None):
        success, data_or_error = self.db.get_meal_allocations(employee_id)
        if success:
            return True, data_or_error
        else:
            return False, f"Error fetching meal allocations: {data_or_error}"

    def update_meal_allocation_status(self, allocation_id, status):
        success, error = self.db.update_meal_allocation_status(allocation_id, status)
        if success:
            return {
                "status": True, 
                "message":"Meal allocation status updated successfully"
            }
        else:
            return {
                "status": False, 
                "message":f"Error updating meal allocation: {error}"
            }

    def delete_meal_allocation(self, allocation_id):
        success, error = self.db.delete_meal_allocation(allocation_id)
        if success:
            return True, "Meal allocation deleted successfully"
        else:
            return False, f"Error deleting meal allocation: {error}"

    def get_all_meal_allocations_filtered(self, employee_id, date):
        repo = MealRepo()
        """
        Fetch meal allocations filtered by employee_id and optionally by date.
        
        Args:
            employee_id (str/int, optional): Employee ID to filter by.
            date (str, optional): Date (varchar) to filter by.
        
        Returns:
            list of dict: Each dict contains employee_id, date, and meal_type
        """
        

        allocations_list = []

       
        success, data_or_error = repo.get_meal_allocations_filtered(employee_id, date)

        if not success:
            # In case of DB error, return a single object with error info
            return [{"error": data_or_error}]
        
        # Convert date to string YYYY-MM-DD
        if hasattr(date, "strftime"):
            date = date.strftime("%Y-%m-%d")

    
        for row in data_or_error:
            # row is a tuple, not a dict
            row_date = row[3]            # index 3 = date
            employee_id = row[1]         # index 1 = employee_id
            meal_type = row[4]           # index 4 = meal_type


            if date and row_date != date:
                continue
            
        
            allocations_list.append({
                "employee_id": employee_id,
                "date": row_date,
                "meal_type": meal_type
            })

        return allocations_list

    def get_all_meal_allocations_status(self, emp_id, status=None, pay_category=None, meal_category=None):
        repo = MealRepo()

        """
        Fetch meal allocations filtered by employee_id, status, pay category, and meal category.

        Args:
            emp_id (str/int): Employee ID
            status (str, optional): "ordered" | "received"
            pay_category (str, optional): "half-paid" | "not-paid" | "free"
            meal_category (str, optional): "breakfast" | "lunch" | "dinner"

        Returns:
            dict: { total, breakfast, lunch, dinner }
        """

        success, data_or_error = repo.get_meal_allocations_on_status(
            emp_id, status, pay_category, meal_category
        )

        # If database error
        if not success:
            return {
                "error": data_or_error,
                "total": 0,
                "breakfast": 0,
                "lunch": 0,
                "dinner": 0,
            }

        # Initialize counters
        stats = {
            "total": 0,
            "breakfast": 0,
            "lunch": 0,
            "dinner": 0,
        }

        # Loop through results
        for row in data_or_error:
            # Example row indexes:
            # row[1] = employee_id
            # row[3] = date
            # row[4] = meal_type
            # row[5] = pay_category
            # row[6] = status

            employee_id = row[1]
            mtype = row[4]            # breakfast/lunch/dinner
            row_pay_category = row[5] # half-paid/not-paid/free
            row_status = row[6]       # ordered/received

            # ---- Filters applied ----
            if status and row_status != status:
                continue

            if pay_category and row_pay_category != pay_category:
                continue

            if meal_category and mtype != meal_category:
                continue

            # ---- Count meals ----
            stats["total"] += 1

            if mtype.lower() == "breakfast":
                stats["breakfast"] += 1
            elif mtype.lower() == "lunch":
                stats["lunch"] += 1
            elif mtype.lower() == "dinner":
                stats["dinner"] += 1

        return stats

    def get_all_meal_allocations_for_recieved(self, emp_id, date=None):
        repo = MealRepo()
        success, data_or_error = repo.get_meal_allocations_for_recieved(emp_id, date)

        if not success:
            return {"error": data_or_error}

        if not data_or_error:
            return []

        # Prepare response structure
        summary = {
            "category_type": None,
            "date": date,
            "meals_ordered": [
                {
                    "Breakfast": {"Ordered": 0, "Recieved": 0, "Id": None},
                    "Lunch": {"Ordered": 0, "Recieved": 0, "Id": None},
                    "Dinner": {"Ordered": 0, "Recieved": 0, "Id": None}
                }
            ]
        }

        for row in data_or_error:
            row_id       = row[0]     # ID of this allocation
            row_date     = row[3]     # date
            meal_type    = row[4]     # Breakfast / Lunch / Dinner
            pay_category = row[5]     # Half Paid / Free / Not Paid
            status       = row[6]     # Ordered / Received

            # Set category only once
            if summary["category_type"] is None:
                summary["category_type"] = pay_category

            # Increment count
            summary["meals_ordered"][0][meal_type][status] += 1
            # Set the ID
            summary["meals_ordered"][0][meal_type]["Id"] = row_id

        return summary
