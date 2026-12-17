import math
import transform
import extract
import logging 

def income_reporter(product_groups,customer_groups,date_groups):
    total_revenue = 0
    product_revenue = {}
    customer_revenue = {}
    daily_revenue = {}
    product_units_sold ={}
    customer_unit_bought = {}
    customer_order_count = {}
    for group in product_groups:
        product_revenue[group] = 0
        product_units_sold[group] = 0
        for index in range (len(product_groups[group])) :
            each = product_groups[group][index]["quantity"] * product_groups[group][index]["unit_price"]
            product_revenue[group] += each
            product_units_sold[group] += product_groups[group][index]["quantity"]
        total_revenue += product_revenue[group]
    for group in customer_groups:
            customer_revenue[group] = 0
            customer_unit_bought[group] = 0
            customer_order_count[group]= len(customer_groups[group])
            for index in range (len(customer_groups[group])) :
                each = customer_groups[group][index]["quantity"] * customer_groups[group][index]["unit_price"]
                customer_revenue[group] += each
                customer_unit_bought[group] += customer_groups[group][index]["quantity"]

    for group in date_groups:
            daily_revenue[group] = 0
            for index in range (len(date_groups[group])) :
                each = date_groups[group][index]["quantity"] * date_groups[group][index]["unit_price"]
                daily_revenue[group] += each
    return (total_revenue , product_revenue ,product_units_sold,
             daily_revenue , customer_revenue , customer_unit_bought ,customer_order_count)

def mosts_finder(income_group):
    most = (-math.inf)
    incomes = []
    for income in income_group:
        if income_group[income] > most :
            most = income_group[income]
    for income in income_group :
        if most == income_group[income]:
            incomes.append(income)
    return incomes

def per_day_order(date_groups):
    daily_unit_sold = {}
    daily_order_count = {}
    for date in date_groups:
        sold = 0
        ordered = len(date_groups[date])
        for index in range (len(date_groups[date])):
             sold += date_groups[date][index]["quantity"]
        daily_unit_sold[date] = sold
        daily_order_count[date] = ordered
    return daily_unit_sold , daily_order_count