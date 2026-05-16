import requests
import logging
from datetime import datetime 
import json


logging.basicConfig(filename="crypto_price.log",
                    level=logging.INFO, 
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    encoding="utf-8"
                    )


url = "https://api.coingecko.com/api/v3/coins/markets"

Params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1
}

def fetch_crypto_data():
    try:
        response = requests.get(url, params=Params)
        response.raise_for_status()
        data = response.text
        logging.info(f"تم جلب {len(data)} عملة بنجاح")

        with open('crypto_data.json', "w", encoding='utf-8') as f:
            json.dump(data, f, indent=4 , ensure_ascii=False)

        return data
    
    except Exception as e:
        logging.error(f"فشل جلب البيانات: {e}")
        return None
    

if __name__ == "__main__":
    fetch_crypto_data()