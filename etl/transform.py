import pandas as pd

def transform_data(features_df, sales_df, stores_df):
    features_df['Date'] = pd.to_datetime(features_df['Date'])
    sales_df['Date'] = pd.to_datetime(sales_df['Date'],dayfirst=True)

    markdown_columns = [
        'MarkDown1',
        'MarkDown2',
        'MarkDown3',
        'MarkDown4',
        'MarkDown5'
    ]
    features_df = features_df.drop(columns=markdown_columns, errors='ignore')

    dim_store = stores_df.drop_duplicates().reset_index(drop=True)

    dim_date = features_df[['Date','IsHoliday']].drop_duplicates().reset_index(drop=True)

    dim_date['year'] = dim_date['Date'].dt.year
    dim_date['month'] = dim_date['Date'].dt.month
    dim_date['day_of_week'] = dim_date['Date'].dt.day_name()

    dim_features = features_df.drop_duplicates().reset_index(drop=True)
    fact_sales = sales_df.copy()


    def normalize(df):
        df.columns = df.columns.str.lower().str.replace(' ', '_') 
        return df

    dim_date = normalize(dim_date)
    dim_features = normalize(dim_features)
    dim_store = normalize(dim_store)
    fact_sales = normalize(fact_sales)

    return dim_date, dim_features, dim_store, fact_sales