from api_request import mock_fetch_data

import os
from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql

RAW_TABLE = "raw_weather_data"
SCHEMA = "dev"


def connect_to_db():
    print("Connecting to the POSTGRES database.")

    load_dotenv()

    db_name = os.getenv("POSTGRES_DB")
    db_user = os.getenv("POSTGRES_USER")
    db_password = os.getenv("POSTGRES_PASSWORD")

    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5000,
            dbname=db_name,
            user=db_user,
            password=db_password,
        )
        print("connected!!!")
        return conn
    except psycopg2.Error as e:
        print(f"An error occurred while connecting to the database: {e}")
        raise


def create_table(conn):

    print("Creating table if not exists")

    try:
        cursor = conn.cursor()
        cursor.execute(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA};")

        query = sql.SQL("""
                CREATE TABLE IF NOT EXISTS {table} (
                id SERIAL PRIMARY KEY,
                city TEXT,
                country TEXT,
                temperature FLOAT,
                time TIMESTAMP,
                weather_description TEXT,
                wind_speed FLOAT,   
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT
            );
        """).format(table=sql.Identifier(SCHEMA, RAW_TABLE))
        cursor.execute(query)

        conn.commit()
        print("Table created!!!")

    except psycopg2.Error as e:
        print(f"An error occurred while creating the table: {e}")
        raise


def insert_data(conn, data):
    print("Inserting data into the database")
    try:
        location = data["location"]
        weather = data["current"]
        cursor = conn.cursor()

        query = sql.SQL(
            """
                       INSERT INTO {table} (
                           city,
                           country,
                           temperature,
                           time,
                           weather_description,
                           wind_speed,
                           inserted_at,
                           utc_offset
                       ) VALUES (%s, %s, %s, %s, %s, %s, NOW(), %s)
                       """,
        ).format(table=sql.Identifier(SCHEMA, RAW_TABLE))

        cursor.execute(
            query,
            (
                location["name"],  # city
                location["country"],  # country
                weather["temperature"],  # temperature
                location["localtime"],  # time
                weather["weather_descriptions"][0],  # weather_description
                weather["wind_speed"],  # wind_speed
                location["utc_offset"],  # utc_offset
            ),
        )
        print("Data inserted!!!")
        conn.commit()

    except psycopg2.Error as e:
        print(f"An error occurred while inserting data: {e}")
        raise


def main():
    print ("OIIIII")
    try:
        conn = connect_to_db()
        data = mock_fetch_data()

        create_table(conn)
        insert_data(conn, data)
        
    except Exception as e:
        print(f"An error occurred: {e}")
        
    finally:
        if "conn" in locals():
            conn.close()
            print("Database connection closed.")


if __name__ == "__main__":
    main()