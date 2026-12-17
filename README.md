Python Sales Data Pipeline



A modular Python ETL project for processing sales data, validating records, storing structured data in MariaDB, and generating CSV reports.



Project Overview



This project implements a simple sales data pipeline using Python.



It reads sales records from CSV files, cleans and validates the data, organizes records into structured groups, stores the processed information in a MariaDB database, and generates sales reports.



Features



\- CSV data extraction

\- Data cleaning and validation

\- Duplicate record detection

\- Invalid record handling

\- Data grouping and transformation

\- MariaDB database integration

\- Sales performance reporting

\- Logging and error handling

\- Modular Python architecture



Project Architecture



The project follows an ETL-inspired workflow:



1\. Extract: Read sales data from CSV files.

2\. Transform: Clean, validate, and group records.

3\. Database: Store processed records in MariaDB.

4\. Report: Calculate sales metrics using processed data in memory.

5\. Load: Export generated reports into CSV files.



Note: Reports are generated directly from processed data in memory, not by querying the database again.



Project Structure



sales-data-pipeline/

│

├── main.py

├── extract.py

├── transform.py

├── database.py

├── reporter.py

├── loader.py

│

├── sales.csv

├── sales\_stress\_test\_fixed.csv

│

├── total\_report.csv

├── product\_report.csv

├── customer\_report.csv

├── daily\_report.csv

│

├── requirements.txt

├── .gitignore

└── README.md



Technologies Used



\- Python 3.15.2

\- MariaDB

\- MySQL Connector/Python 26.10.0

\- CSV

\- Logging



Database Schema



The project uses a MariaDB database named "store\_db" with four tables:



\- "customers"

\- "products"

\- "orders"

\- "order\_items"



Relationships:



\- Each customer can have multiple orders.

\- Each order can contain multiple products.

\- Each product can appear in multiple order items.



Database Setup



Create the database:



CREATE DATABASE store\_db;

USE store\_db;



Create the tables:



CREATE TABLE customers (

&nbsp;   customer\_id BIGINT NOT NULL,

&nbsp;   customer\_name VARCHAR(100),

&nbsp;   PRIMARY KEY (customer\_id)

);



CREATE TABLE products (

&nbsp;   product\_id BIGINT NOT NULL,

&nbsp;   product\_name VARCHAR(100),

&nbsp;   PRIMARY KEY (product\_id)

);



CREATE TABLE orders (

&nbsp;   order\_id BIGINT NOT NULL,

&nbsp;   customer\_id BIGINT NOT NULL,

&nbsp;   order\_date DATE NOT NULL,

&nbsp;   PRIMARY KEY (order\_id),

&nbsp;   FOREIGN KEY (customer\_id)

&nbsp;       REFERENCES customers(customer\_id)

);



CREATE TABLE order\_items (

&nbsp;   order\_id BIGINT NOT NULL,

&nbsp;   product\_id BIGINT NOT NULL,

&nbsp;   quantity INT NOT NULL,

&nbsp;   unit\_price DECIMAL(12,2) NOT NULL,

&nbsp;   PRIMARY KEY (order\_id, product\_id),

&nbsp;   FOREIGN KEY (order\_id)

&nbsp;       REFERENCES orders(order\_id),

&nbsp;   FOREIGN KEY (product\_id)

&nbsp;       REFERENCES products(product\_id)

);



Installation



Prerequisites



\- Python installed

\- MariaDB server installed and running

\- "store\_db" database and its tables created



Install Dependencies



Clone the repository:



git clone YOUR\_REPOSITORY\_URL

cd sales-data-pipeline



Install the required Python package:



python -m pip install -r requirements.txt



Configuration



The database connection settings are currently defined in "database.py".



The default local configuration uses:



\- Host: "localhost"

\- User: "root"

\- Database: "store\_db"



Make sure your MariaDB configuration matches the connection settings in the project.



For local educational use only. Do not publish real database passwords or credentials.



Usage



Make sure MariaDB is running and the database is ready.



Run the pipeline:



python main.py



The default input file is:



sales\_stress\_test\_fixed.csv



You can use "sales.csv" for smaller test runs by changing the input filename in "main.py".



Generated Reports



The pipeline generates four CSV reports:



File| Description

"total\_report.csv"| Overall sales metrics

"product\_report.csv"| Product sales analysis

"customer\_report.csv"| Customer sales analysis

"daily\_report.csv"| Daily sales analysis



Sample Datasets



Two synthetic datasets are included:



\- "sales.csv": A smaller dataset for basic testing.

\- "sales\_stress\_test\_fixed.csv": A larger dataset containing valid records, duplicate records, and invalid values for testing data-cleaning logic.



All included datasets are intended for educational and testing purposes.



Project Goals



This project was developed to practice:



\- Python programming and modular design

\- Data extraction and transformation

\- Data validation and cleaning

\- Database integration

\- Automated reporting

\- Basic ETL pipeline development

