import pandas as pd
import numpy as np

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data.csv")

# =========================
# DATA CLEANING
# =========================
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df['Date'] = pd.to_datetime(df['Date'])

df['Units Sold'] = pd.to_numeric(df['Units Sold'])
df['Unit Price'] = pd.to_numeric(df['Unit Price'])
df['Total Revenue'] = pd.to_numeric(df['Total Revenue'])

# Date features
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['YearMonth'] = df['Date'].dt.to_period('M')

# =========================
# BASIC KPIs
# =========================

def get_kpis():
    return {
        "total_revenue": round(float(df['Total Revenue'].sum()), 2),
        "total_orders": int(df['Transaction ID'].nunique()),
        "avg_order_value": round(float(df['Total Revenue'].mean()), 2),
        "total_units_sold": int(df['Units Sold'].sum())
    }

# =========================
# SALES / TIME SERIES
# =========================

def get_monthly_sales():
    monthly = df.groupby('YearMonth')['Total Revenue'].sum()
    return {str(k): v for k, v in monthly.items()}

def get_monthly_growth():
    monthly = df.groupby('YearMonth')['Total Revenue'].sum()
    growth = monthly.pct_change() * 100
    growth = growth.replace([np.inf, -np.inf], 0).fillna(0)
    return {str(k): v for k, v in growth.items()}

def get_yearly_sales():
    return df.groupby('Year')['Total Revenue'].sum().to_dict()

def get_daily_sales():
    return df.groupby(df['Date'].dt.date)['Total Revenue'].sum().to_dict()

# =========================
# PRODUCT ANALYSIS
# =========================

def get_top_products(n=5):
    return df.groupby('Product Name')['Total Revenue'].sum() \
        .sort_values(ascending=False).head(n).to_dict()

def get_least_products(n=5):
    return df.groupby('Product Name')['Total Revenue'].sum() \
        .sort_values().head(n).to_dict()

def get_top_categories():
    return df.groupby('Product Category')['Total Revenue'].sum() \
        .sort_values(ascending=False).to_dict()

def get_best_category():
    return df.groupby('Product Category')['Total Revenue'].sum().idxmax()

# =========================
# REGION ANALYSIS
# =========================

def get_region_sales():
    return df.groupby('Region')['Total Revenue'].sum().to_dict()

def get_region_ranking():
    return df.groupby('Region')['Total Revenue'].sum() \
        .sort_values(ascending=False).to_dict()

def get_best_region():
    return df.groupby('Region')['Total Revenue'].sum().idxmax()

def get_worst_region():
    return df.groupby('Region')['Total Revenue'].sum().idxmin()

# =========================
# PAYMENT ANALYSIS
# =========================

def get_payment_methods():
    return df['Payment Method'].value_counts().to_dict()

def get_revenue_by_payment():
    return df.groupby('Payment Method')['Total Revenue'].sum().to_dict()

# =========================
# CATEGORY ANALYSIS
# =========================

def get_category_percentage():
    category = df.groupby('Product Category')['Total Revenue'].sum()
    percentage = (category / category.sum()) * 100
    return percentage.round(2).to_dict()

# =========================
# NUMPY STATISTICS
# =========================

def get_revenue_stats():
    r = df['Total Revenue'].values
    return {
        "mean": float(np.mean(r)),
        "median": float(np.median(r)),
        "std_dev": float(np.std(r)),
        "max": float(np.max(r)),
        "min": float(np.min(r)),
        "percentile_25": float(np.percentile(r, 25)),
        "percentile_75": float(np.percentile(r, 75))
    }

def get_quantity_stats():
    q = df['Units Sold'].values
    return {
        "total_units": int(np.sum(q)),
        "avg_units": float(np.mean(q)),
        "max_units": int(np.max(q)),
        "min_units": int(np.min(q))
    }

# =========================
# ADVANCED ANALYTICS
# =========================

def get_revenue_distribution():
    hist = np.histogram(df['Total Revenue'], bins=5)
    return {
        "bins": hist[1].tolist(),
        "frequency": hist[0].tolist()
    }

def get_order_segments():
    high = df[df['Total Revenue'] > 500].shape[0]
    low = df[df['Total Revenue'] <= 500].shape[0]

    return {
        "high_value_orders": int(high),
        "low_value_orders": int(low)
    }

def get_top_days():
    daily = df.groupby(df['Date'].dt.date)['Total Revenue'].sum()
    top = daily.sort_values(ascending=False).head(3)
    return {str(k): v for k, v in top.items()}

def get_sales_trend():
    monthly = df.groupby('YearMonth')['Total Revenue'].sum()

    trend = []
    for i in range(1, len(monthly)):
        if monthly.iloc[i] > monthly.iloc[i-1]:
            trend.append("Growth")
        else:
            trend.append("Decline")

    return trend

def get_outliers():
    revenue = df['Total Revenue']

    q1 = np.percentile(revenue, 25)
    q3 = np.percentile(revenue, 75)
    iqr = q3 - q1

    outliers = df[(revenue < q1 - 1.5*iqr) | (revenue > q3 + 1.5*iqr)]

    return outliers[['Product Name', 'Total Revenue']].to_dict(orient='records')

def get_correlation():
    return float(df['Units Sold'].corr(df['Total Revenue']))

# =========================
# INSIGHTS
# =========================

def generate_insights():
    return [
        f"Top category: {get_best_category()}",
        f"Best region: {get_best_region()}",
        f"Worst region: {get_worst_region()}",
        f"Units vs Revenue correlation: {round(get_correlation(),2)}"
    ]

# =========================
# TEST
# =========================

if __name__ == "__main__":
    print("KPIs:", get_kpis())
    print("Category %:", get_category_percentage())
    print("Region Ranking:", get_region_ranking())
    print("Order Segments:", get_order_segments())
    print("Top Days:", get_top_days())
    print("Outliers:", get_outliers())