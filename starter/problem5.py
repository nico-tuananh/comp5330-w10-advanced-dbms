"""Problem 5: query and update a MongoDB marketplace document."""
import os
from pymongo import MongoClient


def seed(collection):
    collection.replace_one({'_id': 'tea'}, {'_id': 'tea', 'shop': 'May', 'province': 'Ha Noi', 'product': {'name': 'Tea', 'stock': 2}}, upsert=True)
    collection.replace_one({'_id': 'coffee'}, {'_id': 'coffee', 'shop': 'May', 'province': 'Hue', 'product': {'name': 'Coffee', 'stock': 0}}, upsert=True)


def available_products(collection, province):
    raise NotImplementedError("Complete this function using the handout")


def reserve_one(collection, product_id):
    raise NotImplementedError("Complete this function using the handout")


if __name__ == '__main__':
    with MongoClient(os.environ.get('MONGO_URI', 'mongodb://localhost:27017/'), serverSelectionTimeoutMS=5000) as client:
        collection = client.comp5330_lab.products
        seed(collection)
        print('Available in Ha Noi:', available_products(collection, 'Ha Noi'))
        print('Reservations:', [reserve_one(collection, 'tea') for _ in range(3)])
        print('Remaining stock:', collection.find_one({'_id': 'tea'})['product']['stock'])
