from flask import Blueprint, request, jsonify
from firebase_admin import auth, firestore
import re

authAPI = Blueprint('authAPI', __name__)

# Lazy initialization for Firestore client
def get_db():
    """Get Firestore client instance"""
    return firestore.client()

def get_users_ref():
    """Get users collection reference"""
    return get_db().collection('users')

def is_valid_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

@authAPI.route('/healthcheck', methods=['GET'])
def healthcheck():
    """Health check endpoint for authAPI blueprint"""
    return jsonify({
        "success": True,
        "status": "healthy",
        "message": "Auth API is running"
    }), 200

@authAPI.route('/signup', methods=['POST'])
def signup():
    """
    Sign up a new user with email and password
    Request body: {
        "email": "user@example.com",
        "password": "password123",
        "fullName": "John Doe",
        "nickname": "John"
    }
    """
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('fullName', '')
        nickname = data.get('nickname', '')
        
        # Validation
        if not email or not password:
            return jsonify({"success": False, "message": "Email and password are required"}), 400
        
        if not is_valid_email(email):
            return jsonify({"success": False, "message": "Invalid email format"}), 400
        
        if len(password) < 6:
            return jsonify({"success": False, "message": "Password must be at least 6 characters"}), 400
        
        # Create user in Firebase Auth
        user = auth.create_user(
            email=email,
            password=password,
            display_name=full_name
        )
        
        # Store additional user data in Firestore
        get_users_ref().document(user.uid).set({
            'uid': user.uid,
            'email': email,
            'fullName': full_name,
            'nickname': nickname,
            'createdAt': firestore.SERVER_TIMESTAMP,
            'updatedAt': firestore.SERVER_TIMESTAMP
        })
        
        # Generate custom token for client
        custom_token = auth.create_custom_token(user.uid)
        
        return jsonify({
            "success": True,
            "message": "User created successfully",
            "user": {
                "uid": user.uid,
                "email": user.email,
                "displayName": full_name
            },
            "customToken": custom_token.decode('utf-8')
        }), 201
        
    except auth.EmailAlreadyExistsError:
        return jsonify({"success": False, "message": "Email already exists"}), 400
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500

@authAPI.route('/login', methods=['POST'])
def login():
    """
    Verify user credentials and generate custom token
    Note: Password verification is done on client-side with Firebase SDK
    This endpoint is for server-side operations if needed
    Request body: {
        "email": "user@example.com",
        "uid": "firebase_uid"
    }
    """
    try:
        data = request.json
        email = data.get('email')
        uid = data.get('uid')
        
        if not email or not uid:
            return jsonify({"success": False, "message": "Email and UID are required"}), 400
        
        # Verify user exists
        user = auth.get_user(uid)
        
        # Get user data from Firestore
        user_doc = get_users_ref().document(uid).get()
        user_data = user_doc.to_dict() if user_doc.exists else {}
        
        # Generate custom token
        custom_token = auth.create_custom_token(uid)
        
        return jsonify({
            "success": True,
            "message": "Login successful",
            "user": {
                "uid": user.uid,
                "email": user.email,
                "displayName": user.display_name,
                **user_data
            },
            "customToken": custom_token.decode('utf-8')
        }), 200
        
    except auth.UserNotFoundError:
        return jsonify({"success": False, "message": "User not found"}), 404
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500

@authAPI.route('/user/<uid>', methods=['GET'])
def get_user(uid):
    """Get user data by UID"""
    try:
        # Get from Firebase Auth
        user = auth.get_user(uid)
        
        # Get from Firestore
        user_doc = get_users_ref().document(uid).get()
        user_data = user_doc.to_dict() if user_doc.exists else {}
        
        return jsonify({
            "success": True,
            "user": {
                "uid": user.uid,
                "email": user.email,
                "displayName": user.display_name,
                **user_data
            }
        }), 200
        
    except auth.UserNotFoundError:
        return jsonify({"success": False, "message": "User not found"}), 404
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500

@authAPI.route('/update-profile', methods=['PUT'])
def update_profile():
    """
    Update user profile
    Request body: {
        "uid": "firebase_uid",
        "fullName": "John Doe",
        "nickname": "John",
        "dateOfBirth": "01/01/1990",
        "height": 170,
        "weight": 70
    }
    """
    try:
        data = request.json
        uid = data.get('uid')
        
        if not uid:
            return jsonify({"success": False, "message": "UID is required"}), 400
        
        # Update Firestore
        update_data = {
            'updatedAt': firestore.SERVER_TIMESTAMP
        }
        
        if 'fullName' in data:
            update_data['fullName'] = data['fullName']
            # Also update in Firebase Auth
            auth.update_user(uid, display_name=data['fullName'])
            
        if 'nickname' in data:
            update_data['nickname'] = data['nickname']
        if 'dateOfBirth' in data:
            update_data['dateOfBirth'] = data['dateOfBirth']
        if 'height' in data:
            update_data['height'] = data['height']
        if 'weight' in data:
            update_data['weight'] = data['weight']
        
        # Use set with merge=True to create or update
        get_users_ref().document(uid).set(update_data, merge=True)
        
        return jsonify({
            "success": True,
            "message": "Profile updated successfully"
        }), 200
        
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500

@authAPI.route('/delete-user/<uid>', methods=['DELETE'])
def delete_user(uid):
    """Delete user account"""
    try:
        # Delete from Firebase Auth
        auth.delete_user(uid)
        
        # Delete from Firestore
        get_users_ref().document(uid).delete()
        
        return jsonify({
            "success": True,
            "message": "User deleted successfully"
        }), 200
        
    except auth.UserNotFoundError:
        return jsonify({"success": False, "message": "User not found"}), 404
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500

@authAPI.route('/save-qr', methods=['POST'])
def save_qr():
    """
    Save QR code scan result to examinations collection
    Request body: {
        "uid": "firebase_uid",
        "qrData": "QR code content",
        "timestamp": "2025-10-23T10:30:00Z"
    }
    """
    try:
        data = request.json
        uid = data.get('uid')
        qr_data = data.get('qrData')
        timestamp = data.get('timestamp')
        
        if not uid or not qr_data:
            return jsonify({"success": False, "message": "UID and QR data are required"}), 400
        
        # Get user data to get username
        user_doc = get_users_ref().document(uid).get()
        if not user_doc.exists:
            return jsonify({"success": False, "message": "User not found"}), 404
        
        user_data = user_doc.to_dict()
        username = user_data.get('fullName', 'Unknown User')
        
        # Save to examinations collection
        examinations_ref = get_db().collection('examinations')
        examination_data = {
            'username': username,
            'qrData': qr_data,
            'userId': uid,
            'timestamp': timestamp,
            'createdAt': firestore.SERVER_TIMESTAMP
        }
        
        doc_ref = examinations_ref.add(examination_data)
        
        return jsonify({
            "success": True,
            "message": "Examination saved successfully",
            "examinationId": doc_ref[1].id
        }), 200
        
    except Exception as e:
        return jsonify({"success": False, "message": f"An error occurred: {str(e)}"}), 500
