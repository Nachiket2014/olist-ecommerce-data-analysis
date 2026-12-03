# Brazilian E-Commerce Data Analysis

An end-to-end data analysis project exploring the Brazilian e-commerce marketplace using **MySQL, SQL, Python and Power BI**. This project focuses on transforming raw transactional data into meaningful business insights through data cleaning, exploratory analysis, SQL queries and interactive dashboards.

---

## Project Overview

This project analyzes the Brazilian E-Commerce Public Dataset by Olist to understand different aspects of e-commerce business performance.

The analysis covers sales performance, customer behavior, product categories, payment methods, seller performance, delivery operations, customer reviews and regional distribution.

The project follows a complete data analysis workflow, starting with raw dataset inspection and data quality checks, followed by cleaning, SQL analysis, Python-based analysis and Power BI visualization.

## Business Objectives

- Analyze overall sales and revenue performance.
- Understand customer purchasing behavior.
- Identify top-performing products and categories.
- Evaluate payment methods and transaction patterns.
- Analyze seller and regional performance.
- Measure delivery performance and delays.
- Understand customer satisfaction through review scores.
- Identify data quality issues and validate processed datasets.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| MySQL | Relational database management |
| SQL | Business queries and data analysis |
| Power BI | Interactive dashboards and visualization |
| Git & GitHub | Version control and project management |
| VS Code | Development environment |

## Project Workflow

1. **Data Collection:** Obtain the original Olist e-commerce datasets.
2. **Data Inspection:** Examine dataset structure, columns, data types, missing values and duplicates.
3. **Data Quality Analysis:** Investigate missing timestamps, unusual transactions, duplicate records and invalid business values.
4. **Data Cleaning:** Process and prepare datasets for analysis.
5. **Database Management:** Load and organize the data in MySQL.
6. **SQL Analysis:** Perform business, customer, product, operational and advanced analysis.
7. **Python Analysis:** Analyze sales, customers, products, categories, payments, sellers, reviews, deliveries and regions.
8. **Power BI Visualization:** Build an interactive three-page dashboard to present business performance and analytical findings.

## Power BI Dashboard

The Power BI dashboard contains three analytical pages.

### 1. Executive Overview

Provides a high-level view of overall e-commerce performance, including key performance indicators, revenue trends, top revenue-generating categories and order status distribution.

![Executive Overview](powerbi/screenshots/executive_overview.png)

### 2. Product & Sales Analysis

Focuses on product and sales performance, helping explore product categories, revenue contribution and sales-related trends.

![Product and Sales Analysis](powerbi/screenshots/product_sales_analysis.png)

### 3. Customer & Delivery Analysis

Explores customer-related performance, customer distribution, review patterns and delivery performance.

![Customer and Delivery Analysis](powerbi/screenshots/customer_delivery_analysis.png)

**Dashboard file:** `powerbi/Olist_Ecommerce_Analysis.pbix`

Open the PBIX file using Microsoft Power BI Desktop to explore the report.

## SQL Analysis

SQL analysis is organized into four scripts:

| File | Analysis |
|---|---|
| `01_business_analysis.sql` | Business and sales analysis |
| `02_customer_product_analysis.sql` | Customer and product analysis |
| `03_operations_analysis.sql` | Operational analysis |
| `04_advanced_analysis.sql` | Advanced analytical queries |

These scripts use SQL to investigate business performance and answer analytical questions using relational data.

## Python Analysis

The Python analysis modules are organized inside the `src/` directory.

| Module | Description |
|---|---|
| `cleaning.py` | Data cleaning pipeline |
| `data_loader.py` | Dataset loading |
| `sales_analysis.py` | Sales analysis |
| `monthly_sales.py` | Monthly sales trends |
| `category_analysis.py` | Product category analysis |
| `product_analysis.py` | Product performance |
| `customer_analysis.py` | Customer analysis |
| `payment_analysis.py` | Payment method analysis |
| `seller_analysis.py` | Seller performance |
| `delivery_analysis.py` | Delivery performance |
| `review_analysis.py` | Customer review analysis |
| `regional_analysis.py` | Regional analysis |

