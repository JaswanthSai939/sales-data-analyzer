# Sales Data Analyzer

## Overview

This project focuses on analyzing sales data to understand business performance, identify trends, and extract meaningful insights. The goal is to transform raw transactional data into a structured and visually understandable format using data analytics techniques. The system processes the dataset using Python and presents the results through an interactive dashboard built with web technologies.

## Problem Statement

In real-world scenarios, businesses generate large amounts of sales data every day. However, simply storing this data is not enough. It is difficult to extract useful insights such as which products are performing well, which regions generate the most revenue, how sales are changing over time, and what type of orders contribute most to revenue. This project addresses these challenges by analyzing the data and presenting the results in a clear and visual manner.

## Dataset

The dataset used in this project is taken from Kaggle:

https://www.kaggle.com/datasets/shreyanshverma27/online-sales-dataset-popular-marketplace-data

This dataset contains online sales transaction data where each row represents a single purchase. It includes details such as Transaction ID, Customer ID, Product Name, Product Category, Units Sold, Unit Price, Total Revenue, Region, Payment Method, and Date. This structure allows analysis across time, product performance, and geographical regions.

## Methodology

The project follows a structured approach. First, the dataset is loaded using Pandas. Then, data cleaning is performed by removing duplicates and handling missing values. After that, data transformation is applied by converting date fields and extracting useful features such as month and year. Next, data analysis is carried out using Pandas and NumPy. Finally, the results are visualized using charts on the frontend.

## Analysis Performed

The project includes multiple types of analysis such as monthly and daily sales trends, identification of top and least performing products, category-wise revenue contribution, region-wise performance analysis, payment method distribution, order segmentation into high-value and low-value transactions, revenue distribution using histogram, detection of outliers using statistical methods, and correlation analysis between units sold and revenue.

## Dashboard Features

The dashboard provides a clear visual representation of the analysis. It includes a monthly revenue chart to observe trends over time, a top products chart to identify best-performing items, a category distribution chart to understand contribution by category, a region performance chart to compare geographical sales, an order segmentation chart to differentiate high-value and low-value orders, and a revenue distribution chart to analyze how revenue values are spread.

## Technologies Used

This project uses Python for data processing, Pandas for data manipulation and analysis, NumPy for numerical and statistical operations, Flask for building backend APIs, HTML, CSS, and JavaScript for frontend development, and Chart.js for data visualization.

## Project Structure

sales-data-analyzer/

analysis.py – Data processing and analysis logic  
app.py – Flask API server  
data.csv – Dataset  
index.html – Dashboard UI  
about.html – Project explanation page  
script.js – Frontend logic and API calls  
style.css – Styling  
requirements.txt – Dependencies  
README.md – Project documentation  

## How to Run the Project

Clone the repository using the command:
git clone https://github.com/your-username/sales-data-analyzer.git

Navigate to the project folder:
cd sales-data-analyzer

Create a virtual environment and activate it.

Install the required dependencies:
pip install -r requirements.txt

Run the Flask application:
python app.py

Open your browser and go to:
http://127.0.0.1:5000

## Key Insights

From the analysis, it can be observed that some product categories contribute significantly more revenue than others. A small number of products generate a large portion of total sales. Certain regions consistently perform better than others. Most transactions fall into the low-value category, and sales patterns vary over time instead of remaining constant.

## Conclusion

This project demonstrates how raw sales data can be transformed into meaningful insights using data analytics and visualization techniques. The dashboard simplifies complex data into an understandable format, making it easier to analyze business performance and support better decision-making.