import csv
import os
import logging

def load_crypto(data):
    # حدد المسار الكامل داخل الحاوية المرتبط بمجلد جهازك
    # نفترض أنك ربطت مجلد المشروع بـ /opt/airflow/project
    file_path = "/opt/airflow/data/crypto_prices.csv" 
    
    try:
        # التأكد من وجود المجلد (هندسة وقائية)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        file_exists = os.path.isfile(file_path)
        
        with open(file_path, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            
            # إضافة Header إذا كان الملف جديداً (Data Quality)
            if not file_exists:
                writer.writerow(["name", "price", "market_cap", "volume", "timestamp"])
            
            for coin in data:
                writer.writerow([
                    coin["name"],
                    coin["price"],
                    coin["market_cap"],
                    coin["volume"],
                    coin["timestamp"]
                ])
        
        logging.info(f"✅ تم حفظ {len(data)} سجلات في: {file_path}")
        
    except Exception as e:
        logging.error(f"❌ خطأ أثناء الحفظ: {e}")