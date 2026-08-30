def generate_sql(question, decomposition):
    q = question.lower()
    table = decomposition["tables"][0]

    if "list" in q or "show" in q or "get" in q:
        return f"SELECT * FROM {table};"

    if "count" in q:
        return f"SELECT COUNT(*) FROM {table};"

    if "total" in q:
        return f"SELECT COUNT(*) FROM {table};"

    if "average" in q:
        return f"SELECT AVG(*) FROM {table};"

    if "max" in q:
        return f"SELECT MAX(*) FROM {table};"

    if "min" in q:
        return f"SELECT MIN(*) FROM {table};"

    return f"SELECT * FROM {table};"
