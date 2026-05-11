import pandas as pd
import logging
from sqlalchemy import create_engine

logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:

    df = pd.read_csv("data/processed/cleaned_dataset.csv")

    engine = create_engine("sqlite:///database/uk_data.db")

    df.to_sql(
        "travel_data",
        engine,
        if_exists="replace",
        index=False
    )

    logging.info("Data stored successfully")

    print("Database updated successfully!")

except Exception as e:

    logging.exception("Database storage failed")

    print(e)