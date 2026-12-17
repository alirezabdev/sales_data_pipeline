import csv
import logging

def reader(file_name):
    raw_list = []
    try:
        with open (file_name , "r" , encoding="utf-8") as file :
            file_reader = csv.reader(file)
            header = next(file_reader,None)
            if header is None:
                logging.error("input file is completely empty")
                return None
            for row in file_reader :
                sale = {}
                sale["order_id"] = row[0]
                sale["order_date"] = row[1]
                sale["customer_id"]= row[2]
                sale["customer_name"]= row[3]
                sale["product_id"]= row[4]
                sale["product_name"]= row[5]
                sale["quantity"]= row[6]
                sale["unit_price"]= row[7]
                raw_list.append(sale)
            if not raw_list :
                logging.error("input file containes only header")
                return None
        return raw_list
    except FileNotFoundError as E :
        logging.error(f"{E}")
        return None