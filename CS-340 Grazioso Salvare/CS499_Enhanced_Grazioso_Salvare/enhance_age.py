# CS-499 Milestone Four
# Enhancement Three: Animal Age Conversion
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
# Developer: Justin Carlo Florida
# Purpose: Convert animal age text into numeric weeks.

import re
from pymongo import MongoClient, UpdateOne

client = MongoClient("mongodb://localhost:27017")
collection = client["aac"]["animals_enhanced"]


def convert_age_to_weeks(age):
    """Convert animal age strings into approximate weeks."""

    if not isinstance(age, str):
        return None

    match = re.fullmatch(
        r"\s*(\d+)\s+(day|week|month|year)s?\s*",
        age.lower()
    )

    if not match:
        return None

    number = int(match.group(1))
    unit = match.group(2)

    multipliers = {
        "day": 1 / 7,
        "week": 1,
        "month": 52 / 12,
        "year": 52,
    }

    return round(number * multipliers[unit], 2)


print("Starting animal age conversion...")

operations = []

for animal in collection.find(
    {"age_upon_outcome": {"$exists": True}},
    {"age_upon_outcome": 1}
):
    weeks = convert_age_to_weeks(
        animal.get("age_upon_outcome")
    )

    operations.append(
        UpdateOne(
            {"_id": animal["_id"]},
            {"$set": {"age_upon_outcome_in_weeks": weeks}}
        )
    )

    if len(operations) == 1000:
        collection.bulk_write(operations)
        operations.clear()

if operations:
    collection.bulk_write(operations)

print("Total records:", collection.count_documents({}))
print(
    "Records with numeric age:",
    collection.count_documents({
        "age_upon_outcome_in_weeks": {"$type": "number"}
    })
)
print(
    "Records without a valid age:",
    collection.count_documents({
        "age_upon_outcome_in_weeks": None
    })
)

client.close()
