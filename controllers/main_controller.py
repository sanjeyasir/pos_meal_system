from models.db_service import DBService

class MainController:
    def __init__(self):
        self.db = DBService()
        # Ensure tables are created and propagate any errors
        success, error = self.db.create_tables()
        if not success:
            # Could also raise Exception if critical
            print(f"Error creating tables: {error}")

   
    