from src.extract import  fetch_crypto_data
from src.tronsform import transform_data_coin
from src.load import load_crypto
from src.utils.logger import setup_logging
import logging

setup_logging()

logger = logging.getLogger(__name__)

def main():
    try:
        logger.info("بدء تشغيل خط أنابيب البيانات (ETL Pipeline)...")
        
        # إنشاء الـ Generator
        crypto_stream = fetch_crypto_data()
        
        # مؤشر لمعرفة هل تم سحب بيانات أم لا
        data_found = False 
        
        # معالجة البيانات صفحة بصفحة (Streaming) داخل الحلقة
        for page_number, current_page in enumerate(crypto_stream, start=1):
            data_found = True
            logger.info(f"DEBUG: نوع البيانات المستلمة هو {type(current_page)} وطولها {len(current_page)}")

            logger.info(f"DEBUG: المفاتيح الموجودة في الصفحة هي: {list(current_page.keys())}")
            
            logger.info(f"--- جاري معالجة الصفحة رقم {page_number} ({len(current_page)} عملة) ---")
            
            # 1. Transform للصفحة الحالية فقط
            df = transform_data_coin(current_page)
            
            if not df.empty:
                # 2. Load للصفحة الحالية فقط
                load_crypto(df)
                logger.info(f"تم إدخال بيانات الصفحة {page_number} بنجاح إلى قاعدة البيانات/CSV.")
            else:
                logger.warning(f"مرحلة الـ Transform للصفحة {page_number} أعطت DataFrame فارغاً.")
                
        if not data_found:
            logger.error("لم يتم سحب أي بيانات من المصدر.")
        else:
            logger.info("تم الانتهاء من دورة البيانات بالكامل بنجاح!")

    except Exception as e:
        logger.exception(f"فشل ذريع في خط الأنابيب: {e}")

if __name__ == "__main__":
    main()
