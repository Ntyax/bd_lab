from flask import current_app, g

try:
    import pymysql
    from pymysql.constants import CLIENT
    from pymysql.cursors import DictCursor

    INTEGRITY_ERRORS = (pymysql.err.IntegrityError,)
except ImportError:  
    pymysql = None
    INTEGRITY_ERRORS = ()


class DatabaseIntegrityError(Exception):
    """Порушення обмежень бд"""


def _connect(cfg):
    return pymysql.connect(
        host=cfg["host"],
        port=cfg["port"],
        user=cfg["user"],
        password=cfg["password"],
        database=cfg["name"],
        charset="utf8mb4",
        cursorclass=DictCursor,
        client_flag=CLIENT.FOUND_ROWS,
    )


def get_connection():
    if "db" not in g:
        factory = current_app.config.get("DB_CONNECTION_FACTORY")
        g.db = factory() if factory else _connect(current_app.config["DB"])
    return g.db


def close_connection(_exc=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def query_all(sql, params=()):
    with get_connection().cursor() as cur:
        cur.execute(sql, params)
        return list(cur.fetchall())


def query_one(sql, params=()):
    rows = query_all(sql, params)
    return rows[0] if rows else None


def execute(sql, params=()):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            result = (cur.lastrowid, cur.rowcount)
        conn.commit()
        return result
    except INTEGRITY_ERRORS as exc:
        conn.rollback()
        raise DatabaseIntegrityError(str(exc)) from exc
