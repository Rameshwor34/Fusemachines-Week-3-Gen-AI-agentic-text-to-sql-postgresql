from sql_generator import generate_sql
from validator import validate_sql
from executor import execute

def run(question, decomposition):

    sql = generate_sql(decomposition)

    valid, msg = validate_sql(sql)
    if not valid:
        return {
            "question": question,
            "sql": sql,
            "result": None,
            "status": f"validation_failed: {msg}"
        }

    result, status, error = execute(sql)

    if status == "error":
        fixed_sql = sql.replace("*", "")
        result, status, error = execute(fixed_sql)
        sql = fixed_sql

    return {
        "question": question,
        "sql": sql,
        "result": result,
        "status": status
    }
