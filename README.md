# 🍽️ Zomato India Restaurant Dashboard

An interactive data dashboard built with **Streamlit** and **Plotly** to explore restaurant trends, ratings, cuisine insights, and pricing across major Indian cities.

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=flat-square&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-purple?style=flat-square&logo=plotly)

---

## 📊 Features

- **KPI Metrics** — total restaurants, avg rating, avg cost, % online order & table booking
- **City Distribution** — horizontal bar chart of restaurant counts per city
- **Cuisine Breakdown** — donut chart of top cuisines
- **Rating Distribution** — histogram of restaurant ratings
- **Cost vs Rating Scatter** — bubble chart with vote size encoding
- **Restaurant Types** — bar chart of dining categories
- **Avg Rating by Cuisine** — ranked horizontal bar chart
- **City × Cuisine Heatmap** — cross-tabulated average ratings
- **Top Restaurants Table** — sortable, color-coded leaderboard

## 🎛️ Filters

- City, Cuisine, Restaurant Type
- Avg cost range slider
- Minimum rating slider
- Online order / Table booking toggles

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/zomato-dashboard.git
cd zomato-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate the dataset
```bash
python generate_data.py
```

### 4. Run the dashboard
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` 🎉

---

## 📁 Project Structure

```
zomato-dashboard/
├── app.py              # Main Streamlit dashboard
├── generate_data.py    # Dataset generator script
├── zomato_data.csv     # Generated dataset (1,200 restaurants)
├── requirements.txt    # Python dependencies
└── README.md
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web app framework |
| Plotly Express | Interactive charts |
| Pandas | Data manipulation |
| NumPy | Numerical operations |

---

## 📸 Screenshots

> Add a screenshot of your running dashboard here for maximum GitHub impact!
> `![Dashboard Screenshot](screenshot.png)`

---

## 💡 What I Learned

- Building multi-page interactive dashboards with Streamlit
- Creating rich data visualizations with Plotly (bar, pie, scatter, heatmap, histogram)
- Data filtering and aggregation with Pandas
- UI theming with custom CSS in Streamlit

---

## 📄 License

MIT — feel free to use and modify!
