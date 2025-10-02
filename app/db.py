import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def conectar_bd():
    try:
        pool = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            user=os.getenv("DB_USER"),     # tu usuario de postgres
            password=os.getenv("PASSWORD"),  # cámbialo por tu contraseña real
            dbname=os.getenv("DB_NAME")    # nombre de la BD que creaste
        )
        print("Connection Successful 🎉")
        return pool
    except ValueError as e:
        print("Connection to database failure ❌: ", e.args)

conectar_bd()