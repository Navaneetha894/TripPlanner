
import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": 'root',
    "database": "tripgenius_db"
}

conn = mysql.connector.connect(**DB_CONFIG)
print("MySQL connected successfully")
conn.close()
