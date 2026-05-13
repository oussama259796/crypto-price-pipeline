import requests
import logging
from datetime import datetime 



logging.basicConfig(filename="crypto_price.log",
                    level=logging.INFO, 
                    format="%(asctime)s - %(levelname)s - %(message)s"
                    )


url = "https://api.coingecko.com/api/v3/coins/markets"

Params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 5,
    "page": 1
}

def fatche():
    try:
        response = requests.get(url, params=Params)
        response.raise_for_status()
        data = response.json()
        logging.info(f"تم جلب {len(data)} عملة بنجاح")
        return data
    except Exception as e:
        logging.error(f"فشل جلب البيانات: {e}")
        return None
    

if __name__ == "__main__":
   fatche()