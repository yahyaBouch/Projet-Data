from datetime import datetime, timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

PROJET = "/opt/airflow/projet"

with DAG(
    dag_id="velometeo_pipeline",
    schedule="*/15 * * * *",
    start_date=datetime(2026, 12, 7),
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
    tags=["velometeo"],
) as dag:
    collecter = BashOperator(
        task_id="collecter",
        bash_command=f"cd {PROJET} && python collecter.py",
    )


    verifier = BashOperator(
        task_id="verifier",
        bash_command=f"cd {PROJET} && python verifier.py",
    ) 
    charger = BashOperator(
        task_id="charger",
        bash_command=f"cd {PROJET} && DB_HOST=host.docker.internal python charger.py",
    )

    collecter >> verifier >> charger
