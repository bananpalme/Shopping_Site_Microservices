from flask import Flask, jsonify, request, make_response
import requests

app = Flask(__name__)

products_db = []
data = requests.get('https://dummyjson.com/products')
products_db.append(data.json())

@app.route('/products', methods=['GET'])
def products():
    result = [
        {
            "id": p.get("id"),
            "title": p.get("title"),
            "price": p.get("price"), 
            "category": p.get("category")
        } 
        for p in products_db[0]["products"]
    ]
    return jsonify(result)

@app.route('/products/category', methods=['GET'])
def filteredProducts():
    req = request.json
    category = req.get('category')

    results = []
    for p in products_db[0]["products"]:
        if p.get("category") == category:
            results.append({
                "id": p.get("id"),
                "title": p.get("title"),
                "price": p.get("price"),
                "category": p.get("category")
            })

    return jsonify(results)
    

app.run(debug=True, host='0.0.0.0')