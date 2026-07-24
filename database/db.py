import psycopg2
from config.settings import DATABASE


def connect_db():
    try:
        connection = psycopg2.connect(
            host=DATABASE["host"],
            port=DATABASE["port"],
            database=DATABASE["database"],
            user=DATABASE["user"],
            password=DATABASE["password"]
        )

        print("✅ Connected to PostgreSQL Successfully!")
        return connection

    except Exception as e:
        print("❌ Database Connection Failed!")
        print(e)
        return None