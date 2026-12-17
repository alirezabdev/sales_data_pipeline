# Python Sales Data Pipeline

A modular Python ETL project for processing sales data, validating records, storing structured data in MariaDB, and generating CSV reports.

## Project Overview

This project implements a sales data pipeline using Python.

It reads sales records from CSV files, cleans and validates the data, organizes records into structured groups, stores processed information in a MariaDB database, and generates sales reports.

## Features

- CSV data extraction
- Data cleaning and validation
- Duplicate record detection
- Invalid record handling
- Data grouping and transformation
- MariaDB database integration
- Sales performance reporting
- Logging and error handling
- Modular Python architecture

## Project Architecture

The project follows an ETL-inspired workflow:

1. **Extract:** Read sales data from CSV files.
2. **Transform:** Clean, validate, and group records.
3. **Database:** Store processed records in MariaDB.
4. **Report:** Calculate sales metrics using processed data in memory.
5. **Load:** Export generated reports into CSV files.

**Note:** Reports are generated directly from processed data in memory, not by querying the database again.

## Project Structure

```text
sales_data_pipeline/
│
├── main.py
├── extract.py
├── transform.py
├── database.py
├── reporter.py
├── loader.py
│
├── sales.csv
├── sales_stress_test_fixed.csv
│
├── total_report.csv
├── product_report.csv
├── customer_report.csv
├── daily_report.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python 3.15.2
- MariaDB
- MySQL Connector/Python 26.10.0
- CSV
- Logging

## Database Schema

The project uses a MariaDB database named `store_db` with four tables:

- `customers`
- `products`
- `orders`
- `order_items`

### Table Relationships

- Each customer can have multiple orders.
- Each order can contain multiple products.
- Each product can appear in multiple order items.

### Database Setup

First, create the database:

```sql
CREATE DATABASE store_db;
USE store_db;
```

Then create the tables:

```sql
CREATE TABLE customers (
    customer_id BIGINT NOT NULL,
    customer_name VARCHAR(100),
    PRIMARY KEY (customer_id)
);

CREATE TABLE products (
    product_id BIGINT NOT NULL,
    product_name VARCHAR(100),
    PRIMARY KEY (product_id)
);

CREATE TABLE orders (
    order_id BIGINT NOT NULL,
    customer_id BIGINT NOT NULL,
    order_date DATE NOT NULL,
    PRIMARY KEY (order_id),
    KEY customer_id (customer_id),
    CONSTRAINT orders_ibfk_1
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_id BIGINT NOT NULL,
    product_id BIGINT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    PRIMARY KEY (order_id, product_id),
    KEY product_id (product_id),
    CONSTRAINT order_items_ibfk_1
        FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    CONSTRAINT order_items_ibfk_2
        FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);
```

## Installation

### Prerequisites

- Python 3.15.2
- MariaDB server installed and running
- `store_db` database and its tables created

### Clone the Repository

```bash
git clone https://github.com/alirezabdev/sales_data_pipeline.git
cd sales_data_pipeline
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Configuration

The database connection settings are currently defined in `database.py`.

The default local configuration uses:

- Host: `localhost`
- User: `root`
- Database: `store_db`

Make sure your MariaDB configuration matches the connection settings in the project.

For local educational use only. Do not publish real database passwords or credentials.

## Usage

Make sure MariaDB is running and the database is ready.

Run the pipeline:

```bash
python main.py
```

The default input file is:

```text
sales_stress_test_fixed.csv
```

You can use `sales.csv` for smaller test runs by changing the input filename in `main.py`.

## Generated Reports

The pipeline generates four CSV reports:

| File | Description |
|---|---|
| `total_report.csv` | Overall sales metrics |
| `product_report.csv` | Product sales analysis |
| `customer_report.csv` | Customer sales analysis |
| `daily_report.csv` | Daily sales analysis |

## Sample Datasets

Two synthetic datasets are included:

- `sales.csv`: A smaller dataset for basic testing.
- `sales_stress_test_fixed.csv`: A larger dataset containing valid records, duplicate records, and invalid values for testing data-cleaning logic.

All included datasets are intended for educational and testing purposes.

## Project Goals

This project was developed to practice:

- Python programming and modular design
- Data extraction and transformation
- Data validation and cleaning
- Database integration
- Automated reporting
- Basic ETL pipeline development
