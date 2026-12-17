import mysql.connector
import logging

def database_connector():
    try:
        connection = mysql.connector.connect(
            host = "localhost",
            user="root",
            password="",
            database="store_db"
        )
        logging.info("database connected successfully")
        return connection
    except mysql.connector.Error as e :
        logging.error(f"database error : {e}")
        return None

def get_customer(connection):
    if connection is not None :
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM customers")
            result = cursor.fetchall()
            logging.info("customer got successfully")
            return result
        except mysql.connector.Error as e :
            logging.error(f"query error : {e}")
            return None
        finally:
            if cursor is not None :
                cursor.close()
    else:
        return None

def connection_closer(connection):
    if connection is not None :
        try:
            connection.close()
            logging.info("database connection closed")
        except mysql.connector.Error as e :
            logging.info(f"connection error : {e}")
    else:
        return None


def insert_customers(connection,customers_list):
    if connection is not None :
        cursor = None
        try:
            cursor = connection.cursor()
            values_list = customers_list
            query = "INSERT IGNORE INTO customers(customer_id ,customer_name) VALUES(%s,%s)"
            cursor.executemany(query , values_list)
            connection.commit()
            logging.info("customer insert successfully done")
            return True
        except mysql.connector.Error as e :
            logging.error(f"query error : {e}")
            connection.rollback()
            return None
        finally:
            if cursor is not None :
                cursor.close()
    else:
        return None



def insert_products(connection,products_list):
    if connection is not None :
        cursor = None
        try:
            cursor = connection.cursor()
            values_list = products_list
            query = "INSERT IGNORE INTO products(product_id ,product_name) VALUES(%s,%s)"
            cursor.executemany(query , values_list)
            connection.commit()
            logging.info("product insert successfully done")
            return True
        except mysql.connector.Error as e :
            logging.error(f"query error : {e}")
            connection.rollback()
            return None
        finally:
            if cursor is not None :
                cursor.close()
    else:
        return None



def insert_orders(connection,orders_list):
    if connection is not None :
        cursor = None
        try:
            cursor = connection.cursor()
            query = "INSERT IGNORE INTO orders (order_id, customer_id, order_date) VALUES(%s,%s,%s)"
            cursor.executemany(query , orders_list)
            connection.commit()
            logging.info("orders insert successfully done")
            return True
        except mysql.connector.Error as e :
            logging.error(f"query error : {e}")
            connection.rollback()
            return None
        finally:
            if cursor is not None :
                cursor.close()
    else:
        return None


def insert_order_items(connection,order_items_list):
    if connection is not None :
        cursor = None
        try:
            cursor = connection.cursor()
            query = "INSERT IGNORE INTO order_items (order_id, product_id, quantity, unit_price) VALUES(%s,%s,%s,%s)"
            cursor.executemany(query , order_items_list)
            connection.commit()
            logging.info("order items insert successfully done")
            return True
        except mysql.connector.Error as e :
            logging.error(f"query error : {e}")
            connection.rollback()
            return None
        finally:
            if cursor is not None :
                cursor.close()
    else:
        return None





if __name__ == "__main__":
    connection = database_connector()
    customers_list = [
        (506,"Nima"),
        (507,"Razie"),
        (508,"Sadegh"),
    ]
    insert = insert_customers(connection , customers_list)
    if insert :
        print("done")
    connection_closer(connection)