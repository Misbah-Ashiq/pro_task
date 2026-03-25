import os

def connect():
    db = os.getenv("DB_HOST")
    port = os.getenv("PORT")

    if not db:
        raise Exception("Database connection failed")

    if port != "8000":
        raise Exception(f"Wrong port: {port}")

    print("Server running on port 8000")

if __name__ == "__main__":
    connect()
