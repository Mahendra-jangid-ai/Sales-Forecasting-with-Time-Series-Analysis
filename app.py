from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
import os
from model.forecasting_model import forecast_sales

app = Flask(__name__)

UPLOAD_FOLDER = "data"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/forecast", methods=["POST"])
def forecast():
    if "file" not in request.files:
        return "No file uploaded"
    file = request.files["file"]
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    df = pd.read_csv(filepath, parse_dates=True, index_col=0)

    forecast_fig, forecast_data = forecast_sales(df)

    plot_path = os.path.join("static", "forecast.png")
    forecast_fig.savefig(plot_path)

    return render_template("forecast.html",
                           forecast_table=forecast_data.to_html(classes="table table-striped", border=0),
                           forecast_plot=plot_path)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
