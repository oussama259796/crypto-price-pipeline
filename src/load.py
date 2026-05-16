
import os
import logging

def load_crypto(df):
    # حدد المسار الكامل داخل الحاوية المرتبط بمجلد جهازك
    # نفترض أنك ربطت مجلد المشروع بـ /opt/airflow/project
    file_path = "/opt/airflow/data/crypto_prices.csv" 
    
    try:
        # التأكد من وجود المجلد (هندسة وقائية)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        file_exists = os.path.isfile(file_path)
        
        df.to_csv(
                file_path,
                mode="a",
                header=not file_exists,
                encoding="utf-8"
            )

        logging.info(f"✅ تم حفظ {len(df)} سجلات في: {file_path}")
        
    except Exception as e:
        logging.error(f"❌ خطأ أثناء الحفظ: {e}")