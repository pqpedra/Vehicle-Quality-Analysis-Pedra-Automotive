import pandas as pd
import random
import string

# Define models and markets
models = ['A01', 'B23', 'C45', 'D67']
markets = ['BRA', 'AGT', 'PER', 'CHL']

def generate_vin(model):
    # VIN is 17 chars: model (3 chars) + 14 random alphanumeric uppercase chars
    chars = string.ascii_uppercase + string.digits
    random_part = ''.join(random.choices(chars, k=14))
    return model + random_part

rows = []
num_rows = 90000

for _ in range(num_rows):
    model = random.choice(models)
    market = random.choice(markets)
    vin = generate_vin(model)
    rows.append([model, market, vin])

df = pd.DataFrame(rows, columns=['MODEL', 'MARKET', 'VIN'])

# Save to CSV
df.to_csv('vehicle_quality_dataset_sample.csv', index=False)

print('Dataset generated with 90,000 rows and saved as vehicle_quality_dataset_sample.csv')