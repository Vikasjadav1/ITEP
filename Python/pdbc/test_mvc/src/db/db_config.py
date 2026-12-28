from mysql.connector import pooling
from dotenv import load_dotenv

import os

load_dotenv()

pool=pooling.MySQLConnectionPool(
    user=os.getenv("DB_USER"),
    password=os.getenv("PASSWORD"),
    database=os.getenv("DATABASE"),
    host=os.getenv("HOST"),
    pool_size=5
)