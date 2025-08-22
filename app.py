# app.py
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# --- In-memory "database" of GIFs ---
# In a real application, this would come from a database.
GIF_DATA = {
    "1": {
        "title": "Coding Cat",
        "url": "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExaG1iY2RzN2ZzN3Z0aXN0bWd2a2h0b3k3a3NqbzR0c3JtN3d1cWd1ZCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/13HgwGsXF0aiwE/giphy.gif",
        "price": "9.99"
    },
    "2": {
        "title": "Developer Dog",
        "url": "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExb212b2ZzZ3h2b2NqZ3R4Z2Z0a2Z0a2Z0a2Z0a2Z0a2Z0a2Z0aCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/13FrpeVH09gWdi/giphy.gif",
        "price": "12.50"
    },
    "3": {
        "title": "Reacting Squirrel",
        "url": "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbWJzZ2ZzZ3h2b2NqZ3R4Z2Z0a2Z0a2Z0a2Z0a2Z0a2Z0aCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o6wNPIj7WBQcJCReE/giphy.gif",
        "price": "7.00"
    }
}

@app.route('/')
def index():
    """Renders the main shop page."""
    return render_template('index.html')

@app.route('/api/gifs')
def get_gifs():
    """API endpoint to get the list of all GIFs."""
    return jsonify(list(GIF_DATA.values()))

# --- HTML Template (templates/index.html) ---
# Flask automatically looks in a 'templates' folder.
# For this single file example, we'll define it here in comments.
# You should create a 'templates' folder and an 'index.html' file inside it.
"""

"""

# --- CSS File (static/css/style.css) ---
# Flask automatically looks in a 'static' folder.
# You should create 'static/css' folders and a 'style.css' file inside.
"""
/* Add any custom styles here if needed */

"""

# --- JavaScript File (static/js/app.js) ---
# You should create 'static/js' folders and an 'app.js' file inside.
"""

"""

if __name__ == '__main__':
    # The host='0.0.0.0' makes the app accessible from your public IP address.
    # The port=5000 is the standard port for Flask development.
    app.run(host='0.0.0.0', port=5000, debug=True)
