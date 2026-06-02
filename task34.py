## pandas: merge, join, concat. Combine 3 dataframes different ways. Understand left/right/inner/outer joins in pandas
import numpy as np
import pandas as pd
customers = pd.DataFrame({
    'customer_id': [1, 2, 3, 4],
    'name':        ['Alice', 'Bob', 'Carol', 'Dave'],
    'city':        ['Lagos', 'Abuja', 'Kano', 'Lagos']
})
orders = pd.DataFrame({
    'order_id':    [101, 102, 103, 104],
    'customer_id': [1,   2,   1,   99],
    'product':     ['Laptop', 'Mouse', 'Keyboard', 'Monitor'],
    'amount':      [999.99, 25.50, 45.00, 300.00]
})
loyalty = pd.DataFrame({
    'customer_id': [1, 2, 3],
    'tier':        ['Gold', 'Silver', 'Bronze'],
    'points':      [1500, 800, 200]
})
inner = pd.merge(customers, orders, on='customer_id', how='inner')
left = pd.merge(customers, orders, on='customer_id', how='left')
right = pd.merge(customers, orders, on='customer_id', how='right')
outer = pd.merge(customers, orders, on='customer_id', how='outer')

print("INNER", inner)
print("LEFT", left)
print("RIGHT", right)
print("OUTER", outer)
 
customers_idd = customers.set_index('customer_id')
loyalty_idd = loyalty.set_index('customer_id')
joined_left = customers_idd.join(loyalty_idd, how='left')
joined_inner = customers_idd.join(loyalty_idd, how='inner')

print("JOIN LEFT", joined_left)
print("JOIN INNER", joined_inner)

new_customers = pd.DataFrame({
    'customer_id': [5, 6],
    'name':        ['Eve', 'Frank'],
    'city':        ['Port Harcourt', 'Ibadan']
})
all_customers = pd.concat([customers[['customer_id', 'name', 'city']], new_customers], ignore_index=True)
print("CONCAT rows", all_customers)
extra_info = pd.DataFrame({'newsletter': [True, False, True, True]})
customers_wide = pd.concat([customers[['customer_id','name','city']], extra_info], axis=1)
print(" CONCAT columns", customers_wide)

