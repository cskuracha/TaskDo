from flask import Flask
import firebase_admin
from firebase_admin import credentials, firestore

app = Flask(__name__)

# Firebase setup


cred = credentials.Certificate("../backend/firebase/serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

@app.route('/')
def home():
    return "Welcome to SKC's Tasks App 🚀"

@app.route('/create-user/<user_id>')
def create_user(user_id):
    data = {"created": True}
    db.collection("users").document(user_id).set(data)
    return f"User {user_id} created."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)