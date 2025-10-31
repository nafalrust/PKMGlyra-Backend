import os
import json
from flask import Flask, request, jsonify
from firebase_admin import credentials, firestore, initialize_app
from flask_cors import CORS
from models.data import *
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize Firebase FIRST before importing blueprints
# Use environment variables for Firebase credentials (more secure)
def get_firebase_credentials():
    """
    Get Firebase credentials from environment variables or key.json file
    Priority: Environment Variables > key.json file
    """
    # Try to get credentials from environment variables first (for production)
    firebase_creds = os.getenv('FIREBASE_CREDENTIALS')
    
    if firebase_creds:
        # Parse JSON string from environment variable
        try:
            cred_dict = json.loads(firebase_creds)
            print("✅ Using Firebase credentials from environment variables")
            return credentials.Certificate(cred_dict)
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing FIREBASE_CREDENTIALS: {e}")
            print("⚠️ Falling back to key.json file")
    
    # Fallback to key.json file (for local development)
    try:
        print("📁 Using Firebase credentials from api/key.json")
        return credentials.Certificate('api/key.json')
    except Exception as e:
        print(f"❌ Error loading key.json: {e}")
        raise

cred = get_firebase_credentials()
default_app = initialize_app(cred)
db = firestore.client()
todo_ref = db.collection('todos')

# Import blueprints AFTER Firebase initialization
from api.authAPI import authAPI

# Register blueprints
app.register_blueprint(authAPI, url_prefix='/api/auth')
print(f"✅ Registered blueprint: authAPI at /api/auth")
print(f"✅ Available routes:")
for rule in app.url_map.iter_rules():
    print(f"   {rule.endpoint}: {rule.rule} [{', '.join(rule.methods - {'HEAD', 'OPTIONS'})}]")

# Root route
@app.route('/')
def index():
    """Root endpoint to verify API is running"""
    return jsonify({
        "success": True,
        "message": "PKMGlyra Backend API is running",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/api/auth",
            "health": "/health"
        }
    }), 200

# Health check endpoint
@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "success": True,
        "status": "healthy"
    }), 200

@app.route('/add', methods=['POST'])
def create():
    """
        create() : Add document to Firestore collection with request body
        Ensure you pass a custom ID as part of json body in post request
        e.g. json={'id': '1', 'title': 'Write a blog post'}
    """
    try:
        id = request.json['id']
        todo_ref.document(id).set(request.json)
        return jsonify({"success": True}), 200
    except Exception as e:
        return f"An Error Occured: {e}"
    
@app.route('/list', methods=['GET'])
def read():
    """
        read() : Fetches documents from Firestore collection as JSON
        todo : Return document that matches query ID
        all_todos : Return all documents
    """
    try:
        # Check if ID was passed to URL query
        todo_id = request.args.get('id')    
        if todo_id:
            todo = todo_ref.document(todo_id).get()
            return jsonify(todo.to_dict()), 200
        else:
            all_todos = [doc.to_dict() for doc in todo_ref.stream()]
            return jsonify(all_todos), 200
    except Exception as e:
        return f"An Error Occured: {e}"
    
@app.route('/update', methods=['POST', 'PUT'])
def update():
    """
        update() : Update document in Firestore collection with request body
        Ensure you pass a custom ID as part of json body in post request
        e.g. json={'id': '1', 'title': 'Write a blog post today'}
    """
    try:
        id = request.json['id']
        todo_ref.document(id).update(request.json)
        return jsonify({"success": True}), 200
    except Exception as e:
        return f"An Error Occured: {e}"
    
@app.route('/delete', methods=['GET', 'DELETE'])
def delete():
    """
        delete() : Delete a document from Firestore collection
    """
    try:
        # Check for ID in URL query
        todo_id = request.args.get('id')
        todo_ref.document(todo_id).delete()
        return jsonify({"success": True}), 200
    except Exception as e:
        return f"An Error Occured: {e}"


@app.route('/api/medical-test/submit', methods=['POST'])
def submit_medical_test():
    try:
        data = request.get_json()
        print("Data diterima:", data)

        form_fields = {k: v for k, v in data.items() if not isinstance(v, list)}
        signal_fields = {k: v for k, v in data.items() if isinstance(v, list)}
        data["timestamp"] = datetime.utcnow().isoformat()
        
        db.collection('dataset').add(data)
        
        result = {
            "hasil" : "Sehat"
        }
        fs = 5
        form_fields_encoded = form_encoder(form_fields)
        form_df = pd.DataFrame([form_fields_encoded])
        features_dict = pipeline_features_only(signal_fields, fs=fs)
        df_features = features_to_dataframe(features_dict)
        
        total_df = pd.concat([form_df, df_features], axis=1)
        total_df = total_df.reindex(sorted(total_df.columns), axis=1)
        
        print(total_df)
        
        records = total_df.to_dict(orient='records')
        for record in records:
            record["timestamp"] = data["timestamp"]
            db.collection('dataset_preprocessed').add(record)

        return jsonify(result), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    # Use PORT environment variable for Render.com, fallback to 7860 for local
    port = int(os.getenv('PORT', 7860))
    app.run(host='0.0.0.0', port=port)