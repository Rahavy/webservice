import csv
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['inventory']
collection = db['products']

with open('products.csv', 'r') as file:
    reader = csv.DictReader(file)
    data = list(reader)
    
for item in data:
    item['ProductID'] = int(item['ProductID'])
    item['UnitPrice'] = float(item['UnitPrice'])
    item['StockQuantity'] = int(item['StockQuantity'])
    
collection.insert_many(data)
print("Data inserted successfully!")