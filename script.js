const BASE_URL = "https://sales-data-analyzer-yrpu.onrender.com";

console.log("SCRIPT LOADED");

// Helper function
async function fetchData(endpoint) {
    try {
        const res = await fetch(`${BASE_URL}${endpoint}`);
        if (!res.ok) throw new Error("API failed");
        return await res.json();
    } catch (error) {
        console.error("Error fetching:", endpoint, error);
        return null;
    }
}

// Wait for backend (Render cold start)
setTimeout(loadDashboard, 2000);

async function loadDashboard() {

    // ==========================
    // KPI DATA
    // ==========================
    const kpi = await fetchData("/kpis");
    if (kpi) {
        document.getElementById("revenue").innerHTML = "Revenue<br>₹" + kpi.total_revenue;
        document.getElementById("orders").innerHTML = "Orders<br>" + kpi.total_orders;
        document.getElementById("avg").innerHTML = "Avg Order<br>₹" + kpi.avg_order_value;
        document.getElementById("units").innerHTML = "Units Sold<br>" + kpi.total_units_sold;
    }

    // ==========================
    // MONTHLY SALES
    // ==========================
    const monthly = await fetchData("/monthly-sales");
    if (monthly) {
        new Chart(document.getElementById("monthlyChart"), {
            type: "line",
            data: {
                labels: Object.keys(monthly),
                datasets: [{
                    label: "Revenue",
                    data: Object.values(monthly),
                    borderWidth: 2,
                    fill: false
                }]
            }
        });
    }

    // ==========================
    // TOP PRODUCTS
    // ==========================
    const products = await fetchData("/top-products");
    if (products) {
        new Chart(document.getElementById("productChart"), {
            type: "bar",
            data: {
                labels: Object.keys(products),
                datasets: [{
                    label: "Revenue",
                    data: Object.values(products)
                }]
            }
        });
    }

    // ==========================
    // CATEGORY PIE
    // ==========================
    const category = await fetchData("/category-percentage");
    if (category) {
        new Chart(document.getElementById("categoryChart"), {
            type: "pie",
            data: {
                labels: Object.keys(category),
                datasets: [{
                    data: Object.values(category)
                }]
            }
        });
    }

    // ==========================
    // REGION
    // ==========================
    const region = await fetchData("/region-ranking");
    if (region) {
        new Chart(document.getElementById("regionChart"), {
            type: "bar",
            data: {
                labels: Object.keys(region),
                datasets: [{
                    label: "Revenue",
                    data: Object.values(region)
                }]
            }
        });
    }

    // ==========================
    // SEGMENTS
    // ==========================
    const segment = await fetchData("/order-segments");
    if (segment) {
        new Chart(document.getElementById("segmentChart"), {
            type: "doughnut",
            data: {
                labels: ["High Value", "Low Value"],
                datasets: [{
                    data: [
                        segment.high_value_orders,
                        segment.low_value_orders
                    ]
                }]
            }
        });
    }

    // ==========================
    // DISTRIBUTION (FIXED)
    // ==========================
    const dist = await fetchData("/revenue-distribution");
    if (dist) {
        new Chart(document.getElementById("distributionChart"), {
            type: "bar",
            data: {
                labels: dist.bins
                    .slice(0, -1)
                    .map(v => Math.round(v)), // ✅ FIXED HERE
                datasets: [{
                    label: "Frequency",
                    data: dist.frequency
                }]
            }
        });
    }
}
