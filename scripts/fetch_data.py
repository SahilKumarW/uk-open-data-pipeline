import pandas as pd
import logging
from datetime import datetime

# Logging setup
logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

CSV_URL = "https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv"

try:

    logging.info("Downloading CSV dataset")

    df = pd.read_csv(CSV_URL)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    output_path = f"data/raw/dataset_{timestamp}.csv"

    df.to_csv(output_path, index=False)

    logging.info(f"Raw data saved to {output_path}")

    print("Data fetched successfully!")

except Exception as e:

    logging.exception("Error during data fetch")

    print(e)