import logging
import os
import sys

import psycopg2
import psycopg2.extras
from psycopg2 import Error
from psycopg2.extras import execute_values


logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)
logger.propagate = False


DATABASE            = os.environ.get("POSGRESQL_DATABASE")
POSGRESQL_USER      = os.environ.get("POSGRESQL_USER")
POSGRESQL_PASSWORD  = os.environ.get("POSGRESQL_PASSWORD")
POSGRESQL_URL       = os.environ.get("POSGRESQL_URL")
POSGRESQL_PORT      = os.environ.get("POSGRESQL_PORT")


def sql_connection():
    connection = psycopg2.connect(user=POSGRESQL_USER, password=POSGRESQL_PASSWORD, host=POSGRESQL_URL, port=POSGRESQL_PORT, database=DATABASE)
    return connection


def update_insert_products(columns, values):
    conflict_columns = ['shop_id', 'shop_name']

    connection = sql_connection()
    if connection is None:
        return False

    insert_columns_str = ",".join(columns)
    update_set_str     = ", ".join(
        f"{col} = EXCLUDED.{col}"
        for col in columns
        if col not in conflict_columns
    )
    conflict_columns_str = ",".join(conflict_columns)

    # Construye la query: INSERT ... ON CONFLICT (...) DO UPDATE
    query = (
        f"INSERT INTO products ({insert_columns_str}) "
        f"VALUES %s "
        f"ON CONFLICT ({conflict_columns_str}) DO UPDATE SET {update_set_str}"
    )

    cursor = connection.cursor()
    try:
        execute_values(cursor, query, values)
        connection.commit()
        logger.info(f"{sys._getframe().f_code.co_name} de products - ejecutado correctamente")
        cursor.close()
        connection.close()
        return True
    except Error as err:
        logger.warning(f"Error en el {sys._getframe().f_code.co_name} de products -> err")
        cursor.close()
        connection.close()
        return False
