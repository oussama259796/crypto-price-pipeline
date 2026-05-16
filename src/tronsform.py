from datetime import datetime
import pandas as pd
import logging
import json

logging.basicConfig(
    filename="transform_crypto_data.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def transform_data_coin(data):
    try:
        if isinstance(data, str):
            data_json = json.loads(data)
        elif isinstance(data, (list, dict)):
            data_json = data
        else:
            logging.error("Invalid data, unable to be processed")
            return pd.DataFrame()

        result = []
        coins = data_json if isinstance(data_json, list) else [data_json]

        for coin in coins:
            if not isinstance(coin, dict):
                continue

            result_info = {
                "name": coin.get("name"),
                "price": coin.get("current_price"),
                "high_24h": coin.get("high_24h"),
                "low_24h": coin.get("low_24h"),
                "market_cap": coin.get("market_cap"),
                "volume": coin.get("total_volume"),
                "timestamp": datetime.now()
            }
            result.append(result_info)

        logging.info(f"تم تحويل {len(result)} بنجاح")
        return pd.DataFrame(result)

    except Exception as e:
        logging.exception(f"حصل خطأ أثناء التحويل: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
     transform_data_coin()
    