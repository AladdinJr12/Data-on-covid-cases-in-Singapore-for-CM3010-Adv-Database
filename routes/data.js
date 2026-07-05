const express = require("express");
const router = express.Router();

// Import the database connection from index.js which was imported from db.js
const db = require("../db"); // 

//----Handle POST requests to /individual-data-----//
router.post("/individual-data", (req, res) => {

    const { action, datePicker, dataSelection } = req.body;
    console.log(datePicker)
    // Sanitize the table name to avoid SQL injection
    const validTables = [
        "Cases",
        "HospitalizedPatients",
        "deaths",
        "Vaccination",
        "HospitalDischarges",
        "IsolationCases",
    ];

    if (!validTables.includes(dataSelection)) {
        return res.status(400).send("Invalid table selected");
    }
    
    if (action === "DataForThatDate") {
        const query = `SELECT * FROM ${dataSelection} WHERE date = ?`
        db.query(query, [datePicker], (err, results) => {
            if (err) {
                console.error(err);
                return res.status(500).send("Database query error");
            }
            console.log(results)
            res.render("datapage.ejs", {data: results, tableName: dataSelection, datePicker: datePicker });
        });
    }

    else if(action==="OverallData"){
        // First is to query to get the columns (excluding the date column) from the selected table
        const getColumnsQuery = `DESCRIBE ${dataSelection}`;
                
        db.query(getColumnsQuery, (err, columns) => {
            if (err) {
                console.error(err);
                return res.status(500).send("Error retrieving table columns");
            }

            // Filter out the 'date' column (we don't want to aggregate it)
            const columnNames = columns.filter(col => col.Field !== 'date').map(col => col.Field);

            // Build the aggregation query dynamically
            let aggregationQuery = 'SELECT ';
            const aggregationFunctions = ['SUM', 'MAX', 'MIN', 'AVG'];

            columnNames.forEach(col => {
                aggregationFunctions.forEach(func => {
                    aggregationQuery += `${func}(${col}) AS ${func}_${col}, `;
                });
            });

            //---Remove the trailing comma and space from the query---//
            aggregationQuery = aggregationQuery.slice(0, -2);

            //---Finalize the query---//
            aggregationQuery += ` FROM ${dataSelection}`;

            //----Execute the aggregation query---//
            db.query(aggregationQuery, (err, results) => {
                if (err) {
                    console.error(err);
                    return res.status(500).send("Database query error");
                }
                
                console.log(results);

                // Render the results to the page
                res.render("overallDataPage.ejs", { data: results, tableName: dataSelection, tableAttributes: columnNames});
            });
        });
    }
});

//----Handle POST requests for the covid phase data from a start date to an end date-----//
router.post("/covid-phase", (req, res) => {
    const {startDate,endDate } = req.body;
    const query = `SELECT * FROM CovidPhases WHERE date BETWEEN ? AND ?`;

    // Execute the query
    db.query(query, [startDate, endDate], (err, results) => {
        if (err) {
            console.error(err);
            return res.status(500).send("Error fetching data");
        }

        //----Format the date data such that it is "Month day, year"----//
        const formattedResults = results.map(row => {
            const formattedDate = new Date(row.date).toLocaleDateString("en-US", {
                year: "numeric",
                month: "long",
                day: "numeric"
            });

            // Return the row with the formatted date
            return { ...row, date: formattedDate };
        });

        //----Render the results on the covidPhases.ejs page---//
        res.render("covidPhases.ejs", {covidPhase: formattedResults, startDate: startDate, endDate: endDate });
    });

})


//----Handle POST requests to all the data tables for the selected date-----//
router.post("/all-data-for-specified-date", (req, res) => {
    const validTables = [
        "CovidPhases",
        "Cases",
        "HospitalizedPatients",
        "deaths",
        "Vaccination",
        "HospitalDischarges",
        "IsolationCases",
    ];
    
    const { datePickerForAllData } = req.body;

    //----setting up function to run the query for each table---
    const getDataForDate = (table, date) => {
        return new Promise((resolve, reject) => {
            const query = `SELECT * FROM ${table} WHERE date = ?`;
            db.query(query, [date], (err, results) => {
                if (err) {
                    reject(err);
                } else {
                    resolve(results);
                }
            });
        });
    };

    //---Initialize constants to store results for each table----//
    const [covidPhases, cases, hospitalizedPatients, deaths, vaccination, hospitalDischarges, isolationCases] = validTables.map(table => {
        return getDataForDate(table, datePickerForAllData);
    });

     // Run all queries and wait for the results
     Promise.all([covidPhases, cases, hospitalizedPatients, deaths, vaccination, hospitalDischarges, isolationCases])
     .then((results) => {
         // Store each table's result in a constant
         const [covidPhasesData, casesData, hospitalizedPatientsData, deathsData, vaccinationData, hospitalDischargesData, isolationCasesData] = results;

         // Render the data to the new EJS page
         res.render("allDataForSelectedDate.ejs", {
             covidPhases: covidPhasesData,
             cases: casesData,
             hospitalizedPatients: hospitalizedPatientsData,
             deaths: deathsData,
             vaccination: vaccinationData,
             hospitalDischarges: hospitalDischargesData,
             isolationCases: isolationCasesData,
             date: datePickerForAllData,
         });
     })
     .catch((err) => {
         console.error(err);
         res.status(500).send("Error fetching data from the database");
     });

});


// Export the router object so index.js can access it
module.exports = router;