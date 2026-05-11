import pandas as pd
import glob
import logging

logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:

    files = glob.glob("data/raw/*.csv")

    if not files:
        raise Exception("No raw CSV files found")

    latest_file = sorted(files)[-1]

    logging.info(f"Processing file: {latest_file}")

    df = pd.read_csv(latest_file)

    df.dropna(inplace=True)

    output_path = "data/processed/cleaned_dataset.csv"

    df.to_csv(output_path, index=False)

    logging.info("Data cleaned successfully")

    print("Data processed successfully!")

except Exception as e:

    logging.exception("Error during processing")

    print(e)