# from flask import Flask
# from flask_cors import CORS

# from routes.itinerary_routes import itinerary_bp

# app = Flask(__name__)
# CORS(app)

# # Register blueprint
# app.register_blueprint(itinerary_bp)

# @app.route("/")
# def health():
#     return {"status": "TripGenius backend running"}

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Register routes
from routes.itinerary_routes import itinerary_bp
app.register_blueprint(itinerary_bp)

if __name__ == "__main__":
    app.run(debug=True)

