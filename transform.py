import requests
import pandas as pd
from datetime import datetime

def get_api_data():
    response = requests.get("http://localhost:5000/employees")
    return pd.DataFrame(response.json())

def get_csv_data():
    return pd.read_csv("employees.csv")

def validate(df):
    df = df.dropna()
    df = df[df["salary"] > 0]
    return df

def transform_data():
    api_df = get_api_data()
    api_df["source"] = "API"

    csv_df = get_csv_data()
    csv_df["source"] = "CSV"

    final_df = pd.concat([api_df, csv_df])
    final_df["load_date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return validate(final_df)

if __name__ == "__main__":
    print(transform_data())
