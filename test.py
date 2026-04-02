from fastapi import FastAPI
from database import collection
from pydantic import BaseModel
import requests

class Product(BaseModel):
    ProductID: int
    Name: str
    UnitPrice: float
    StockQuantity: int
    Description: str

app = FastAPI()

#shows all products
@app.get("/getAll")
def get_all():
    products = list(collection.find({}, {"_id": 0}))
    return products

#gets a single product by ID
from fastapi import HTTPException

@app.get("/getSingleProduct/{product_id}")
def get_single_product(product_id: int):
    product = collection.find_one({"ProductID": product_id}, {"_id": 0})
    return product

#adds a new product to the database
@app.post("/addNew")
def add_new(product: Product):
    collection.insert_one(product.dict())
    return {"message": "added Boom"}

#gets rid of a product by ID
from fastapi import HTTPException

@app.delete("/deleteOne/{product_id}")
def delete_one(product_id: int):
    result = collection.delete_one({"ProductID :": product_id})
    return {"message": "product was Doomed"}

#gets product that starts with a letter
@app.get("/startsWith/{letter}")
def starts_with(letter: str):
    products = list(collection.find({"Name": {"$regex": f"^{letter}", "$options": "i"}}, {"_id": 0}))
    return products

#gets products in a range of 10 by the starting ID and ending ID
@app.get("/paginate")
def paginate(start_id: int, end_id: int):
    products = list(collection.find({"ProductID": {"$gte": start_id, "$lt": end_id}}, {"_id": 0}).limit(10))
    return products

#converts the price from a productID from USD to EUR using an API to do the converstion
@app.get("/convert/{product_id}")
def convert(product_id: int):
    product = collection.find_one({"ProductID": product_id})
    
    response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
    data = response.json()
    
    eur_rate = data["rates"]["EUR"]
    converted_price = product["UnitPrice"] * eur_rate
    
    return {"ProductID": product_id, "Price_EUR": round(converted_price, 2)}

