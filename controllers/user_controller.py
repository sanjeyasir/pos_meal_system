from models.db_service import DBService
from repo.user_repo import UserRepo

class UserController:
    def __init__(self):
        self.db = DBService()

    # ---------------- User Methods ----------------
    def add_user(self, name, company="Default Company", plant="Default Plant", email="default@email.com"):
        if not name.strip():
            return False, "Name cannot be empty"

        success, error = self.db.add_user(name, company, plant, email)
        if success:
            return True, "User added successfully"
        else:
            return False, f"Error adding user: {error}"

    def list_users(self):
        success, data_or_error = self.db.get_users()
        if success:
            return True, data_or_error
        else:
            return False, f"Error fetching users: {data_or_error}"

    def delete_user(self, user_id):
        success, error = self.db.delete_user(user_id)
        if success:
            return True, "User deleted successfully"
        else:
            return False, f"Error deleting user: {error}"

    def get_userexists(self, emp_id):
        
        repo = UserRepo()
        success, data_or_error = repo.get_user_details(emp_id)

        return {
                "message": success,
                "outcome": data_or_error
               }
 
    def get_usercategoryinfo(self, category_name):
        repo = UserRepo()

        # Fetch all allocations for the employee (can filter by date if provided)
        success, data_or_error = repo.get_user_category_info(category_name)

       
        return {
                "message": success,
                "outcome": data_or_error
               }

    