import oracledb
from config import Config

pool = None

def init_pool():
    global pool
    if not pool:
        pool = oracledb.create_pool(
            user=Config.DB_USERNAME,
            password=Config.DB_PASSWORD,
            dsn=Config.DB_DSN,
            min=2,
            max=10,
            increment=1
        )

def get_connection():
    if not pool:
        init_pool()
    return pool.acquire()
