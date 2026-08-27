import pymysql

def connect():

    con = pymysql.connect(
        host="localhost",
        user="root",
        password="system",
        database="college_canteen"
    )

    return con