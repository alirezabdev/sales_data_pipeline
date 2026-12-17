import datetime
import logging

def cleaner(raw_list):
    cleaned_list = []
    seen_order_ids = set()
    errors = 0
    duplicate_records = 0
    for index , sale in enumerate(raw_list , start = 1) :
        try:
            sale["order_id"] = int(sale["order_id"])
            sale["order_date"] = datetime.datetime.strptime(sale["order_date"],"%Y-%m-%d")
            sale["customer_id"]= int(sale["customer_id"])
            sale["product_id"]= int(sale["product_id"])
            sale["quantity"]= int(sale["quantity"])
            sale["unit_price"]= float(sale["unit_price"])
            if (sale["unit_price"] <= 0 or 
                sale["quantity"] <= 0 or
                  sale["customer_id"] <= 0 
                  or sale["product_id"] <= 0 or
                  sale["order_id"] <= 0) :
                raise ValueError ("value error")
            if sale["order_id"] not in seen_order_ids:
                seen_order_ids.add(sale["order_id"])
                cleaned_list.append(sale)
            else:
                logging.warning(f"record {index} was duplicated")
                duplicate_records += 1
                continue
        except ValueError as e :
            logging.warning(f"{e} in record {index}")
            errors += 1
    logging.info(f"there is {errors} error in records")
    logging.info(f"there is {duplicate_records} duplicate records in records")
    return cleaned_list

def grouper(cleaned_list):
    product_groups = {}
    date_groups = {}
    customer_groups = {}
    order_groups = {}
    customers_list = []
    products_list = []
    orders_list = []
    order_items_list = []

    for sale in cleaned_list:
        product_id = sale["product_id"]
        if product_id not in product_groups :
            product_groups[product_id] = [sale]
        else:
            product_groups[product_id].append(sale)

    for sale in cleaned_list:
        date = sale["order_date"]
        if date not in date_groups : 
            date_groups[date] = [sale]
        else:
            date_groups[date].append(sale)

    for sale in cleaned_list:
        order = sale["order_id"]
        if order not in order_groups : 
            order_groups[order] = [sale]
        else:
            order_groups[order].append(sale)

    for sale in cleaned_list:
        customer_id = sale["customer_id"]
        if customer_id not in customer_groups :
            customer_groups[customer_id] = [sale]
        else:
            customer_groups[customer_id].append(sale)

    for customer_id in customer_groups:
        customer = (customer_id, customer_groups[customer_id][0]["customer_name"])
        customers_list.append(customer)
    
    for product_id in product_groups:
        product = (product_id, product_groups[product_id][0]["product_name"])
        products_list.append(product)
    
    for order_id in order_groups:
        order = (order_id,order_groups[order_id][0]["customer_id"],order_groups[order_id][0]["order_date"])
        orders_list.append(order)
    
    for order_id in order_groups:
        for i in range (len(order_groups[order_id])):
            order = (order_id, order_groups[order_id][i]["product_id"],
                  order_groups[order_id][i]["quantity"], order_groups[order_id][i]["unit_price"])
            order_items_list.append(order) 


    return (product_groups, date_groups, customer_groups,
    order_groups, customers_list, products_list, orders_list, order_items_list) 
