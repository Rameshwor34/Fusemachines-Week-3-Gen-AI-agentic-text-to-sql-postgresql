def generate_sql(d):
    select_clause = f"SELECT {', '.join(d['columns'])}"
    from_clause = f"FROM {d['tables'][0]}"

    join_clause = ""
    for j in d.get("joins", []):
        join_clause += f" JOIN {j['table']} ON {j['on']}"

    where_clause = ""
    if d.get("filters"):
        where_clause = " WHERE " + " AND ".join(d["filters"])

    return f"{select_clause} {from_clause}{join_clause}{where_clause};"
