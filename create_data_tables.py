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

# Function to create tables
def create_tables():
    table_definitions = {
        "CovidPhases": """
            CREATE TABLE IF NOT EXISTS CovidPhases (
                date DATE PRIMARY KEY,
                phase TEXT NULL
            );
        """,
        "Cases": """
            CREATE TABLE IF NOT EXISTS Cases (
                date DATE PRIMARY KEY,
                daily_confirmed_cases INT NULL,
                false_positive_cases  INT NULL,
                cumulative_cases INT NULL,
                daily_imported_cases INT NULL,
                daily_local_transmission_cases INT NULL,
                local_dorm_residence_cases INT NULL,
                local_non_dorm_residence_cases INT NULL,
                linked_community_cases   INT NULL,
                unlinked_community_cases INT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """,
        "Vaccination": """
            CREATE TABLE IF NOT EXISTS Vaccination (
                date DATE PRIMARY KEY,
                cumulative_vaccine_doses INT NULL,
                cumulative_vaccinated_individuals INT NULL,
                cumulative_completed_vaccination_individuals INT NULL,
                percentage_of_population_who_completed_at_least_one_dose FLOAT NULL,
                percentage_of_population_who_completed_vaccination FLOAT NULL,
                sinovac_vaccine_doses INT NULL,
                cumulative_sinovac_vaccine_individuals INT NULL,
                doses_of_other_vaccines_recognised_by_WHO INT NULL,
                cumulative_individuals_using_other_vaccines_recognised_by_WHO INT NULL,
                individuals_who_took_booster_shots INT NULL,
                population_percentage_who_taken_booster_shots FLOAT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """,
        "deaths": """
            CREATE TABLE IF NOT EXISTS deaths (
                date DATE PRIMARY KEY,
                daily_deaths INT NULL,
                cumulative_deaths INT NULL,
                non_covid_related_deaths INT NULL,
                covid_pos_deaths INT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """,
        "HospitalizedPatients": """
            CREATE TABLE IF NOT EXISTS HospitalizedPatients (
                date DATE PRIMARY KEY,
                daily_discharged_patients INT NULL,
                cumulative_discharged_patients INT NULL,
                discharged_for_isolation INT NULL,
                still_hospitalized_patients INT NULL,
                ICU_patients INT NULL,
                general_wards_patients INT NULL,
                patients_in_isolation  INT NULL,
                patients_requring_oxygen_supplementation_or_unstable INT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """,
        "HospitalDischarges": """
            CREATE TABLE IF NOT EXISTS HospitalDischarges (
                date DATE PRIMARY KEY,
                total_hospital_discharges INT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """,
        "IsolationCases": """
            CREATE TABLE IF NOT EXISTS IsolationCases (
                date DATE PRIMARY KEY,
                total_completed_isolation_cases INT NULL,
                FOREIGN KEY (date) REFERENCES CovidPhases(date)
            );
        """
    }

    connection = create_connection()
    if connection is None:
        print("Failed to connect to the database.")
        return

    cursor = connection.cursor()
    for table_name, table_sql in table_definitions.items():
        try:
            cursor.execute(table_sql)
            print(f"Table '{table_name}' created successfully or already exists.")
        except Error as e:
            print(f"Error creating table '{table_name}': {e}")

    cursor.close()
    connection.close()
    print("Database connection closed.")

# Run the function to create tables
if __name__ == "__main__":
    create_tables()

#-------Infomation about the data's column names + index positioning  ----------#
# Date (0), Daily Confirmed (1), False Positives Found (2), Cumulative Confirmed (3),
# Daily Discharged (4), Passed but not due to COVID (5), Cumulative Discharged (6),
#  Discharged to Isolation (7), Still Hospitalised (8), Daily Deaths  (9)                                                                  1
# Cumulative Deaths (10), Tested positive demise (11), Daily Imported (12)
# Daily Local transmission (13), Local cases residing in dorms MOH report (14),
#Local cases not residing in doms MOH report (15), Intensive Care Unit (ICU) (16),
# General Wards MOH report (17), # In Isolation MOH report (18), 
# Total Completed Isolation MOH report  (19), Total Hospital Discharged MOH report (20)
# Requires Oxygen Supplementation or Unstable (21), Linked community cases (22)
# Unlinked community cases (23), Phase (24), Cumulative Vaccine Doses (25)
# Cumulative Individuals Vaccinated (26), Cumulative Individuals Vaccination Completed (27)
# Perc population completed at least one dose (28), Perc population completed vaccination (29)
# Sinovac vaccine doses (30), Cumulative individuals using Sinovac vaccine (31)
# Doses of other vaccines recognised by WHO (32),
# Cumulative individuals using other vaccines recognised by WHO (33) 
# Number taken booster shots (34), Perc population taken booster shots (35)