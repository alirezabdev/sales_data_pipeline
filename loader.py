import csv
import logging

def loader(total_revenue,best_selling_product,highest_revenue_product,
           highest_spending_customer,highest_order_count_day,product_groups,
           customer_groups,date_groups,product_units_sold,
           product_revenue,customer_revenue,customer_units_bought,
           daily_order_count,daily_units_sold,daily_revenue,customer_order_count):
    try:
        with open ("total_report.csv" , "w" , newline="" , encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["total_revenue"])
            writer.writerow([total_revenue])
            logging.info("total report loaded!")
            writer.writerow([])
            writer.writerow(["best_selling_product"])
            writer.writerows([best_selling_product,])
            logging.info("most_sold report loaded!")
            writer.writerow([])
            writer.writerow(["highest_revenue_product"])
            writer.writerows([highest_revenue_product,])
            logging.info("highest_revenue_product report loaded!")
            writer.writerow([])
            writer.writerow(["highest_spending_customer"])
            writer.writerows([highest_spending_customer,])
            logging.info("highest_spending_customer report loaded!")
            writer.writerow([])
            writer.writerow(["highest_order_count_day"])
            writer.writerows([highest_order_count_day,])
            logging.info("highest_order_count_day report loaded!")
    except OSError as e :
        logging.error(f"total_report file error : {e}")    
    try:
        with open("product_report.csv" , "w" , newline="" , encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["product_id","product_name","total_quantity_sold","total_revenue"])
            for product_id in product_groups:
                writer.writerow([product_id,product_groups[product_id][0]["product_name"],product_units_sold[product_id],product_revenue[product_id]])
            logging.info("product report loaded!")
    except OSError as e :
        logging.error(f"product_report file error : {e}")    
    try:    
        with open("customer_report.csv" , "w" , newline="" , encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["customer_id","customer_name","customer_order_count","total_quantity_bought","total_spent"])
            for customer_id in customer_groups:
                writer.writerow([customer_id,customer_groups[customer_id][0]["customer_name"],customer_order_count[customer_id],customer_units_bought[customer_id],customer_revenue[customer_id],])
            logging.info("customer report loaded!")
    except OSError as e :
        logging.error(f"customer_report file error : {e}")    
    try:    
        with open("daily_report.csv" , "w" , newline="" , encoding="utf-8") as file :
            writer = csv.writer(file)
            writer.writerow(["date","total_orders","total_quantity_sold","total_revenue"])
            for date in date_groups:
                writer.writerow([date,daily_order_count[date],daily_units_sold[date],daily_revenue[date]])
            logging.info("daily report loaded!")
    except OSError as e :
        logging.error(f"daily_report file error : {e}")