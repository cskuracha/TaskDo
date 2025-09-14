import firebase_admin
from firebase_admin import credentials, firestore

# Load credentials
cred = credentials.Certificate("firebase/serviceAccountKey.json")
firebase_admin.initialize_app(cred)

# Initialize Firestore
db = firestore.client()

# Example: Create user document
def create_user(user_id, data):
    db.collection("users").document(user_id).set(data)