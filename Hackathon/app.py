from flask import Flask, render_template, request, jsonify
import openai
import mysql.connector
import requests

app = Flask(__name__)
openai.api_key = "YOUR_OPENAI_API_KEY"

# MySQL setup
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_mysql_password",
    database="recipes_db"
)
cursor = db.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS recipes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ingredients TEXT,
    recipe TEXT
)
""")
db.commit()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_recipes', methods=['POST'])
def get_recipes():
    ingredients = request.json['ingredients']
    prompt = f"Suggest 3 simple recipes using: {ingredients}"

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    recipes = response['choices'][0]['message']['content'].split('\n\n')

    # Save to DB
    for recipe in recipes:
        cursor.execute("INSERT INTO recipes (ingredients, recipe) VALUES (%s, %s)", (ingredients, recipe))
    db.commit()

    return jsonify({"recipes": recipes})

@app.route('/send_sms', methods=['POST'])
def send_sms():
    data = request.json
    phone = data['phone']
    recipe = data['recipe']

    payload = {
        "to": phone,
        "message": f"Your recipe: {recipe}",
        "from": "FoodMatcher"
    }
    headers = {"Authorization": "Bearer YOUR_INSTASEND_API_KEY"}
    requests.post("https://api.instasend.io/v1/sms/send", json=payload, headers=headers)

    return jsonify({"status": "sent"})

if __name__ == '__main__':
    app.run(debug=True)