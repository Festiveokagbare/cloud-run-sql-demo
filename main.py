import os
from flask import Flask, jsonify
from google.cloud.sql.connector import Connector
import sqlalchemy
from sqlalchemy import text

app = Flask(__name__)

def get_engine():
    connector = Connector()

    def getconn():
        conn = connector.connect(
            os.environ["INSTANCE_CONNECTION_NAME"],
            "pg8000",
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASS"],
            db=os.environ["DB_NAME"],
        )
        return conn

    engine = sqlalchemy.create_engine(
        "postgresql+pg8000://",
        creator=getconn,
    )
    return engine

# Create engine globally
engine = get_engine()

# Ensure table exists
with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS visitors (
      id SERIAL PRIMARY KEY,
      visited_at TIMESTAMP WITH TIME ZONE DEFAULT now()
    );
    """))
    conn.commit()

@app.route("/")
def index():
    with engine.connect() as conn:
        conn.execute(text("INSERT INTO visitors DEFAULT VALUES;"))
        result = conn.execute(text("SELECT COUNT(*) FROM visitors;"))
        count = result.scalar()
    return jsonify({"visitors": int(count)})

@app.route("/dbtest")
def dbtest():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT NOW();"))
            db_time = result.scalar()
        return jsonify({"status": "success", "db_time": str(db_time)})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
