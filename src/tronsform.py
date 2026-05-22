from datetime import datetime
import pandas as pd
import logging
import json

logger = logging.getLogger(__name__)

def transform_data_coin(page_data):
    """
    تقوم بتحويل البيانات المستلمة من extract.py إلى DataFrame.
    تستخرج قائمة العملات وتدمج معها بيانات الصفحة (Metadata).
    """
    try:
        # 1. استخراج الـ Metadata والـ List
        metadata = {
            "page_number": page_data.get("page"),
            "fetched_at": page_data.get("fetched_at")
        }
        
        coins_list = page_data.get("data", [])
        
        if not coins_list:
            logger.warning("لم يتم العثور على بيانات عملات في هذه الصفحة.")
            return pd.DataFrame()

        result = []
        
        # 2. حلقة المعالجة
        for coin in coins_list:
            # ننشئ القاموس النهائي بدمج Metadata مع بيانات العملة
            row = {
                "name": coin.get("name"),
                "price": coin.get("current_price"),
                "high_24h": coin.get("high_24h"),
                "low_24h": coin.get("low_24h"),
                "market_cap": coin.get("market_cap"),
                "volume": coin.get("total_volume"),
                **metadata  # هذا السطر يضيف page_number و fetched_at لكل صف
            }
            result.append(row)

        # 3. بناء الـ DataFrame النهائي
        df = pd.DataFrame(result)
        
        # إعادة ترتيب الأعمدة لتكون منظمة (اختياري)
        
        logger.info(f"✅ تم تحويل {len(df)} عملة بنجاح من الصفحة {metadata.get('page_number')}")
        return df

    except Exception as e:
        logger.exception(f"❌ خطأ أثناء التحويل: {e}")
        return pd.DataFrame()
if __name__ == "__main__":
     transform_data_coin()
    