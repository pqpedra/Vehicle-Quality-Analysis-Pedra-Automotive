import pandas as pd
import random
import string
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

# Define models and markets
models = ['A01', 'B23', 'C45', 'D67']                       #
markets = ['BRA', 'AGT', 'PER', 'CHL']                      #
mis = 0                                                     #MIS = Months in Service - qty of month that the vehicle is with customer until repair happens                                               
rows = []                                                   #List to stack all collumns in .csv file
num_rows = 1000                                             #input number of rows desired to generate in dataset

def generate_vin(model):                                    # VIN is 17 chars: model (3 chars) + 14 random alphanumeric uppercase chars
    chars = string.ascii_uppercase + string.digits
    random_part = ''.join(random.choices(chars, k=14))
    return model + random_part

def random_date(start, end):                                # Generate a random datetime between start and end date defined by user
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)

def mis_range(mis):
    if mis <= 0:
        return "0MIS"
    elif mis <= 3:
        return "3MIS"
    elif mis <= 12:
        return "12MIS"
    elif mis <= 24:
        return "24MIS"
    elif mis <= 36:
        return "36MIS"
    elif mis <= 48:
        return "48MIS"
    else:
        return "+48MIS"

start_date = datetime.strptime("2018-04-17", "%Y-%m-%d")
end_date = datetime.strptime("2024-12-31", "%Y-%m-%d")

for i in range(num_rows):
    model = random.choice(models)                           #generate Model randomly inside string of possible choices
    market = random.choice(markets)                         #generate Market randomly inside string of possible choices
    vin = generate_vin(model)                               #calls for generate_vin function to add Model + 14 chars and compose 17 chars VIN

    offline_date_dt = random_date(start_date, end_date)
    retail_date_dt = timedelta(days=5) + random_date(offline_date_dt, end_date)
    repair_date_dt = random_date(offline_date_dt, end_date)
    
    offline_date = offline_date_dt.strftime("%Y-%m-%d")
    retail_date = retail_date_dt.strftime("%Y-%m-%d")
    repair_date = repair_date_dt.strftime("%Y-%m-%d")

    if repair_date_dt < retail_date_dt:
        mis = 0
    else:
        diff = relativedelta(repair_date_dt, retail_date_dt)
        mis = round(diff.years * 12 + diff.months + diff.days / 30, 2)
        mis_range_inf = mis_range(mis)
        
    rows.append([model, market, vin, offline_date, retail_date, repair_date, mis, mis_range_inf])

df = pd.DataFrame(rows, columns=['MODEL', 'MARKET', 'VIN', 'OFFLINE_DATE', 'RETAIL_DATE', 'REPAIR_DATE', 'MIS', 'MIS_RANGE'])
file_path = 'vehicle_quality_dataset.csv'
df.to_csv(file_path, index=False)
file_path