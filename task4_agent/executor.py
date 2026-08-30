from database import get_connection

def execute(sql):

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(sql)
        rows = cur.fetchall()
        return rows, "success", None

    except Exception as e:
        return None, "error", str(e)

    finally:
        cur.close()
        conn.close()
        