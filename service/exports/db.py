from psycopg_pool import ConnectionPool

from . import config

_pool = None


def pool():
    global _pool
    if _pool is None:
        _pool = ConnectionPool(config.DATABASE_URL, min_size=config.DB_POOL_SIZE, open=True)
        _pool.wait(timeout=30)
    return _pool


def close():
    if _pool is not None:
        _pool.close()
