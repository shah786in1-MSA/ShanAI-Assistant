from database.db import connect_db

def main():
    connection = connect_db()

    if connection:
        print("✅ Database is Ready!")
        connection.close()
        print("🔒 Connection Closed Successfully!")

if __name__ == "__main__":
    main()