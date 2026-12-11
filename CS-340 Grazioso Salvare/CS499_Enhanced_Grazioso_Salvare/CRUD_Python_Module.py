# -----------------------------------------------------------------------------
# CS 340 Client/Server Development
# Project One / Project Two - CRUD Python Module
# updated for CS-499 enhancement: Milestone Four, Enhancement Three - Databases
# Module Seven: Final Project Submission and ePortfolio Preparation
# Final documentation review: preserve the approved enhancement and clarify its purpose.
#
# Developer: Justin Carlo Florida
# Version: 2.1 (CS-499 secure database integration)
#
# Description:
# This module implements the Create, Read, Update, and Delete (CRUD) operations
# for the Austin Animal Center (AAC) animal shelter MongoDB database. The
# AnimalShelter class serves as the middleware between MongoDB and the
# Grazioso Salvare dashboard. It allows the client-side Dash application to
# connect to the database, retrieve animal records using MongoDB
# queries, and perform CRUD operations through PyMongo.
# updated for CS-499 enhancement: Uses the separate animals_enhanced collection,
# validates modification requests, and supports configurable credentials.
# updated for CS-499 enhancement: Supports the isolated authenticated MongoDB
# server on port 27018 and enforces supplied credentials for that connection.
# -----------------------------------------------------------------------------

# added for CS-499 enhancement: Configuration and safe database error handling.
import logging
import os

from pymongo import MongoClient
from pymongo.errors import PyMongoError

logger = logging.getLogger(__name__)


class AnimalShelter(object):
    """Provides CRUD operations for the enhanced animals collection in MongoDB."""

    # updated for CS-499 enhancement: Optional arguments retain compatibility
    # with the original dashboard's AnimalShelter(username, password) calls.
    def __init__(self, username=None, password=None):
        """
        Initialize the MongoDB connection using supplied or configured credentials.

        Args:
            username (str, optional): MongoDB username.
            password (str, optional): MongoDB password.
        """

        # updated for CS-499 enhancement: Allow local settings through environment
        # variables instead of embedding credentials in the source file.
        HOST = os.getenv("MONGO_HOST", "localhost")
        PORT = int(os.getenv("MONGO_PORT", "27017"))
        DB = os.getenv("MONGO_DB", "aac")
        COL = os.getenv("MONGO_COLLECTION", "animals_enhanced")

        # added for CS-499 enhancement: Use both credentials or neither.
        # An unauthenticated local connection is for development ONLY.
        username = username if username is not None else os.getenv("MONGO_USERNAME")
        password = password if password is not None else os.getenv("MONGO_PASSWORD")
        if bool(username) != bool(password):
            raise ValueError("Provide both MongoDB username and password, or neither.")

        # added for CS-499 enhancement: Fail clearly if the authenticated
        # teaching instance is selected without credentials.
        if PORT == 27018 and not (username and password):
            raise ValueError("Port 27018 requires MONGO_USERNAME and MONGO_PASSWORD.")

        # updated for CS-499 enhancement: Pass credentials as driver parameters
        # rather than formatting a password into a MongoDB connection URI.
        connection_options = {
            "host": HOST,
            "port": PORT,
            "serverSelectionTimeoutMS": 5000,
        }
        if username and password:
            connection_options.update(
                username=username,
                password=password,
                authSource=os.getenv("MONGO_AUTH_DB", DB),
            )
        self.client = MongoClient(**connection_options)

        # updated for CS-499 enhancement: Connect to the enhanced collection,
        # leaving the original imported animals collection unchanged.
        self.database = self.client[DB]
        self.collection = self.database[COL]

    # added for CS-499 enhancement: Check fields to prevent MongoDB operator
    # injection and unintended modifications of document identifiers.
    @staticmethod
    def _valid_data(data, *, creating=False):
        if not isinstance(data, dict) or not data:
            return False
        for key in data:
            if not isinstance(key, str) or not key or key.startswith("$") or "." in key:
                return False
            if key == "_id" or (not creating and key == "animal_id"):
                return False
        if creating and (not isinstance(data.get("animal_id"), str)
                         or not data["animal_id"].strip()):
            return False
        return True

    # added for CS-499 enhancement: Only an exact animal_id or _id is accepted
    # for modifications. This prevents broad update and delete operations.
    @staticmethod
    def _valid_modification_query(query):
        if not isinstance(query, dict) or len(query) != 1:
            return False
        key, value = next(iter(query.items()))
        return (key in ("animal_id", "_id")
                and value is not None
                and not isinstance(value, (dict, list, tuple))
                and not (isinstance(value, str) and not value.strip()))

    def create(self, data):
        """
        Insert a new document into the enhanced animals collection.

        Args:
            data (dict): Document containing the animal data to insert.

        Returns:
            bool: True if the document was successfully inserted;
                  otherwise False.
        """
        # added for CS-499 enhancement: Reject missing identifiers and
        # unsupported field names before attempting to write a record.
        if not self._valid_data(data, creating=True):
            return False

        try:
            # updated for CS-499 enhancement: Work on a copy so PyMongo does
            # not add an _id field to the caller's original dictionary.
            result = self.collection.insert_one(data.copy())
            return result.acknowledged
        except PyMongoError:
            logger.warning("Create operation failed; check database logs.")
            return False

    def read(self, query):
        """
        Retrieve documents from the enhanced animals collection that match
        the supplied MongoDB query.

        Args:
            query (dict): MongoDB query used to filter documents.

        Returns:
            list: A list containing the matching MongoDB documents.
        """
        # updated for CS-499 enhancement: Preserve an empty dictionary as a
        # valid unfiltered read, but reject None and other invalid input types.
        if not isinstance(query, dict):
            return []
        try:
            return list(self.collection.find(query))
        except PyMongoError:
            logger.warning("Read operation failed; check database logs.")
            return []

    def update(self, query, data):
        """
        Update a single identified animal record in the enhanced collection.

        Args:
            query (dict): Exact animal_id or _id used to select one document.
            data (dict): Fields and values to update.

        Returns:
            int: Number of documents modified.
        """
        # added for CS-499 enhancement: Prevent empty and broad updates and
        # disallow MongoDB operator keys or changes to identifier fields.
        if not self._valid_modification_query(query) or not self._valid_data(data):
            return 0
        try:
            # updated for CS-499 enhancement: Modify only one identified record.
            result = self.collection.update_one(query, {"$set": data})
            return result.modified_count
        except PyMongoError:
            logger.warning("Update operation failed; check database logs.")
            return 0

    def delete(self, query):
        """
        Delete one identified animal record from the enhanced collection.

        Args:
            query (dict): Exact animal_id or _id used to select one document.

        Returns:
            int: Number of documents deleted.
        """
        # added for CS-499 enhancement: Reject empty/broad delete queries.
        if not self._valid_modification_query(query):
            return 0
        try:
            # updated for CS-499 enhancement: Delete only one identified record.
            result = self.collection.delete_one(query)
            return result.deleted_count
        except PyMongoError:
            logger.warning("Delete operation failed; check database logs.")
            return 0

    # added for CS-499 enhancement: Close network resources when finished.
    def close(self):
        self.client.close()
