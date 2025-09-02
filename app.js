// Load JSON data (from Python export)
fetch("sales_data.json")
  .then(response => response.json())
  .then(data => {
    // === 1. Sales by Category (Bar Chart) ===
    let categoryTotals = {};
    data.forEach(row => {
      categoryTotals[row["Category"]] =
        (categoryTotals[row["Category"]] || 0) + row["Total Price"];
    });

    new Chart(document.getElementById("salesByCategory"), {
      type: "bar",
      data: {
        labels: Object.keys(categoryTotals),
        datasets: [{
          label: "Total Sales",
          data: Object.values(categoryTotals),
          backgroundColor: ["#4e79a7", "#f28e2b", "#e15759"]
        }]
      }
    });

    // === 2. Profit Trend Over Time (Line Chart) ===
    let monthlyProfit = {};
    data.forEach(row => {
      let date = new Date(row["Order Date"]);   // Convert properly
      let month = date.getFullYear() + "-" + String(date.getMonth() + 1).padStart(2, "0");
      monthlyProfit[month] = (monthlyProfit[month] || 0) + row["Profit"];
    });

    new Chart(document.getElementById("profitTrend"), {
      type: "line",
      data: {
        labels: Object.keys(monthlyProfit),
        datasets: [{
          label: "Profit",
          data: Object.values(monthlyProfit),
          borderColor: "#76b7b2",
          fill: false
        }]
      }
    });

    // === 3. Payment Method Distribution (Pie Chart) ===
    let paymentCounts = {};
    data.forEach(row => {
      let method = row["Payment Method"] || "Unknown";  // safeguard
      paymentCounts[method] = (paymentCounts[method] || 0) + 1;
    });

    new Chart(document.getElementById("paymentMethodChart"), {
      type: "pie",
      data: {
        labels: Object.keys(paymentCounts),
        datasets: [{
          data: Object.values(paymentCounts),
          backgroundColor: ["#59a14f", "#edc948", "#b07aa1", "#ff9da7", "#9c755f"]
        }]
      }
    });

  });
