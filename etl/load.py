from sqlalchemy import create_engine
from urllib.parse import quote_plus

def load_data(dim_date, dim_features, dim_store, fact_sales):
    db_name = 'retail_project'
    db_host = 'localhost'
    db_password = quote_plus("Aadi@123")
    db_port = '5432'
    db_user = 'postgres'
    
    engine = create_engine(f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')

    dim_store.to_sql('dim_store', engine, if_exists='replace', index=False ,schema='public')
    dim_date.to_sql('dim_date', engine, if_exists='replace', index=False ,schema='public')
    dim_features.to_sql('dim_features', engine, if_exists='replace', index=False ,schema='public')
    fact_sales.to_sql('fact_sales', engine, if_exists='replace', index=False ,schema='public')

    print("Data loaded successfully into the PostgreSQL database.")