Additional root-level scripts support dataset inspection, data quality investigation, transaction analysis and cleaning verification.

## Project Structure

```text
E-commerce-data-analysis/
│
├── powerbi/
│   ├── Olist_Ecommerce_Analysis.pbix
│   └── screenshots/
│       ├── executive_overview.png
│       ├── product_sales_analysis.png
│       └── customer_delivery_analysis.png
│
├── sql/
│   ├── 01_business_analysis.sql
│   ├── 02_customer_product_analysis.sql
│   ├── 03_operations_analysis.sql
│   └── 04_advanced_analysis.sql
│
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── data_loader.py
│   ├── sales_analysis.py
│   ├── monthly_sales.py
│   ├── category_analysis.py
│   ├── product_analysis.py
│   ├── customer_analysis.py
│   ├── payment_analysis.py
│   ├── seller_analysis.py
│   ├── delivery_analysis.py
│   ├── review_analysis.py
│   └── regional_analysis.py
│
├── data_quality_check.py
├── data_quality_deep_check.py
├── inspect_dataset.py
├── investigate_transactions.py
├── main.py
├── test_data_loader.py
├── verify_cleaning.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

The raw and processed datasets are stored locally and excluded from GitHub to avoid uploading large dataset files.

## Dataset Information

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** Olist

The dataset contains anonymized e-commerce transaction information covering orders, customers, products, sellers, payments, reviews, delivery and geolocation.

It consists of multiple related CSV tables that can be connected for relational analysis.

To reproduce the project:

1. Obtain the Brazilian E-Commerce Public Dataset by Olist.
2. Place the original CSV files inside `data/raw/`.
3. Use the project's cleaning pipeline to generate processed datasets inside `data/processed/`.
4. Import the relevant datasets into MySQL before executing the SQL analysis scripts.

The dataset itself is not included in this repository.

## Installation & Setup

### Prerequisites

- Python 3.10 or later
- MySQL Server
- MySQL Workbench (recommended)
- Microsoft Power BI Desktop
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Nachiket2014/olist-ecommerce-data-analysis.git
```

```bash
cd olist-ecommerce-data-analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the dataset

Download the Olist dataset and place the original CSV files inside:

```text
data/raw/
```

Create the `data/processed/` directory if it does not already exist.

### 5. Run the cleaning pipeline

```bash
python main.py
```

### 6. Perform Python analysis

The analysis modules are available in the `src/` directory. Ensure the required datasets are prepared before running them.

### 7. Perform SQL analysis

Import the required datasets into MySQL, configure your database environment, and execute the SQL scripts from the `sql/` directory.

### 8. Explore the Power BI dashboard

Open:

```text
powerbi/Olist_Ecommerce_Analysis.pbix
```

Use Power BI Desktop to explore the dashboard.

## Key Areas of Analysis

The project investigates the following business areas:

- Revenue and sales performance
- Customer purchasing patterns
- Product and category performance
- Payment distribution
- Seller performance
- Delivery time and operational efficiency
- Customer review scores
- Regional distribution
- Data quality and transaction validation

The detailed findings and visual comparisons are presented in the SQL analysis and Power BI dashboard.

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory data analysis
- Python programming with Pandas
- SQL querying and relational analysis
- MySQL database management
- Business intelligence and dashboard development
- Data quality validation
- Data visualization
- Git and GitHub version control

## Author

**Nachiket Avhad**

Computer Engineering Student | Aspiring Data Analyst

GitHub: [Nachiket2014](https://github.com/Nachiket2014)

---

*This project was developed as a practical data analytics portfolio project to demonstrate an end-to-end approach to analyzing real-world e-commerce data.*