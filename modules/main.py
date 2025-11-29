from data_processor.data_loader import DataLoader
from data_processor.data_model import Race
from pathlib import Path

from rich.pretty import pprint
import logging

logging.basicConfig(
    level   = logging.INFO,
    format  = "%(asctime)s - %(name)s - %(levelname)s - %(filename)s - %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S",
)


if __name__ == "__main__":
    logging.info("Starting the main application...")

    data_loader = DataLoader()
    base_dir = Path(__file__).parent
    data_loader.load_races(str(base_dir / "data" / "races.csv"))
    data_loader.load_results(str(base_dir / "data" / "results.csv"))
    data_loader.load_sectionals(str(base_dir / "data" / "sectime.csv"))

    logging.info(f"Loaded results data with length: {len(data_loader.races)}")

    pprint(data_loader.races[1])
    pprint(data_loader.results[1])
    pprint(data_loader.sectionals[1])

    
