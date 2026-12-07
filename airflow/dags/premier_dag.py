from datetime import datetime

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

with DAG(
    dag_id="premier_dag",
    schedule=None,
    start_date=datetime(2026, 12, 7),
    catchup=False,
    tags=["velometeo"],
) as dag:
    collecter = BashOperator(task_id="collecter", bash_command="echo 'je collecte'")
    charger = BashOperator(task_id="charger", bash_command="echo 'je charge'")

    collecter >> charger