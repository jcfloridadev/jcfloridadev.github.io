# -----------------------------------------------------------------------------
# CS-499 Computer Science Capstone
# Milestone Four: Enhancement Three - Databases
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
# Developer: Justin Carlo Florida
#
# added for CS-499 enhancement:
# Safely copy enhanced animal records to an authenticated MongoDB server.
# The original collection is not modified.
# -----------------------------------------------------------------------------

from getpass import getpass
from pymongo import MongoClient
from pymongo.errors import PyMongoError

SOURCE_URI = "mongodb://127.0.0.1:27017"
SECURE_URI = "mongodb://127.0.0.1:27018"
BATCH_SIZE = 1000


def migrate():
    # added for CS-499 enhancement:
    # Request the editor password without storing it in the source code.
    password = getpass("Enter cs499_editor password: ")

    source_client = MongoClient(
        SOURCE_URI,
        serverSelectionTimeoutMS=5000
    )

    secure_client = MongoClient(
        SECURE_URI,
        username="cs499_editor",
        password=password,
        authSource="aac",
        serverSelectionTimeoutMS=5000
    )

    try:
        source = source_client["aac"]["animals_enhanced"]
        destination = secure_client["aac"]["animals_enhanced"]

        # added for CS-499 enhancement:
        # Verify both connections before transferring data.
        source_client.admin.command("ping")
        secure_client["aac"].command("ping")

        source_count = source.count_documents({})
        destination_count = destination.count_documents({})

        print("Original records:", source_count)
        print("Secure records before:", destination_count)

        # added for CS-499 enhancement:
        # Prevent accidentally importing duplicate records.
        if destination_count != 0:
            print("Migration cancelled: destination is not empty.")
            return

        if source_count != 173775:
            print("Migration cancelled: unexpected source count.")
            return

        # added for CS-499 enhancement:
        # Transfer documents in small batches to limit memory usage.
        batch = []
        transferred = 0

        for document in source.find({}).batch_size(BATCH_SIZE):
            batch.append(document)

            if len(batch) >= BATCH_SIZE:
                destination.insert_many(batch)
                transferred += len(batch)
                batch.clear()
                print("Records copied:", transferred)

        if batch:
            destination.insert_many(batch)
            transferred += len(batch)

        final_count = destination.count_documents({})

        print("\nMigration complete!")
        print("Original records:", source_count)
        print("Secure records:", final_count)
        print("Counts match:", source_count == final_count)

    except PyMongoError as error:
        print("Database operation failed:", type(error).__name__)
        print("Check permissions, connections, and record counts.")

    finally:
        source_client.close()
        secure_client.close()


if __name__ == "__main__":
    migrate()
