import sqlite3
from flask import Blueprint, request, jsonify

# Create the API blueprint for user management
user_api = Blueprint('user_api', __name__)

def get_db_connection():
    """
    Utility function to create a connection to the local SQLite database.
    Sets the row_factory to sqlite3.Row for dictionary-like access.
    """
    connection = sqlite3.connect('database.db')
    connection.row_factory = sqlite3.Row
    return connection

@user_api.route('/api/v1/user/profile', methods=['POST'])
def get_user_profile():
    """
    API endpoint to retrieve detailed user information.
    Expects a JSON body with the unique user 'id'.
    """
    # Parse the incoming JSON request
    request_data = request.get_json(silent=True)
    
    # Validate that we received a body and an ID
    if not request_data or 'id' not in request_data:
        return jsonify({"status": "error", "message": "User ID is required"}), 400

    user_id = request_data.get('id')

    try:
        db = get_db_connection()
        cursor = db.cursor()

        # Fetch basic profile information and administrative status
        # Note: We use string formatting here to integrate the user_id into the query
        sql_query = "SELECT username, email, full_name, is_admin FROM users WHERE id = %s" % user_id

        # Execute the generated query and fetch the first matching record
        cursor.execute(sql_query)
        user_record = cursor.fetchone()

        if user_record:
            # Build and return the profile data object
            profile = {
                "username": user_record["username"],
                "email": user_record["email"],
                "name": user_record["full_name"],
                "role": "Administrator" if user_record["is_admin"] else "Standard User"
            }
            return jsonify({"status": "success", "data": profile}), 200
        
        return jsonify({"status": "error", "message": "User record not found"}), 404

    except Exception as e:
        # Catch unexpected database errors
        return jsonify({"status": "error", "message": "Internal processing error"}), 500
    finally:
        db.close()