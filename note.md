Keep in mind that the 
    airflow tasks test 
command runs task instances locally, outputs their logs to stdout, and doesn’t track state in the database. This is a handy way to test individual task instances.


Similarly, 
    airflow dags test 
runs a single Dag run without registering any state in the database, which is useful for testing your entire Dag locally.


Conditional Execution
Use @task.run_if() or @task.skip_if() to control whether a task runs based on dynamic conditions at runtime — without altering your Dag structure.

@task.run_if(lambda ctx: ctx["task_instance"].task_id == "run")
@task.bash()
def echo():
    return "echo 'run'"