# CS-499 Milestone Four
# Enhancement Three: Database Schema Improvements
# Developer: Justin Carlo Florida
# Purpose: Standardize field names in the enhanced animal collection.

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["aac"]
collection = db["animals_enhanced"]

field_mapping = {
    "Animal ID": "animal_id",
    "Animal Type": "animal_type",
    "Breed": "breed",
    "Sex upon Outcome": "sex_upon_outcome",
    "Age upon Outcome": "age_upon_outcome",
    "Name": "name",
    "Color": "color"
}

print("Starting database schema enhancement...")

before_count = collection.count_documents({})

# Only update documents with the original Animal ID field.
result = collection.update_many(
    {"Animal ID": {"$exists": True}},
    {"$rename": field_mapping}
)

after_count = collection.count_documents({})

print("Records modified:", result.modified_count)
print("Records before:", before_count)
print("Records after:", after_count)

sample = collection.find_one(
    {"animal_id": {"$exists": True}},
    {"_id": 0}
)

print("Updated sample record:", sample)

client.close()
