from src.extract import  fetch_crypto_data
from src.tronsform import transform_data_coin
from src.load import load_crypto
import logging


logging.basicConfig(
    filename='main.log',
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def main():
    try:
        data =fetch_crypto_data()
        if data:
            df = transform_data_coin(data)
            if not df.empty:
                load_crypto(df)
            
                logging.info("Done! Check your CSV and Log files.")
            else:
                    logging.warning("Transform stage resulted in an empty DataFrame.")
        else:
                logging.error("No data fetched from the source (Raw data is empty).")
    except Exception as e:
        logging.exception(f"Extraction failed: {e}")
 



if __name__ == "__main__":
    main()
