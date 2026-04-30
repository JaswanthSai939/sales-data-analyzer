# Sales Data Analyzer

This study focuses on analyzing sales data to understand business performance, revenue trends, and customer purchasing behavior. The goal is to transform raw transactional data into meaningful insights through data analytics and visualization.

## Live Demo

Frontend: https://sales-data-analyzer.netlify.app/
Backend API: https://sales-data-analyzer-yrpu.onrender.com/ 

## Dataset

The dataset used in this study is sourced from Kaggle:  
https://www.kaggle.com/datasets/shreyanshverma27/online-sales-dataset-popular-marketplace-data

Each row in the dataset represents a transaction and includes the following information:
- Transaction ID  
- Product Name and Category  
- Units Sold  
- Unit Price  
- Total Revenue  
- Region  
- Payment Method  
- Date  

## Problem Statement

Businesses generate large volumes of sales data, but it is often difficult to extract useful insights directly from raw data. Without proper analysis, it becomes challenging to identify high-performing products, understand regional performance, or track sales trends over time.

This study addresses these challenges by analyzing the dataset and presenting the results through an interactive dashboard.

## Data Processing

The dataset is processed using Python. The following steps are performed:
- Removal of duplicate records  
- Handling of missing values  
- Conversion of data types (dates and numeric fields)  
- Feature extraction such as year, month, and day  

## Analysis Performed

The following analyses are carried out in this study:

- Calculation of key performance indicators such as total revenue, total orders, average order value, and total units sold  
- Monthly, daily, and yearly revenue analysis  
- Identification of top-performing and least-performing products  
- Category-wise revenue contribution  
- Region-wise sales performance and ranking  
- Payment method analysis  
- Order segmentation into high-value and low-value transactions  
- Revenue distribution using histogram analysis  
- Outlier detection using statistical methods  
- Correlation analysis between units sold and revenue  

## Dashboard Features

The frontend dashboard presents the analysis using charts and summary cards. It includes:

- KPI cards for quick overview of business performance  
- Monthly revenue trend chart  
- Top products bar chart  
- Category distribution pie chart  
- Region performance comparison  
- Order segmentation visualization  
- Revenue distribution chart  

The dashboard allows users to quickly understand patterns and trends in the data without manually analyzing raw values.

## System Architecture

The system follows a simple full-stack architecture:

1. Data is loaded and processed using Python with Pandas and NumPy  
2. Analytical functions are implemented in the backend  
3. A Flask API exposes the processed data as endpoints  
4. The frontend fetches data using JavaScript  
5. Charts are rendered using Chart.js  

## Technologies Used

Backend:
- Python  
- Pandas  
- NumPy  
- Flask  

Frontend:
- HTML  
- CSS  
- JavaScript  
- Chart.js  

Deployment:
- Render (Backend API)  
- Netlify (Frontend Hosting)  

## Key Insights

- Certain product categories contribute significantly more to total revenue  
- A small number of products generate a large portion of sales  
- Regional performance varies, with some regions consistently outperforming others  
- Most transactions fall into the low-value category  
- Sales trends show variation across different months  
- Revenue distribution indicates the presence of a few high-value transactions  

## Conclusion

This study demonstrates how raw sales data can be transformed into meaningful insights using data analytics techniques. The dashboard provides a clear and interactive way to understand business performance, helping users make informed decisions based on data.

## Future Improvements

- Adding interactive filters such as region and time period  
- Enhancing the user interface with modern design elements  
- Implementing authentication for user access  
- Extending the analysis with predictive modeling  
- Improving performance with optimized data handling  

## Author

Narahari Sai Jaswanth  
