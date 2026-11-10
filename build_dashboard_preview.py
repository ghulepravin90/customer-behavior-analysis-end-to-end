import csv
import json

csv_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\cleaned_customer_behavior.csv"
html_path = r"C:\Users\Pravin Ghule\Downloads\BT_Mini_Project\Customer_Behavior_Analysis_Project\customer_dashboard_preview.html"

records = []
with open(csv_path, mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        records.append({
            "id": r["Customer_ID"],
            "age": int(r["Age"]),
            "age_group": r["Age_Group"],
            "gender": r["Gender"],
            "item": r["Item_Purchased"],
            "category": r["Category"],
            "amount": float(r["Purchase_Amount"]),
            "location": r["Location"],
            "rating": float(r["Review_Rating"]),
            "subscription": r["Subscription_Status"],
            "shipping": r["Shipping_Type"],
            "discount": r["Discount_Applied"],
            "promo": r["Promo_Code_Used"],
            "purchases": int(r["Previous_Purchases"]),
            "segment": r["Customer_Segment"],
            "ltv": float(r["Estimated_LTV"]),
            "payment": r["Payment_Method"]
        })

json_data = json.dumps(records)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Customer Purchasing Behavior & Segmentation Dashboard | Power BI Simulation</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    :root {{
      --bg-base: #0f172a;
      --bg-surface: #1e293b;
      --card-bg: #1e293b;
      --card-border: #334155;
      --primary-blue: #38bdf8;
      --accent-indigo: #6366f1;
      --accent-teal: #14b8a6;
      --accent-coral: #f43f5e;
      --accent-amber: #f59e0b;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    body {{ background: var(--bg-base); color: var(--text-main); padding: 24px; min-height: 100vh; }}
    .container {{ max-width: 1440px; margin: 0 auto; }}

    /* Header */
    .header {{
      display: flex; justify-content: space-between; align-items: center;
      padding: 16px 24px; background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
      border: 1px solid var(--card-border); border-radius: 12px; margin-bottom: 20px;
    }}
    .header-title h1 {{ font-size: 22px; font-weight: 700; color: #fff; }}
    .header-title p {{ font-size: 13px; color: var(--text-muted); margin-top: 3px; }}
    .badge {{
      background: rgba(56, 189, 248, 0.15); color: var(--primary-blue);
      border: 1px solid rgba(56, 189, 248, 0.4); padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 600;
    }}

    /* Filters Bar */
    .filters-bar {{
      display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)) 100px; gap: 12px;
      background: var(--bg-surface); border: 1px solid var(--card-border); padding: 14px 20px; border-radius: 10px; margin-bottom: 24px;
    }}
    .filter-item {{ display: flex; flex-direction: column; gap: 4px; }}
    .filter-item label {{ font-size: 11px; text-transform: uppercase; color: var(--text-muted); font-weight: 700; }}
    .filter-item select {{
      background: #0f172a; color: #fff; border: 1px solid #475569; padding: 8px 10px; border-radius: 6px; font-size: 13px; outline: none;
    }}
    .filter-item select:focus {{ border-color: var(--primary-blue); }}
    .btn-reset {{
      background: #475569; color: #fff; border: none; border-radius: 6px; font-size: 12px; font-weight: 600; cursor: pointer; height: 35px; align-self: flex-end;
    }}
    .btn-reset:hover {{ background: #64748b; }}

    /* KPI Cards */
    .kpi-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 24px; }}
    .kpi-card {{
      background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; padding: 18px 20px;
    }}
    .kpi-title {{ font-size: 12px; color: var(--text-muted); text-transform: uppercase; font-weight: 600; margin-bottom: 6px; }}
    .kpi-val {{ font-size: 28px; font-weight: 700; color: var(--primary-blue); }}
    .kpi-sub {{ font-size: 12px; color: var(--text-muted); margin-top: 6px; }}

    /* Grid Sections */
    .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }}
    .grid-3 {{ display: grid; grid-template-columns: 2fr 1fr; gap: 20px; margin-bottom: 20px; }}
    .card {{
      background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 10px; padding: 20px;
      display: flex; flex-direction: column;
    }}
    .card-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }}
    .card-head h3 {{ font-size: 15px; font-weight: 600; color: #fff; }}
    .card-head p {{ font-size: 12px; color: var(--text-muted); }}
    .canvas-wrap {{ position: relative; flex-grow: 1; min-height: 250px; width: 100%; }}

    /* Table */
    table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
    th {{ text-align: left; padding: 10px 8px; color: var(--text-muted); border-bottom: 1px solid #334155; font-weight: 600; }}
    td {{ padding: 10px 8px; border-bottom: 1px solid #1e293b; color: #cbd5e1; }}
    tr:hover td {{ background: #273549; color: #fff; }}
    .pill {{ padding: 3px 8px; border-radius: 4px; font-size: 11px; font-weight: 600; }}
    .pill-loyal {{ background: rgba(56, 189, 248, 0.2); color: #38bdf8; }}
    .pill-reg {{ background: rgba(99, 102, 241, 0.2); color: #a5b4fc; }}
    .pill-occ {{ background: rgba(148, 163, 184, 0.2); color: #cbd5e1; }}

    @media (max-width: 900px) {{
      .grid-2, .grid-3 {{ grid-template-columns: 1fr; }}
      .filters-bar {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <header class="header">
      <div class="header-title">
        <h1>Customer Behavior & Purchasing Pattern Analytics</h1>
        <p>End-to-End Pipeline: Python (Cleaning) ➔ PostgreSQL (Insights) ➔ Power BI Dashboard | Pravin Ghule</p>
      </div>
      <div><span class="badge">Interactive Simulation</span></div>
    </header>

    <!-- Slicers Bar -->
    <div class="filters-bar">
      <div class="filter-item">
        <label>Customer Segment</label>
        <select id="filterSegment">
          <option value="ALL">All Segments</option>
          <option value="Loyal Customers (25+ Purchases)">Loyal (25+ Purchases)</option>
          <option value="Regular Customers (8-24 Purchases)">Regular (8-24 Purchases)</option>
          <option value="Occasional / New (1-7 Purchases)">Occasional / New (1-7 Purchases)</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Age Group</label>
        <select id="filterAgeGroup">
          <option value="ALL">All Age Groups</option>
          <option value="18-25 (Gen Z)">18-25 (Gen Z)</option>
          <option value="26-35 (Millennial)">26-35 (Millennial)</option>
          <option value="36-50 (Gen X)">36-50 (Gen X)</option>
          <option value="51+ (Senior)">51+ (Senior)</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Gender</label>
        <select id="filterGender">
          <option value="ALL">All Genders</option>
          <option value="Female">Female</option>
          <option value="Male">Male</option>
          <option value="Other">Other</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Shipping Type</label>
        <select id="filterShipping">
          <option value="ALL">All Shipping Types</option>
          <option value="Standard">Standard</option>
          <option value="Express">Express</option>
          <option value="Next Day Air">Next Day Air</option>
          <option value="Free Shipping">Free Shipping</option>
          <option value="2-Day Shipping">2-Day Shipping</option>
        </select>
      </div>
      <div class="filter-item">
        <label>Discount Applied</label>
        <select id="filterDiscount">
          <option value="ALL">All Orders</option>
          <option value="Yes">Discount Applied</option>
          <option value="No">Full-Price Orders</option>
        </select>
      </div>
      <button class="btn-reset" id="resetBtn">Reset</button>
    </div>

    <!-- KPI Row -->
    <div class="kpi-row">
      <div class="kpi-card">
        <div class="kpi-title">Total Revenue</div>
        <div class="kpi-val" id="kpiRevenue">$0</div>
        <div class="kpi-sub">Filtered Total Spend</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Average Order Value (AOV)</div>
        <div class="kpi-val" id="kpiAOV" style="color: var(--accent-teal);">$0</div>
        <div class="kpi-sub">Revenue / Total Orders</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Total Customers</div>
        <div class="kpi-val" id="kpiCustomers" style="color: var(--accent-indigo);">0</div>
        <div class="kpi-sub" id="kpiLoyalShare">Loyal Share: 0%</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-title">Total Estimated LTV</div>
        <div class="kpi-val" id="kpiLTV" style="color: var(--accent-coral);">$0</div>
        <div class="kpi-sub">Cumulative Customer Value</div>
      </div>
    </div>

    <!-- Section 1: Customer Segmentation & Demographics -->
    <div class="grid-3">
      <div class="card">
        <div class="card-head">
          <div>
            <h3>Purchasing Revenue Across Age Groups</h3>
            <p>Evaluating spending volume and transaction count by age demographic</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="ageChart"></canvas>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <div>
            <h3>Customer Segment Share</h3>
            <p>Frequency-based segmentation</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="segmentChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Section 2: Category & Shipping Analysis -->
    <div class="grid-2">
      <div class="card">
        <div class="card-head">
          <div>
            <h3>Revenue by Product Category</h3>
            <p>Comparison of transaction totals across categories</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="categoryChart"></canvas>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <div>
            <h3>Shipping Type Distribution & AOV</h3>
            <p>Orders and average order value by fulfillment method</p>
          </div>
        </div>
        <div class="canvas-wrap">
          <canvas id="shippingChart"></canvas>
        </div>
      </div>
    </div>

    <!-- Section 3: High-Value Customer Sample Table -->
    <div class="card">
      <div class="card-head">
        <div>
          <h3>High-Value Customers in Filtered View (Top Estimated LTV)</h3>
          <p>Key repeat buyers driving long-term commercial revenue</p>
        </div>
      </div>
      <div style="overflow-x: auto;">
        <table>
          <thead>
            <tr>
              <th>Customer ID</th>
              <th>Age Group</th>
              <th>Gender</th>
              <th>Category</th>
              <th>Item Purchased</th>
              <th>Order Amt</th>
              <th>Prior Purchases</th>
              <th>Segment</th>
              <th>Est. Lifetime Value</th>
            </tr>
          </thead>
          <tbody id="tableBody"></tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const data = {json_data};

    let ageChart = null;
    let segmentChart = null;
    let categoryChart = null;
    let shippingChart = null;

    function formatMoney(num) {{
      return '$ ' + num.toLocaleString('en-US', {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }});
    }}

    function update() {{
      const fSeg = document.getElementById('filterSegment').value;
      const fAge = document.getElementById('filterAgeGroup').value;
      const fGen = document.getElementById('filterGender').value;
      const fShip = document.getElementById('filterShipping').value;
      const fDisc = document.getElementById('filterDiscount').value;

      const filtered = data.filter(d => {{
        if (fSeg !== 'ALL' && d.segment !== fSeg) return false;
        if (fAge !== 'ALL' && d.age_group !== fAge) return false;
        if (fGen !== 'ALL' && d.gender !== fGen) return false;
        if (fShip !== 'ALL' && d.shipping !== fShip) return false;
        if (fDisc !== 'ALL' && d.discount !== fDisc) return false;
        return true;
      }});

      const totalRev = filtered.reduce((acc, d) => acc + d.amount, 0);
      const totalCust = filtered.length;
      const aov = totalCust > 0 ? totalRev / totalCust : 0;
      const totalLtv = filtered.reduce((acc, d) => acc + d.ltv, 0);
      const loyalCust = filtered.filter(d => d.segment.startsWith('Loyal')).length;
      const loyalShare = totalCust > 0 ? ((loyalCust / totalCust) * 100).toFixed(1) : 0;

      document.getElementById('kpiRevenue').textContent = formatMoney(totalRev);
      document.getElementById('kpiAOV').textContent = formatMoney(aov);
      document.getElementById('kpiCustomers').textContent = totalCust.toLocaleString();
      document.getElementById('kpiLTV').textContent = formatMoney(totalLtv);
      document.getElementById('kpiLoyalShare').textContent = `Loyal Segment: ${{loyalShare}}% of Base`;

      // 1. Age Group Chart
      const ageGroups = ["18-25 (Gen Z)", "26-35 (Millennial)", "36-50 (Gen X)", "51+ (Senior)"];
      const ageRev = ageGroups.map(ag => filtered.filter(d => d.age_group === ag).reduce((a, b) => a + b.amount, 0));

      if (ageChart) ageChart.destroy();
      ageChart = new Chart(document.getElementById('ageChart').getContext('2d'), {{
        type: 'bar',
        data: {{
          labels: ageGroups,
          datasets: [{{
            label: 'Revenue ($)',
            data: ageRev,
            backgroundColor: '#38bdf8',
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }}
          }}
        }}
      }});

      // 2. Segment Donut Chart
      const segLabels = ['Loyal (25+)', 'Regular (8-24)', 'Occasional (1-7)'];
      const segValues = [
        filtered.filter(d => d.segment.startsWith('Loyal')).reduce((a, b) => a + b.amount, 0),
        filtered.filter(d => d.segment.startsWith('Regular')).reduce((a, b) => a + b.amount, 0),
        filtered.filter(d => d.segment.startsWith('Occasional')).reduce((a, b) => a + b.amount, 0)
      ];

      if (segmentChart) segmentChart.destroy();
      segmentChart = new Chart(document.getElementById('segmentChart').getContext('2d'), {{
        type: 'doughnut',
        data: {{
          labels: segLabels,
          datasets: [{{
            data: segValues,
            backgroundColor: ['#38bdf8', '#6366f1', '#64748b'],
            borderWidth: 2, borderColor: '#1e293b'
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{
            legend: {{ position: 'bottom', labels: {{ color: '#fff', boxWidth: 12, padding: 12 }} }}
          }}
        }}
      }});

      // 3. Category Bar Chart
      const cats = Array.from(new Set(data.map(d => d.category))).sort();
      const catRev = cats.map(c => filtered.filter(d => d.category === c).reduce((a, b) => a + b.amount, 0));

      if (categoryChart) categoryChart.destroy();
      categoryChart = new Chart(document.getElementById('categoryChart').getContext('2d'), {{
        type: 'bar',
        data: {{
          labels: cats,
          datasets: [{{
            label: 'Revenue ($)',
            data: catRev,
            backgroundColor: '#14b8a6',
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }}
          }}
        }}
      }});

      // 4. Shipping Type Chart
      const ships = ["Standard", "Express", "Next Day Air", "Free Shipping", "2-Day Shipping"];
      const shipRev = ships.map(s => filtered.filter(d => d.shipping === s).reduce((a, b) => a + b.amount, 0));

      if (shippingChart) shippingChart.destroy();
      shippingChart = new Chart(document.getElementById('shippingChart').getContext('2d'), {{
        type: 'bar',
        data: {{
          labels: ships,
          datasets: [{{
            label: 'Revenue ($)',
            data: shipRev,
            backgroundColor: '#f59e0b',
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true, maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ display: false }}, ticks: {{ color: '#94a3b8' }} }},
            y: {{ grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }}
          }}
        }}
      }});

      // 5. High LTV Table
      const topLtv = [...filtered].sort((a,b) => b.ltv - a.ltv).slice(0, 8);
      const tbody = document.getElementById('tableBody');
      tbody.innerHTML = '';
      topLtv.forEach(d => {{
        const tr = document.createElement('tr');
        const pillClass = d.segment.startsWith('Loyal') ? 'pill-loyal' : (d.segment.startsWith('Regular') ? 'pill-reg' : 'pill-occ');
        tr.innerHTML = `
          <td style="font-weight: 600; color: #fff;">${{d.id}}</td>
          <td>${{d.age_group}}</td>
          <td>${{d.gender}}</td>
          <td>${{d.category}}</td>
          <td>${{d.item}}</td>
          <td>${{formatMoney(d.amount)}}</td>
          <td>${{d.purchases}}</td>
          <td><span class="pill ${{pillClass}}">${{d.segment.split(' ')[0]}}</span></td>
          <td style="color: #38bdf8; font-weight: 600;">${{formatMoney(d.ltv)}}</td>
        `;
        tbody.appendChild(tr);
      }});
    }}

    ['filterSegment', 'filterAgeGroup', 'filterGender', 'filterShipping', 'filterDiscount'].forEach(id => {{
      document.getElementById(id).addEventListener('change', update);
    }});

    document.getElementById('resetBtn').addEventListener('click', () => {{
      document.getElementById('filterSegment').value = 'ALL';
      document.getElementById('filterAgeGroup').value = 'ALL';
      document.getElementById('filterGender').value = 'ALL';
      document.getElementById('filterShipping').value = 'ALL';
      document.getElementById('filterDiscount').value = 'ALL';
      update();
    }});

    update();
  </script>
</body>
</html>
"""

with open(html_path, mode="w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated interactive Customer Behavior dashboard preview: {html_path}")
