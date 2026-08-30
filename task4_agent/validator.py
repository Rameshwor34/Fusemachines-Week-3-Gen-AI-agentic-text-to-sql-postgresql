def validate_sql(sql):
    sql_upper = sql.upper()

    forbidden = ["DELETE", "DROP", "UPDATE", "INSERT"]

    for word in forbidden:
        if word in sql_upper:
            return False, f"Blocked dangerous query: {word}"

    if not sql_upper.strip().startswith("SELECT"):
        return False, "Only SELECT queries allowed"

    return True, "Valid SQL"

