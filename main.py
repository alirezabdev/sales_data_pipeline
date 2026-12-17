import logging
import extract
import loader
import transform
import reporter
import database

logging.basicConfig(
    level=logging.INFO,
    format=("%(asctime)s - %(levelname)s - %(message)s"),
    filename=("store.log"),
    filemode="a"
)
def main ():
    raw_list = extract.reader("sales_stress_test_fixed.csv")
    if raw_list is not None :

        cleaned_list = transform.cleaner(raw_list)
        if cleaned_list is None :
            return None

        (product_groups , date_groups , customer_groups, order_groups,
         customers_list, products_list, orders_list, order_items_list) = transform.grouper(cleaned_list)
                
        connection = database.database_connector()
        database.insert_customers(connection, customers_list)
        database.insert_products(connection, products_list)
        database.insert_orders(connection, orders_list)
        database.insert_order_items(connection, order_items_list)
        database.connection_closer(connection)


        (total_revenue, product_revenue ,product_units_sold , daily_revenue ,
        customer_revenue ,customer_units_bought,customer_order_count) = (
            reporter.income_reporter(product_groups , customer_groups , date_groups))

        daily_unit_sold , daily_order_count  = reporter.per_day_order(date_groups)

        highest_revenue_day = reporter.mosts_finder(daily_revenue)
        highest_order_count_day = reporter.mosts_finder(daily_order_count)
        highest_spending_customer = reporter.mosts_finder(customer_revenue)
        highest_revenue_product = reporter.mosts_finder(product_revenue)
        best_selling_product = reporter.mosts_finder(product_units_sold)

        loader.loader(total_revenue,best_selling_product,highest_revenue_product, highest_spending_customer,
                    highest_order_count_day,product_groups,customer_groups,date_groups,
                    product_units_sold,product_revenue,customer_revenue,
                    customer_units_bought,daily_order_count,daily_unit_sold,daily_revenue,customer_order_count)
    else:
        return None

if __name__=="__main__":
    main()
