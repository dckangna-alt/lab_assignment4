import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    df = df.dropna()
    return df

def compute_statistics(df):
    stats = {
        "mean": df.mean(numeric_only=True),
        "min": df.min(numeric_only=True),
        "max": df.max(numeric_only=True),
        "std": df.std(numeric_only=True)
    }
    return stats

def group_by_month(df):
    if "date" not in df.columns:
        return None
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.month
    grouped = df.groupby("month").mean(numeric_only=True)
    return grouped

def plot_daily_temperature(df):
    if "date" in df.columns and "temperature" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
        plt.plot(df["date"], df["temperature"])
        plt.title("Daily Temperature")
        plt.xlabel("Date")
        plt.ylabel("Temperature")
        plt.show()

def plot_monthly_rainfall(df):
    if "date" in df.columns and "rainfall" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
        df["month"] = df["date"].dt.month
        monthly = df.groupby("month")["rainfall"].sum()
        monthly.plot(kind="bar")
        plt.title("Monthly Rainfall")
        plt.xlabel("Month")
        plt.ylabel("Rainfall")
        plt.show()

def plot_humidity_vs_temperature(df):
    if "humidity" in df.columns and "temperature" in df.columns:
        plt.scatter(df["temperature"], df["humidity"])
        plt.title("Humidity vs Temperature")
        plt.xlabel("Temperature")
        plt.ylabel("Humidity")
        plt.show()

def combined_plots(df):
    if "temperature" in df.columns and "humidity" in df.columns:
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 1)
        if "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"])
            plt.plot(df["date"], df["temperature"])
            plt.title("Daily Temperature")

        plt.subplot(1, 2, 2)
        plt.scatter(df["temperature"], df["humidity"])
        plt.title("Temp vs Humidity")

        plt.tight_layout()
        plt.show()

def export_cleaned_data(df, path):
    df.to_csv(path, index=False)

def main():
    raw_path = "your_weather_data.csv"
    cleaned_path = "cleaned_weather_data.csv"

    df = load_data(raw_path)
    df = clean_data(df)

    stats = compute_statistics(df)
    print("Statistics:\n", stats)

    monthly_summary = group_by_month(df)
    if monthly_summary is not None:
        print("\nMonthly Summary:\n", monthly_summary)

    plot_daily_temperature(df)
    plot_monthly_rainfall(df)
    plot_humidity_vs_temperature(df)
    combined_plots(df)

    export_cleaned_data(df, cleaned_path)
    print("\nCleaned data exported successfully.")

if _name_ == "_main_":
    main()
