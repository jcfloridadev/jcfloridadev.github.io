# -----------------------------------------------------------------------------
# CS-499 Computer Science Capstone
# Milestone Four: Enhancement Three - Databases
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
# Developer: Justin Carlo Florida
#
# added for CS-499 enhancement:
# Create a compound MongoDB index for animal rescue searches.
# Compare query execution before and after indexing.
# -----------------------------------------------------------------------------

from pymongo import MongoClient, ASCENDING

client = MongoClient("mongodb://localhost:27017")
collection = client["aac"]["animals_enhanced"]

# added for CS-499 enhancement:
# Use fields already tested during animal rescue searches.
query = {
    "animal_type": "Dog",
    "age_upon_outcome_in_weeks": {
        "$gte": 26,
        "$lte": 156
    }
}


def measure_query(label):
    # added for CS-499 enhancement:
    # Collect execution statistics directly from MongoDB.
    cursor = collection.find(query)
    stats = cursor.explain()["executionStats"]

    print(f"\n{label}")
    print("Documents returned:", stats["nReturned"])
    print("Documents examined:", stats["totalDocsExamined"])
    print("Index keys examined:", stats["totalKeysExamined"])
    print("Execution time (ms):", stats["executionTimeMillis"])


try:
    print("Starting CS-499 database indexing enhancement...")

    # added for CS-499 enhancement:
    # Measure performance before adding the new index.
    measure_query("BEFORE INDEX")

    # added for CS-499 enhancement:
    # Improve searches by animal type and numeric age.
    index_name = collection.create_index(
        [
            ("animal_type", ASCENDING),
            ("age_upon_outcome_in_weeks", ASCENDING)
        ],
        name="idx_rescue_type_age"
    )

    print("\nIndex created:", index_name)

    # added for CS-499 enhancement:
    # Measure the same query after adding the index.
    measure_query("AFTER INDEX")

    print("\nDatabase indexing test completed!")

finally:
    client.close()
