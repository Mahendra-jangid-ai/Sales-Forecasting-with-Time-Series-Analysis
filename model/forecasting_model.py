import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

def forecast_sales(df, steps=12):
    cols = [c.strip().lower() for c in df.columns]

    sales_col = None
    if "sales" in cols:
        sales_col = df.columns[cols.index("sales")]
    elif "amount" in cols:
        sales_col = df.columns[cols.index("amount")]
        df[sales_col] = df[sales_col].replace('[\$,]', '', regex=True).astype(float)
    elif "revenue" in cols:
        sales_col = df.columns[cols.index("revenue")]
    elif "boxes shipped" in cols:
        sales_col = df.columns[cols.index("boxes shipped")]
    else:
        raise ValueError(f"No valid sales column found. Available: {list(df.columns)}")

    if "date" not in cols:
        raise ValueError("Dataset must have a 'Date' column for time series forecasting")

    date_col = df.columns[cols.index("date")]
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df = df.dropna(subset=[date_col]) 
    df = df.sort_values(by=date_col)

    ts = df.groupby(pd.Grouper(key=date_col, freq="M"))[sales_col].sum()

    model = ARIMA(ts, order=(2,1,2))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=steps)
    forecast_df = pd.DataFrame({"Date": pd.date_range(ts.index[-1]+pd.offsets.MonthBegin(), periods=steps, freq="M"),
                                "Forecast": forecast})

    fig, ax = plt.subplots()
    ts.plot(ax=ax, label="Historical Sales")
    forecast.plot(ax=ax, label="Forecast", color="red")
    ax.legend()

    return fig, forecast_df
