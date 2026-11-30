from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Gaming Laptop",
        "price": 1299.99,
        "emoji": "💻",
        "description": "Leistungsstarker Laptop für Gaming und Arbeit."
    },
    {
        "id": 2,
        "name": "Gaming Tastatur",
        "price": 89.99,
        "emoji": "⌨️",
        "description": "Mechanische Tastatur mit RGB-Beleuchtung."
    },
    {
        "id": 3,
        "name": "Gaming Maus",
        "price": 49.99,
        "emoji": "🖱️",
        "description": "Präzise Maus für Gaming und Büro."
    },
    {
        "id": 4,
        "name": "Gaming Headset",
        "price": 79.99,
        "emoji": "🎧",
        "description": "Kabelloses Headset mit hochwertigem Sound."
    }
]


@app.route("/")
def home():
    return render_template("index.html", products=products)


@app.route("/api/products")
def get_products():
    return jsonify(products)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=False)
