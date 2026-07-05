//-------------Setting up the libraries and constants-----------#
//--Remember when if restarting lab, must run-----------//
//---Step 1: npm install express body - parser ejs express - session mysql---//
//----Step 2: Run node index.js---//
//---- Step3:     Go to localhost:portnumber/   -------------//


const express = require('express');
var bodyParser = require("body-parser");
const db = require('./db'); //--Importing the database connection---//


const app = express();
const port = 3000;

// Set up express, bodyparser and EJS
app.use(bodyParser.urlencoded({ extended: true }));
app.set('view engine', 'ejs'); // set the app to use ejs for rendering
app.use(express.static(__dirname + '/public')); // set location of static files

//---adding the secure session component---//
const session = require('express-session');
app.use(session({
    secret: 'user_secret_key',
    resave: false,
    saveUninitialized: false,
    cookie: { secure: false } // Set this to true if using HTTPS
}));

// Handle requests to the home page 
app.get('/', (req, res) => {
    res.render("homepage.ejs")
});

// Add all the route handlers in usersRoutes to the app under the path /users
const dataRoutes = require('./routes/data');
app.use('/data', dataRoutes);

// Make the web application listen for HTTP requests
app.listen(port, () => {
    console.log(`Example app listening on port ${port}`)
})


