import pandas as pd

def extract_data():

    features_df = pd.read_csv(r'C:\Users\aadit\OneDrive\Desktop\Retail_sales_ETL_pipeline\data\Features_dataset.csv')
    sales_df = pd.read_csv(r'C:\Users\aadit\OneDrive\Desktop\Retail_sales_ETL_pipeline\data\sales_dataset.csv')
    stores_df = pd.read_csv(r'C:\Users\aadit\OneDrive\Desktop\Retail_sales_ETL_pipeline\data\stores_dataset.csv')

    print("features dataset")
    print(features_df.head())
    print(features_df.dtypes)
    print("sales dataset")
    print(sales_df.head())
    print(sales_df.dtypes)
    print("stores dataset")
    print(stores_df.head())
    print(stores_df.dtypes)

    return features_df, sales_df, stores_df
