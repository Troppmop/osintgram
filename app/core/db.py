from psycopg2 import connect

class Database:
    def __init__(self, config):
        self.config = config
        self.connection = None

        
        try:
            self.connection = connect(self.config.POSTGRES_URL)
            print("Database connection established.")
        except Exception as e:
            print(f"Error connecting to database: {e}")

    def disconnect(self):
        if self.connection:
            self.connection.close()
            self.connection = None