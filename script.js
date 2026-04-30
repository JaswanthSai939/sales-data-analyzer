// ==========================
// KPI DATA
// ==========================
fetch("http://127.0.0.1:5000/kpis")
.then(res => res.json())
.then(data => {
    document.getElementById("revenue").innerHTML = "Revenue<br>₹" + data.total_revenue;
    document.getElementById("orders").innerHTML = "Orders<br>" + data.total_orders;
    document.getElementById("avg").innerHTML = "Avg Order<br>₹" + data.avg_order_value;
    document.getElementById("units").innerHTML = "Units Sold<br>" + data.total_units_sold;
});

// ==========================
// MONTHLY SALES
// ==========================
fetch("http://127.0.0.1:5000/monthly-sales")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("monthlyChart"), {
        type: "line",
        data: {
            labels: Object.keys(data),
            datasets: [{
                label: "Revenue",
                data: Object.values(data)
            }]
        }
    });
});

// ==========================
// TOP PRODUCTS
// ==========================
fetch("http://127.0.0.1:5000/top-products")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("productChart"), {
        type: "bar",
        data: {
            labels: Object.keys(data),
            datasets: [{
                label: "Revenue",
                data: Object.values(data)
            }]
        }
    });
});

// ==========================
// CATEGORY PIE
// ==========================
fetch("http://127.0.0.1:5000/category-percentage")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("categoryChart"), {
        type: "pie",
        data: {
            labels: Object.keys(data),
            datasets: [{
                data: Object.values(data)
            }]
        }
    });
});

// ==========================
// REGION CHART
// ==========================
fetch("http://127.0.0.1:5000/region-ranking")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("regionChart"), {
        type: "bar",
        data: {
            labels: Object.keys(data),
            datasets: [{
                label: "Revenue",
                data: Object.values(data)
            }]
        }
    });
});

// ==========================
// ORDER SEGMENTS
// ==========================
fetch("http://127.0.0.1:5000/order-segments")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("segmentChart"), {
        type: "doughnut",
        data: {
            labels: ["High Value", "Low Value"],
            datasets: [{
                data: [
                    data.high_value_orders,
                    data.low_value_orders
                ]
            }]
        }
    });
});

// ==========================
// DISTRIBUTION
// ==========================
fetch("http://127.0.0.1:5000/revenue-distribution")
.then(res => res.json())
.then(data => {
    new Chart(document.getElementById("distributionChart"), {
        type: "bar",
        data: {
            labels: data.bins.slice(0, -1),
            datasets: [{
                label: "Frequency",
                data: data.frequency
            }]
        }
    });
});