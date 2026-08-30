from database import get_connection

def execute(sql):
    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(sql)
        rows = cur.fetchall()
        conn.commit()
        return rows, "success", None

    except Exception as e:
        conn.rollback()
        return None, "error", str(e)

    finally:
        cur.close()
        conn.close()
        