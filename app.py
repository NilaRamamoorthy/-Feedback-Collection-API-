from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

# In-memory store for feedback
feedback_store = []

# Simple email regex
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/feedback', methods=['POST'])
def submit_feedback():
    data = request.get_json()
    
    # Validation
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()
    
    if not name or not email or not message:
        return jsonify({"message": "All fields are required"}), 400
    if not re.match(EMAIL_REGEX, email):
        return jsonify({"message": "Invalid email format"}), 400
    
    # Store feedback
    feedback_store.append({"name": name, "email": email, "message": message})
    return jsonify({"message": f"Thank you {name}, your feedback has been received!"}), 201

@app.route('/feedbacks', methods=['GET'])
def get_feedbacks():
    # Optional endpoint to view all feedback
    return jsonify(feedback_store)

if __name__ == '__main__':
    app.run(debug=False)
