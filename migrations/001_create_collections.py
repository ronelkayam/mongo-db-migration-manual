from pymongo.errors import CollectionInvalid

from config.mongo_config import get_db

def run():
    db = get_db()
    # יצירת collections
    db.create_collection("users")
    db.create_collection("products")
    print("Collections created: users, products")

# #op1 to fix
# def run():
#     db = get_db()
#     try:
#         db.create_collection('users')
#         print("Collection users created successfully")
#     except CollectionInvalid:
#         print("Collection users already exists")
#
#     try:
#         db.create_collection('products')
#         print("Collection products created successfully")
#     except CollectionInvalid:
#         print("Collection products already exists")
#
#     print("Collections ensured: users, products")
#
# def run():
#     db = get_db()
#
#     existing_collections = db.list_collection_names()
#     if "users" not in existing_collections:
#         db.create_collection("users")
#         print("Created users collection")
#     else:
#         print("Users collection already exists")
#
#     if "products" not in existing_collections:
#         db.create_collection("products")
#         print("Created products collection")
#     else:
#         print("Products collection already exists")
#
#
#     print("Collections ensured: users, products")