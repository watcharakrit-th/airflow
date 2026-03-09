import datetime
import pendulum
import os

import requests
from airflow.sdk import dag, task
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


@dag(
    dag_id="select_employees",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    dagrun_timeout=datetime.timedelta(minutes=60),
)
def SelectEmployees():
    select_employees_table = SQLExecuteQueryOperator(
        task_id="select_employees_table",
        conn_id="tutorial_pg_conn",
        sql="""
            SELECT * FROM employees;
            """,
    )



    select_employees_table


dag = SelectEmployees()