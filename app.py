from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory storage for networking terms
networking_terms = [
    {
        "id": 1,
        "term": "Protocol",
        "definition": "A set of rules governing the exchange or transmission of data between devices.",
        "example": "HTTP, TCP, IP"
    },
    {
        "id": 2,
        "term": "Packet",
        "definition": "A formatted unit of data carried by a packet-switched network.",
        "example": "TCP packets, UDP packets"
    },
    {
        "id": 3,
        "term": "IP Address",
        "definition": "A unique identifier assigned to devices on a network.",
        "example": "192.168.1.1, 103.42.32.21"
    }
]

next_id = 4


@app.route('/')
def home():
    """Home endpoint with API information"""
    return jsonify({
        "message": "Welcome to Networking 101 API",
        "version": "1.0",
        "endpoints": {
            "GET /api/terms": "Get all networking terms",
            "GET /api/terms/<id>": "Get a specific term by ID",
            "POST /api/terms": "Create a new term",
            "PUT /api/terms/<id>": "Update an existing term",
            "DELETE /api/terms/<id>": "Delete a term"
        }
    })


@app.route('/api/terms', methods=['GET'])
def get_all_terms():
    """Get all networking terms"""
    return jsonify({
        "success": True,
        "count": len(networking_terms),
        "data": networking_terms
    }), 200


@app.route('/api/terms/<int:term_id>', methods=['GET'])
def get_term(term_id):
    """Get a specific term by ID"""
    term = next((t for t in networking_terms if t['id'] == term_id), None)

    if term is None:
        return jsonify({
            "success": False,
            "error": f"Term with ID {term_id} not found"
        }), 404

    return jsonify({
        "success": True,
        "data": term
    }), 200


@app.route('/api/terms', methods=['POST'])
def create_term():
    """Create a new networking term"""
    global next_id

    if not request.json:
        return jsonify({
            "success": False,
            "error": "Request must be JSON"
        }), 400

    # Validate required fields
    required_fields = ['term', 'definition']
    for field in required_fields:
        if field not in request.json:
            return jsonify({
                "success": False,
                "error": f"Missing required field: {field}"
            }), 400

    new_term = {
        "id": next_id,
        "term": request.json['term'],
        "definition": request.json['definition'],
        "example": request.json.get('example', '')
    }

    networking_terms.append(new_term)
    next_id += 1

    return jsonify({
        "success": True,
        "message": "Term created successfully",
        "data": new_term
    }), 201


@app.route('/api/terms/<int:term_id>', methods=['PUT'])
def update_term(term_id):
    """Update an existing term"""
    term = next((t for t in networking_terms if t['id'] == term_id), None)

    if term is None:
        return jsonify({
            "success": False,
            "error": f"Term with ID {term_id} not found"
        }), 404

    if not request.json:
        return jsonify({
            "success": False,
            "error": "Request must be JSON"
        }), 400

    # Update fields if provided
    if 'term' in request.json:
        term['term'] = request.json['term']
    if 'definition' in request.json:
        term['definition'] = request.json['definition']
    if 'example' in request.json:
        term['example'] = request.json['example']

    return jsonify({
        "success": True,
        "message": "Term updated successfully",
        "data": term
    }), 200


@app.route('/api/terms/<int:term_id>', methods=['DELETE'])
def delete_term(term_id):
    """Delete a term"""
    global networking_terms

    term = next((t for t in networking_terms if t['id'] == term_id), None)

    if term is None:
        return jsonify({
            "success": False,
            "error": f"Term with ID {term_id} not found"
        }), 404

    networking_terms = [t for t in networking_terms if t['id'] != term_id]

    return jsonify({
        "success": True,
        "message": f"Term with ID {term_id} deleted successfully"
    }), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
