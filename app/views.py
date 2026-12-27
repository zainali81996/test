from flask import jsonify
from app import app

DUMMY_ITEMS = [
    {"id": 1, "name": "Wireless Keyboard", "category": "Electronics", "price": 49.99, "in_stock": True},
    {"id": 2, "name": "Ceramic Mug", "category": "Home", "price": 12.50, "in_stock": True},
    {"id": 3, "name": "Desk Lamp", "category": "Lighting", "price": 34.00, "in_stock": False},
    {"id": 4, "name": "Notebook Set", "category": "Stationery", "price": 15.75, "in_stock": True},
    {"id": 5, "name": "USB-C Hub", "category": "Electronics", "price": 29.99, "in_stock": True},
]


@app.route('/')
def index():
    return jsonify({
        "service": "test-flask-app",
        "status": "ok",
        "count": len(DUMMY_ITEMS),
        "items": DUMMY_ITEMS,
    })


@app.route('/items')
def list_items():
    return jsonify({
        "count": len(DUMMY_ITEMS),
        "items": DUMMY_ITEMS,
    })


@app.route('/items/<int:item_id>')
def get_item(item_id):
    item = next((i for i in DUMMY_ITEMS if i["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)