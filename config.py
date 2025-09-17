import os
from dotenv import load_dotenv

load_dotenv()  # load .env file if present

class Config:
    DB_USERNAME = os.getenv("DB_USERNAME", "DIFBANK")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "DIFBANK")
    DB_DSN = os.getenv(
        "DB_DSN",
        "(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST=172.16.26.78)(PORT=1521))(CONNECT_DATA=(SID=SIR20448)))"
    )
