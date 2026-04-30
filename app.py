from flask import Flask, jsonify
from flask_cors import CORS
from analysis import *
import os

app = Flask(__name__)
CORS(app)

# =========================
# KPI ROUTES
# =========================

@app.route('/kpis')
def kpis():
    return jsonify(get_kpis())

# =========================
# SALES ROUTES
# =========================

@app.route('/monthly-sales')
def monthly_sales():
    return jsonify(get_monthly_sales())

@app.route('/monthly-growth')
def monthly_growth():
    return jsonify(get_monthly_growth())

@app.route('/yearly-sales')
def yearly_sales():
    return jsonify(get_yearly_sales())

@app.route('/daily-sales')
def daily_sales():
    return jsonify(get_daily_sales())

# =========================
# PRODUCT ROUTES
# =========================

@app.route('/top-products')
def top_products():
    return jsonify(get_top_products())

@app.route('/least-products')
def least_products():
    return jsonify(get_least_products())

@app.route('/categories')
def categories():
    return jsonify(get_top_categories())

@app.route('/category-percentage')
def category_percentage():
    return jsonify(get_category_percentage())

# =========================
# REGION ROUTES
# =========================

@app.route('/region-sales')
def region_sales():
    return jsonify(get_region_sales())

@app.route('/region-ranking')
def region_ranking():
    return jsonify(get_region_ranking())

@app.route('/best-region')
def best_region():
    return jsonify({"best_region": get_best_region()})

@app.route('/worst-region')
def worst_region():
    return jsonify({"worst_region": get_worst_region()})

# =========================
# PAYMENT ROUTES
# =========================

@app.route('/payment-methods')
def payment_methods():
    return jsonify(get_payment_methods())

@app.route('/payment-revenue')
def payment_revenue():
    return jsonify(get_revenue_by_payment())

# =========================
# STATISTICS ROUTES
# =========================

@app.route('/revenue-stats')
def revenue_stats():
    return jsonify(get_revenue_stats())

@app.route('/quantity-stats')
def quantity_stats():
    return jsonify(get_quantity_stats())

@app.route('/revenue-distribution')
def revenue_distribution():
    return jsonify(get_revenue_distribution())

# =========================
# ADVANCED ANALYTICS ROUTES
# =========================

@app.route('/order-segments')
def order_segments():
    return jsonify(get_order_segments())

@app.route('/top-days')
def top_days():
    return jsonify(get_top_days())

@app.route('/sales-trend')
def sales_trend():
    return jsonify(get_sales_trend())

@app.route('/outliers')
def outliers():
    return jsonify(get_outliers())

@app.route('/correlation')
def correlation():
    return jsonify({"correlation": get_correlation()})

# =========================
# INSIGHTS ROUTE
# =========================

@app.route('/insights')
def insights():
    return jsonify(generate_insights())

# =========================
# HEALTH CHECK
# =========================

@app.route('/')
def home():
    return jsonify({"message": "Sales API is running 🚀"})

# =========================
# RUN SERVER
# =========================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))