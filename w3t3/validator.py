def validate_sql(sql):
    forbidden = ["DELETE", "DROP", "UPDATE", "INSERT", "ALTER"]

    for f in forbidden:
        if f in sql.upper():
            return False, "Dangerous query blocked"

    if not sql.strip().upper().startswith("SELECT"):
        return False, "Only SELECT allowed"

    return True, "OK"
