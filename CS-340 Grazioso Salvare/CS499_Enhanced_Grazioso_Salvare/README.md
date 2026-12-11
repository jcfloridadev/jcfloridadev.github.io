# CS-499 Enhancement Three: Databases
## Grazioso Salvare Animal Rescue Dashboard

Developer: Justin Carlo Florida
Original Course: CS-340 Client/Server Development
Capstone Course: CS-499 Computer Science Capstone
Final Project: Module Seven

## Project Overview

This project enhances my original CS-340 Grazioso Salvare Animal Rescue Dashboard. The application uses Python, MongoDB, and Dash to identify animal shelter dogs that match different rescue training categories.

The enhanced application includes database improvements, safer CRUD operations, indexing, authentication, and an updated dashboard.

For my final project submission and ePortfolio, I reviewed the documentation and source code comments to make the database enhancements easier to understand. The existing functionality and enhancements were preserved.

## Completed Enhancements

1. Imported 173,775 Austin Animal Center records.
2. Created a separate animals_enhanced MongoDB collection.
3. Standardized database field names.
4. Converted 173,756 animal ages into numeric weeks. Nineteen records had missing or invalid ages.
5. Improved CRUD validation, error handling, and protection against unrestricted updates or deletions.
6. Added a compound index on animal_type and age_upon_outcome_in_weeks.
7. Implemented MongoDB authentication and role-based permissions.
8. Updated the dashboard with rescue filters, an animal table, and a breed distribution chart.
9. Added eight CRUD tests.

## Database Performance

A local test compared the same query before and after indexing.

Query: Dogs aged 26 through 156 weeks

Before indexing:
- Documents examined: 173,775
- Execution time: 72 milliseconds

After indexing:
- Documents examined: 51,686
- Execution time: 23 milliseconds

These results were recorded during the original enhancement testing. Results may vary depending on the database and computer.

## Dataset

Source: City of Austin, Austin Animal Center Outcomes dataset

Database: aac
Enhanced collection: animals_enhanced

The replacement dataset does not include the geographic coordinates required by the original dashboard's map. The enhanced application explains that location information is unavailable rather than displaying incorrect locations.

## Installation

Requirements:
- Python 3.9 or newer
- MongoDB Community Server
- Python packages listed in requirements.txt

Install Python dependencies:

    python3 -m pip install -r requirements.txt

## Database Configuration

The original imported collection is named animals. The database enhancement scripts prepare the animals_enhanced collection, standardize fields, convert age values, and create an index.

The project also supports a separate authenticated MongoDB server. During development, the secured instance used port 27018 to avoid interfering with another project using port 27017.

Connection settings are supplied through environment variables:

    MONGO_HOST
    MONGO_PORT
    MONGO_DB
    MONGO_COLLECTION
    MONGO_USERNAME
    MONGO_PASSWORD
    MONGO_AUTH_DB

For the authenticated setup, create a MongoDB account with read permissions for the dashboard and a separate account with write permissions for administrative operations and testing.

Do not hardcode or publish MongoDB passwords.

## Running the Dashboard

After preparing the database and configuring its connection settings, run:

    python3 grazioso_dashboard_cs499.py

Open:

    http://127.0.0.1:8050

Available dashboard filters:
- Water Rescue
- Mountain or Wilderness Rescue
- Disaster or Individual Tracking
- Reset

The dashboard displays up to 500 matching records per filter.

## Testing

To run CRUD tests:

    python3 test_crud.py

Use a MongoDB account with write permissions for testing, not the dashboard's read-only account.

All eight CRUD tests passed during development.

## Included Files

CRUD_Python_Module.py
enhance_schema.py
enhance_age.py
enhance_indexes.py
migrate_secure_database.py
grazioso_dashboard_cs499.py
ProjectTwoDashboard_CS499_Enhanced.ipynb
ProjectTwoDashboard.ipynb
test_crud.py
Austin Animal Center dataset.csv
requirements.txt

## Security Notes

The secured database was configured with authentication and separate reader and editor roles.

Do not include actual passwords or database server storage in the final submission. The secure database must be configured locally before running the authenticated version of the application.
