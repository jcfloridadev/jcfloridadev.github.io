# -----------------------------------------------------------------------------
# CS-499 Computer Science Capstone
# Milestone Four - Enhancement Three: Databases
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
# Developer: Justin Carlo Florida
#
# added for CS-499 enhancement:
# Test CRUD operations, input validation, and database safety.
# Temporary test records are removed after testing.
# -----------------------------------------------------------------------------

from uuid import uuid4
from CRUD_Python_Module import AnimalShelter


def run_tests():
    # added for CS-499 enhancement:
    # Create a unique ID to prevent conflicts with actual animal records.
    test_id = "CS499_TEST_" + uuid4().hex
    query = {"animal_id": test_id}

    db = AnimalShelter()

    try:
        print("Starting CS-499 CRUD tests...")

        # added for CS-499 enhancement:
        # Test 1: Create a temporary animal record.
        test_animal = {
            "animal_id": test_id,
            "animal_type": "Dog",
            "name": "CS499 Test Animal",
            "breed": "Labrador Retriever",
            "sex_upon_outcome": "Neutered Male",
            "age_upon_outcome_in_weeks": 52
        }

        assert db.create(test_animal) is True
        print("PASS: Create operation")

        # added for CS-499 enhancement:
        # Test 2: Read the temporary animal record.
        records = db.read(query)
        assert len(records) == 1
        assert records[0]["name"] == "CS499 Test Animal"
        print("PASS: Read operation")

        # added for CS-499 enhancement:
        # Test 3: Update the temporary animal record.
        updated = db.update(
            query,
            {"name": "Updated CS499 Test Animal"}
        )

        assert updated == 1
        assert db.read(query)[0]["name"] == "Updated CS499 Test Animal"
        print("PASS: Update operation")

        # added for CS-499 enhancement:
        # Test 4: Reject invalid create data.
        assert db.create({}) is False
        assert db.create({"name": "Missing ID"}) is False
        print("PASS: Create validation")

        # added for CS-499 enhancement:
        # Test 5: Prevent unrestricted database updates.
        assert db.update({}, {"name": "Unsafe Update"}) == 0
        assert db.update(
            {"animal_type": "Dog"},
            {"name": "Unsafe Update"}
        ) == 0
        print("PASS: Unsafe updates rejected")

        # added for CS-499 enhancement:
        # Test 6: Prevent unrestricted database deletions.
        assert db.delete({}) == 0
        assert db.delete({"animal_type": "Dog"}) == 0
        print("PASS: Unsafe deletions rejected")

        # added for CS-499 enhancement:
        # Test 7: Reject invalid read input.
        assert db.read(None) == []
        assert db.read("invalid query") == []
        print("PASS: Read validation")

        # added for CS-499 enhancement:
        # Test 8: Delete only the temporary test record.
        deleted = db.delete(query)
        assert deleted == 1
        assert db.read(query) == []
        print("PASS: Delete operation")

        print("\nALL CRUD TESTS PASSED!")

    finally:
        # added for CS-499 enhancement:
        # Clean up only the unique temporary test record.
        db.delete(query)
        db.close()


if __name__ == "__main__":
    run_tests()
