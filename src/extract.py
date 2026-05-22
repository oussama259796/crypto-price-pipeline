import requests
import os
import logging
import time
from dotenv import load_dotenv
from datetime import datetime, timezone
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# تحميل المتغيرات البيئية
load_dotenv()

# إعداد الـ Logger
logger = logging.getLogger(__name__)

MAX_TIMEOUT_RETRIES = 3

def fetch_crypto_data(vs_currency = "usd", per_page=100, max_pages=None):
    """
    محرك استخراج بيانات العملات الرقمية مع نظام إدارة اتصالات ذكي.
    """
    url = os.getenv("API_URL")
    if not url:
        raise ValueError("لا يوجد متغير API_URL في ملف .env")
    
    # إعداد استراتيجية إعادة المحاولة (Retry Strategy)
    retry_strategy = Retry(
                total=5,
                backoff_factor=1,
                status_forcelist=[500, 502, 503, 504],
                allowed_methods=["GET"],
                respect_retry_after_header=True
            )
    adapter = HTTPAdapter(max_retries=retry_strategy)

    with requests.Session()as session:
        session.mount("https://", adapter)
        session.mount("http://", adapter)
    
        page = 1
        timeout_retries = 0

        while True:
            if isinstance(max_pages, int) and page > max_pages :
                logger.info(f"تم الوصول إلى الحد الأقصى للصفحات: {max_pages}")
                return
            
            params = {
                    "vs_currency": vs_currency,
                    "order": "market_cap_desc",
                    "per_page": per_page,
                    "page": page,
                }
            
            try:
                logger.info(f"جاري سحب الصفحة {page}...")
                start_time = time.time()

                response = session.get(url, params=params, timeout=(1, 10))
                duration = round(time.time() - start_time, 2)

                # التعامل اليدوي مع 429 لتعزيز المراقبة
                if response.status_code == 429:
                    wait = int(response.headers.get("Retry-After", 30))
                    logger.warning(f"تجاوز الحد (429). انتظار {wait} ثانية...")
                    time.sleep(wait)
                    continue

                response.raise_for_status()
                data = response.json()

                if not data:
                    logger.info(f"لا توجد بيانات في الصفحة {page}. نهاية الاستخراج.")
                    return

                timeout_retries = 0
                logger.info(f"الصفحة {page} | عدد العناصر: {len(data)} | الوقت: {duration}s")

                yield {
                    "page": page,
                    "fetched_at": datetime.now(timezone.utc).isoformat(),
                    "raw_count": len(data),
                    "data" : data
                }

                page += 1
                time.sleep(1)

            except requests.Timeout as e :
                timeout_retries += 1
                if timeout_retries >= MAX_TIMEOUT_RETRIES :
                    logger.error(f"تجاوز الحد الأقصى لمحاولات Timeout في الصفحة {page}. إيقاف الاستخراج.")
                    return
                
                logger.warning(f"Timeout في الصفحة {page}. محاولة {timeout_retries}/{MAX_TIMEOUT_RETRIES}...")
                time.sleep(3)

            except requests.HTTPError as e:
                logger.error(f"خطأ HTTP قطعي في الصفحة {page}: {e}")
                raise

            except requests.RequestException as e:
                logger.error(f"خطأ في الطلب في الصفحة {page}: {e}")
                raise

            except Exception as e:
                logger.error(f"خطأ غير متوقع في الصفحة {page}: {e}")
                raise

if __name__ == "__main__":
    fetch_crypto_data()