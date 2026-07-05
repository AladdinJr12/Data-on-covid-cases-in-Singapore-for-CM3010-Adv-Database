import pandas as pd
import mysql.connector
from mysql.connector import Error

def safe_get_value(value):
    if pd.isna(value):
        return None  # Use None for SQL NULL values
    return value

# Function to check and print the value or NaN status
def check_and_print(value, label):
    if pd.isna(value):
        print(f"---{label}: {value}")
    # else:
    #     print(f"---{label}: {value}")

#----function for converting percentage string data into their float value---#
def safe_convert_to_float(value):
    #---in case the data is empty/null---#
    if pd.isna(value):
        return None  # Return None if the value is NaN
    try:
        return float(value.strip('%')) / 100
    except ValueError:
        return None  # Return None if the conversion fails

#----Function to connect to the database-----#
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

connection = create_connection()
if connection is None:
    print("Failed to connect to the database.")

cursor = connection.cursor()

csvFile = "covid19_sg.csv"
data = pd.read_csv(csvFile)

for index, row in data.iterrows():
    try:
#--SQL query for the table Covid phases with placeholders for parameters---#
        phaseSql = "INSERT INTO CovidPhases (`date`, `phase`) VALUES (%s, %s)"
        date_value =  row.iloc[0]   # 'date' is in the first column
        phase_value = safe_get_value ( row.iloc[24]) # 'phase' is in the 24th column
        # check_and_print( date_value, 0)
        # check_and_print( phase_value, 24)

