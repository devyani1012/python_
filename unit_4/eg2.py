import numpy as np
products=np.array(["mouse","laptop","mobile","stand","headphones"])
sales=np.array([
    [100,150,120,130,160],
    [135,125,143,182,144],
    [123,122,164,145,182],
    ])
print(products)
total_sales=sales.sum(axis=0)
print(total_sales)

daily_average=sales.mean(axis=0)
print(daily_average)

print(products[np.argmax(total_sales)])