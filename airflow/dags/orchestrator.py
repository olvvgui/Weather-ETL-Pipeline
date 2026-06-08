from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


def safe_main_callable():
    from api_request.insert_data import main
    main()

default_args = {
    'desciption':'A DAG to orchestrate data',
    'start_date': datetime(2026, 6, 8),
   'catchup':False,
}

dag = DAG(
    dag_id = 'weather-api-request',
    default_args = default_args,
    schedule =timedelta(minutes=5)
 )

with dag:
    task1= PythonOperator(
        task_id='ingest_data_task',
        python_callable=safe_main_callable
    )