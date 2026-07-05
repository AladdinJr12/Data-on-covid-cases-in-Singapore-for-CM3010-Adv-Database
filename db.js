const mysql = require('mysql');

//--------Setting up database-----------//
const db = mysql.createConnection({
	host: "localhost",
	user: "root",
	password: "Higurashi1983",
	database: "SingaporeCovid"
});

//----connecting to database------#
db.connect((err) => {
	if(err) {
		throw err;
	}
	console.log("Connected to database");
});

module.exports = db;
