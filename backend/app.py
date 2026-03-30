from flask import Flask, request, jsonify
from model import predict_health
from database import save_data, get_all_data

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "IoT Battery Analytics API Running 🚀"}

@app.route("/data", methods=["POST"])
def receive_data():
    try:
        data = request.json

        # Validate input
        required_fields = ["voltage", "current", "temperature"]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"{field} missing"}), 400

        # Predict health
        health = predict_health(data["temperature"], data["voltage"])
        data["health"] = health

        # Save data
        save_data(data)

        return jsonify({
            "status": "success",
            "battery_health": health
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/all-data", methods=["GET"])
def fetch_data():
    return jsonify(get_all_data())


if __name__ == "__main__":
    app.run(debug=True)