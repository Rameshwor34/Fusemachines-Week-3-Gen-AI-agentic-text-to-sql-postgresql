from sql_generator import generate_sql
from validator import validate_sql
from executor import execute
import time

def summarize(result):
    if isinstance(result, list):
        return f"Found {len(result)} records."
    return "Query executed successfully."


def agent(question, decomposition):

    logs = {
        "question": question,
        "decomposition": decomposition
    }

    max_retries = 3
    attempt = 0

    while attempt < max_retries:

        # STEP 1: THINK
        sql = generate_sql(question, decomposition)
        logs["sql"] = sql

        # STEP 2: VALIDATE
        valid, msg = validate_sql(sql)
        if not valid:
            return {"status": "failed", "error": msg}

        # STEP 3: EXECUTE
        start = time.time()
        result, status, error = execute(sql)
        end = time.time()

        logs["execution_time"] = end - start

        # SUCCESS
        if status == "success":
            return {
                "sql": sql,
                "result": result,
                "summary": summarize(result),
                "status": "success",
                "logs": logs
            }

        # STEP 4: ERROR → RETRY
        logs["error"] = error
        attempt += 1

    return {
        "sql": sql,
        "result": None,
        "summary": "Failed after 3 retries",
        "status": "failed",
        "logs": logs
    }
