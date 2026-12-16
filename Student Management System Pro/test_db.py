import mysql.connector

print("Connector imported", flush=True)

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="12348",
        connection_timeout=5
    )

    print("PYTHON CONNECTED!", flush=True)
    connection.close()

except Exception as error:
    print("ERROR:", error, flush=True)