#-------------------SQL query for the cases table-------------#
        casesSql = """
        INSERT INTO Cases (
            `date`, 
            `daily_confirmed_cases`,
            `false_positive_cases`, 
            `cumulative_cases`,
            `daily_imported_cases`,
            `daily_local_transmission_cases`,
            `local_dorm_residence_cases`,
            `local_non_dorm_residence_cases`,
            `linked_community_cases`,
            `unlinked_community_cases`
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        daily_confirmed_cases_value = safe_get_value( row.iloc[1])  
        false_positive_cases_value = safe_get_value( row.iloc[2])  
        cumulative_cases_value = safe_get_value( row.iloc[3])  
        daily_imported_cases_value = safe_get_value( row.iloc[12])
        daily_local_transmission_cases_value = safe_get_value( row.iloc[13])
        local_dorm_residence_cases_value = safe_get_value( row.iloc[14])
        local_non_dorm_residence_cases_value = safe_get_value( row.iloc[15])
        linked_community_cases_value = safe_get_value( row.iloc[22])
        unlinked_community_cases_value = safe_get_value( row.iloc[23])
        
# -------------------SQL query for the vaccination table-------------#
        vaccinationSql = """
        INSERT INTO Vaccination (
            `date`,
            `cumulative_vaccine_doses`, 
            `cumulative_vaccinated_individuals`,
            `cumulative_completed_vaccination_individuals`, 
            `percentage_of_population_who_completed_at_least_one_dose`,
            `percentage_of_population_who_completed_vaccination`,
            `sinovac_vaccine_doses`,
            `cumulative_sinovac_vaccine_individuals`,
            `doses_of_other_vaccines_recognised_by_WHO`,
            `cumulative_individuals_using_other_vaccines_recognised_by_WHO`,
            `individuals_who_took_booster_shots`,
            `population_percentage_who_taken_booster_shots`
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        total_vaccine_doses = safe_get_value( row.iloc[25])  
        total_vaccinated_individuals = safe_get_value( row.iloc[26])  
        total_completed_vaccination_individuals = safe_get_value( row.iloc[27])  
        one_dose_string_completed_population_percentage = safe_get_value( row.iloc[28])  
        completed_vaccination_population_percentage = safe_get_value( row.iloc[29])  
        sinovac_vaccines = safe_get_value( row.iloc[30])  
        total_sinovac_vaccines = safe_get_value( row.iloc[31])  
        other_WHO_vaccines = safe_get_value( row.iloc[32])  
        other_WHOvaccine_users = safe_get_value( row.iloc[33])  
        booster_shots_individuals = safe_get_value( row.iloc[34])  
        booster_population_percentage = safe_get_value( row.iloc[35])  

        #--****-Converting the percentages into float values--****--#
        one_dose_string_completed_population_float = safe_convert_to_float(
           one_dose_string_completed_population_percentage)
        
        completed_vaccination_population_float = safe_convert_to_float(
            completed_vaccination_population_percentage)
        
        booster_population_float = safe_convert_to_float(
            booster_population_percentage)

# ---------------SQL query for the deaths table----------------#
        deathsSql = """
        INSERT INTO deaths(
            `date`, 
            `daily_deaths`,
            `cumulative_deaths`,
            `non_covid_related_deaths`, 
            `covid_pos_deaths`
        ) VALUES (%s, %s, %s, %s, %s)
        """
        daily_deaths = safe_get_value( row.iloc[9])  
        total_deaths = safe_get_value( row.iloc[10])  
        non_covid_related_deaths = safe_get_value( row.iloc[5])  
        covid_pos_deaths = safe_get_value( row.iloc[11])  

# ---------------SQL query for the hospitalized patients table----------------#
        hospitalizedSql = """
        INSERT INTO HospitalizedPatients(
            `date`, 
            `daily_discharged_patients`,
            `cumulative_discharged_patients`, 
            `discharged_for_isolation`,
            `still_hospitalized_patients`,
            `ICU_patients`,
            `general_wards_patients`,
            `patients_in_isolation`,
            `patients_requring_oxygen_supplementation_or_unstable`
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        daily_discharges = safe_get_value( row.iloc[4])  
        total_discharges = safe_get_value( row.iloc[6])  
        isolation_discharges = safe_get_value( row.iloc[7])  
        still_hospitalized = safe_get_value( row.iloc[8])  
        ICU = safe_get_value( row.iloc[16])  
        general_wards = safe_get_value( row.iloc[17])  
        iso_patients =   safe_get_value( row.iloc[18])  
        unstable_patients = safe_get_value( row.iloc[21])  

# ---------------SQL query for the hospitalDischarges table----------------#
        dischargesSql = """
        INSERT INTO HospitalDischarges(
            `date`, 
            `total_hospital_discharges`
        ) VALUES (%s, %s)
        """

        total_MOH_discharges = safe_get_value( row.iloc[20])  

# ---------------SQL query for the IsolationCases table----------------#
        isolationSql = """
        INSERT INTO IsolationCases(
            `date`, 
            `total_completed_isolation_cases`
        ) VALUES (%s, %s)
        """

        total_iso = safe_get_value( row.iloc[19])  

# -------__________________Execute the SQL queries_______________---------#
        #---***--executing the phase sql---***----//
        cursor.execute(phaseSql, (date_value, phase_value))

        #---***--executing the cases sql---***----//
        cursor.execute(
            casesSql,
            (date_value, 
            daily_confirmed_cases_value,
            false_positive_cases_value,
            cumulative_cases_value,
            daily_imported_cases_value,
            daily_local_transmission_cases_value,
            local_dorm_residence_cases_value,
            local_non_dorm_residence_cases_value,
            linked_community_cases_value,
            unlinked_community_cases_value)
        )

        # ---***--executing the vaccination sql---***----//
        cursor.execute(
            vaccinationSql,
            (date_value, 
            total_vaccine_doses,
            total_vaccinated_individuals,
            total_completed_vaccination_individuals,
            one_dose_string_completed_population_float,
            completed_vaccination_population_float,
            sinovac_vaccines,
            total_sinovac_vaccines,
            other_WHO_vaccines,
            other_WHOvaccine_users,
            booster_shots_individuals,
            booster_population_float)
        )

        # ---***--executing the death sql---***----//
        cursor.execute(
            deathsSql,
            (date_value,
             daily_deaths,
             total_deaths,
             non_covid_related_deaths,
             covid_pos_deaths)
        )

        # ---***--executing the hospitalization sql---***----//
        cursor.execute(
            hospitalizedSql,
            (date_value,
             daily_discharges,
             total_discharges,
             isolation_discharges,
             still_hospitalized,
             ICU,
             general_wards,
             iso_patients,
             unstable_patients)
        )

        # ---***--executing the discharges sql---***----//
        cursor.execute(
            dischargesSql,
            (date_value,
             total_MOH_discharges)
        )
        
        # ---***--executing the isolation sql---***----//
        cursor.execute(
            isolationSql,
            (date_value,
             total_iso)
        )

    except Exception as e:
        print(f"Error inserting row {index} and value: : {e}")
    

connection.commit()
cursor.close()
connection.close()
print("Database connection closed.")




