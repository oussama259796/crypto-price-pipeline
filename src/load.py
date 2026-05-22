import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def load_crypto(df):
    # نحدد اسم الملف
    file_path = Path("crypto_prices.csv")
    
    try:
        # التحقق مما إذا كان الملف موجوداً مسبقاً لنحدد هل نضيف Header أم لا
        file_exists = file_path.exists()
        
        # الكتابة إلى الملف
        df.to_csv(
            file_path,
            mode="a",
            header=not file_exists,
            index=False, # إضافة هذه لضمان عدم تكرار الـ Index في كل صفحة
            encoding="utf-8"
        )

        logger.info(f"✅ تم حفظ {len(df)} سجلات في: {file_path.absolute()}")
        
    except Exception as e:
        logger.error(f"❌ خطأ أثناء الحفظ: {e}")