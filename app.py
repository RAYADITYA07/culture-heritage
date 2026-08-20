from flask import Flask, render_template, request,jsonify
import math

app = Flask(__name__)

heritage_data = [
    {
        "name": "Dhokra Art",
        "category": "Traditional Craft",
        "location": "Bastar, Chhattisgarh",
        "latitude": 19.1000,
        "longitude": 81.9500,
        "description": "An ancient metal-casting craft practiced by traditional artisan communities."
    },
    {
        "name": "Madhubani Painting",
        "category": "Traditional Art",
        "location": "Madhubani, Bihar",
        "latitude": 26.3500,
        "longitude": 86.0700,
        "description": "A distinctive folk painting tradition known for geometric patterns and vibrant storytelling."
    },
    {
        "name": "Rani Ki Vav",
        "category": "Architecture",
        "location": "Patan, Gujarat",
        "latitude": 23.8589,
        "longitude": 72.1016,
        "description": "A spectacular stepwell known for its detailed sculptures and underground architecture."
    },
    {
        "name": "Kalamkari",
        "category": "Traditional Craft",
        "location": "Machilipatnam, Andhra Pradesh",
        "latitude": 16.1700,
        "longitude": 81.1300,
        "description": "A traditional textile art involving hand-painted or block-printed designs."
    },
    {
        "name": "Warli Art",
        "category": "Traditional Art",
        "location": "Palghar, Maharashtra",
        "latitude": 19.7000,
        "longitude": 72.7700,
        "description": "A tribal painting tradition depicting everyday life through simple geometric forms."
    },
    {
        "name": "Chhau Dance",
        "category": "Traditional Dance",
        "location": "Purulia, West Bengal",
        "latitude": 23.3300,
        "longitude": 86.3600,
        "description": "A traditional dance form combining martial movements, storytelling and elaborate masks."
    }
]

def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371  # Earth's radius in kilometers

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/explore")
def explore():

    search = request.args.get("search", "").lower()

    if search:
        results = [
            item for item in heritage_data
            if search in item["name"].lower()
            or search in item["category"].lower()
            or search in item["location"].lower()
        ]
    else:
        results = heritage_data

    return render_template(
        "explore.html",
        heritage=results,
        search=search
    )


@app.route("/heritage/<name>")
def heritage_detail(name):

    item = next(
        (item for item in heritage_data
         if item["name"].lower() == name.lower()),
        None
    )

    if item is None:
        return "Heritage not found", 404

    return render_template(
        "heritage.html",
        item=item
    )


@app.route("/api/nearby")
def api_nearby():

    latitude = request.args.get("lat", type=float)
    longitude = request.args.get("lon", type=float)

    if latitude is None or longitude is None:
        return jsonify({"error": "Location not provided"}), 400

    results = []

    for item in heritage_data:

        distance = calculate_distance(
            latitude,
            longitude,
            item["latitude"],
            item["longitude"]
        )

        result = item.copy()
        result["distance"] = round(distance, 1)

        results.append(result)

    results.sort(key=lambda x: x["distance"])

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)