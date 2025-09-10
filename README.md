Sales Forecasting with Time Series
=================================

A web application that allows users to upload sales data and generate future sales forecasts using ARIMA time series modeling. The app provides both a visual forecast graph and tabular forecast data, with search functionality for easy exploration.

Features
--------

- Upload CSV files containing historical sales data.
- Automatically detects common sales columns: Sales, Amount, Revenue, or Boxes Shipped.
- Performs monthly aggregation for time series forecasting.
- Forecasts future sales using ARIMA.
- Interactive HTML table with search functionality.
- Responsive and modern UI using Tailwind CSS.
- Downloadable forecast results as a table and visual plot.

Folder Structure
----------------

SALES-FORECASTING-WITH-TIME-SERIES/
│── data/
│   └── Chocolate Sales.csv        # Sample dataset
│
│── model/
│   ├── forecasting_model.py       # ARIMA forecasting logic
│   └── __init__.py
│
│── static/
│   ├── css/
│   │   └── style.css              # Optional styling
│   ├── js/
│   │   └── script.js              # Search functionality for table
│   └── forecast.png               # Forecast output image
│
│── templates/
│   ├── index.html                 # Upload page
│   └── forecast.html              # Results page (plot + table)
│
│── app.py                         # Flask backend
│── requirements.txt               # Python dependencies
│── LICENSE                        # License
│── README.md                      # This file

Setup Instructions
------------------

1. Clone the repository:
   git clone https://github.com/Mahendra-jangid-ai/Sales-Forecasting-with-Time-Series-Analysis

2. Navigate to the project folder:
   cd SALES-FORECASTING-WITH-TIME-SERIES

3. Create and activate a Python virtual environment:
   python -m venv venv
   venv\Scripts\activate       # Windows
   source venv/bin/activate    # macOS/Linux

4. Install dependencies:
   pip install -r requirements.txt

5. Run the Flask app:
   python app.py

6. Open your browser and go to:
   http://localhost:5000

Usage
-----

1. Upload your CSV sales data on the homepage.
2. Click "Upload & Forecast".
3. View the forecast plot and table.
4. Use the search box to filter forecast data by date.
5. Go back to upload another file if needed.

Live Demo
---------

[Sales Forecasting Web App](https://sales-forecasting-with-time-series-fq17.onrender.com)

License
-------

This project is licensed under the MIT License.
