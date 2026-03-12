"""
database/connection.py
Azure SQL connection factory for both SAP and Salesforce databases.
Replaces sqlite3 with pyodbc. Connection strings loaded from environment variables.

Environment variables required in .env:
AZURE_SQL_CONNECTION_STRING  -> sap_agent_db
SF_SQL_CONNECTION_STRING     -> sf_agent_db
"""

import os
import pyodbc

SAP_CONNECTION_STRING = os.environ["AZURE_SQL_CONNECTION_STRING"]
SF_CONNECTION_STRING  = os.environ["SF_SQL_CONNECTION_STRING"]


def get_connection() -> pyodbc.Connection:
    """SAP database connection."""
    conn = pyodbc.connect(SAP_CONNECTION_STRING)
    conn.autocommit = False
    return conn


def get_sf_connection() -> pyodbc.Connection:
    """Salesforce database connection."""
    conn = pyodbc.connect(SF_CONNECTION_STRING)
    conn.autocommit = False
    return conn