import subprocess
import logging
import sys

logging.basicConfig(
    filename='logs/pipeline.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

scripts = [
    "scripts/fetch_data.py",
    "scripts/process_data.py",
    "scripts/store_data.py"
]

try:

    logging.info("Pipeline started")

    for script in scripts:

        print(f"\nRunning {script}...")

        subprocess.run(
            ["python", script],
            check=True
        )

    logging.info("Pipeline completed successfully")

    print("\nPipeline completed successfully!")

except subprocess.CalledProcessError:

    logging.exception("Pipeline failed")

    print(f"\nPipeline failed while running {script}")

    sys.exit(1)