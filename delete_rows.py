import mysql.connector
from mysql.connector import Error

# Function to connect to the database
def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Higurashi1983",  # Add your MySQL root password if applicable
            database="SingaporeCovid"
        )
        if connection.is_connected():
            print("Connected to the database")
        return connection
    except Error as e:
        print(f"Error: '{e}'")
        return None

# Function to delete all rows from the tables
def delete_all_rows():
    table_names = [
        "CovidPhases",
        "Cases",
        "Vaccination",
        "deaths",
        "HospitalizedPatients",
        "HospitalDischarges",
        "IsolationCases"
    ]

    connection = create_connection()
    if connection is None:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    
    try:
        # Disable foreign key checks
        cursor.execute("SET foreign_key_checks = 0;")
        print("Foreign key checks disabled.")
        
        for table_name in table_names:
            try:
                # Deleting all rows from the table (TRUNCATE is used for efficiency)
                cursor.execute(f"TRUNCATE TABLE {table_name};")
                print(f"All rows deleted from the '{table_name}' table.")
            except Error as e:
                print(f"Error deleting rows from table '{table_name}': {e}")
        
        # Enable foreign key checks again
        cursor.execute("SET foreign_key_checks = 1;")
        print("Foreign key checks enabled.")
    
    except Error as e:
        print(f"Error disabling/enabling foreign key checks: {e}")

    cursor.close()
    connection.close()
    print("Database connection closed.")

# Run the function to delete all rows
if __name__ == "__main__":
    delete_all_rows()
