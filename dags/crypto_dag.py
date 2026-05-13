from pendulum import datetime
from airflow.decorators import dag , task
from project.extract import   fatche
from project.tronsform import tronsform
from project.load import load_crypto



@dag(
    dag_id ="crypto-dag",
    start_date =datetime(2026, 5, 1),
    schedule ="@hourly",
    catchup =False,
    tags = ["engineering", "crypto"]
)

def crypto_pipeline():

    @task
    def extract():
        return fatche()
    
    @task
    def crypto_tronsform(data):
        return tronsform(data)
    
    @task
    def load(ruslta):
        return load_crypto(ruslta)
    

    data = extract()
    ruslta =  crypto_tronsform(data)
    load(ruslta)

pipeline = crypto_pipeline()