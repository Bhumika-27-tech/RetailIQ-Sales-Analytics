import random, csv
from datetime import date,timedelta
from pathlib import Path
r=random.Random(42)
products=[('Electronics','Headphones',1500,950),('Electronics','Keyboard',2200,1400),('Home','Lamp',900,550),('Home','Chair',3500,2400),('Clothing','T-shirt',700,350),('Clothing','Jacket',2400,1500)]
with Path(__file__).with_name('sales.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['order_id','date','region','category','product','quantity','revenue','profit'])
 for i in range(2000):
  c,p,price,cost=r.choice(products);q=r.randint(1,5);rev=round(price*q*(1-r.choice([0,.05,.1,.2])),2)
  w.writerow([i+1,date(2025,1,1)+timedelta(days=r.randrange(365)),r.choice(['North','South','East','West']),c,p,q,rev,round(rev-cost*q,2)])
