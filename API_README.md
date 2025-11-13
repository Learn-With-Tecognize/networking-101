# Networking 101 REST API

A simple Flask REST API for managing networking terms and definitions.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Home
- **GET /** - API information and available endpoints

### Get All Terms
- **GET /api/terms**
- Returns all networking terms

**Response:**
```json
{
  "success": true,
  "count": 3,
  "data": [
    {
      "id": 1,
      "term": "Protocol",
      "definition": "A set of rules...",
      "example": "HTTP, TCP, IP"
    }
  ]
}
```

### Get Single Term
- **GET /api/terms/:id**
- Returns a specific term by ID

**Response:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "term": "Protocol",
    "definition": "A set of rules...",
    "example": "HTTP, TCP, IP"
  }
}
```

### Create Term
- **POST /api/terms**
- Creates a new networking term

**Request Body:**
```json
{
  "term": "DNS",
  "definition": "Domain Name System",
  "example": "google.com -> 142.250.185.46"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Term created successfully",
  "data": {
    "id": 4,
    "term": "DNS",
    "definition": "Domain Name System",
    "example": "google.com -> 142.250.185.46"
  }
}
```

### Update Term
- **PUT /api/terms/:id**
- Updates an existing term

**Request Body:**
```json
{
  "definition": "Updated definition",
  "example": "Updated example"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Term updated successfully",
  "data": {
    "id": 1,
    "term": "Protocol",
    "definition": "Updated definition",
    "example": "Updated example"
  }
}
```

### Delete Term
- **DELETE /api/terms/:id**
- Deletes a term

**Response:**
```json
{
  "success": true,
  "message": "Term with ID 1 deleted successfully"
}
```

## Testing with cURL

### Get all terms
```bash
curl http://localhost:5000/api/terms
```

### Get single term
```bash
curl http://localhost:5000/api/terms/1
```

### Create a term
```bash
curl -X POST http://localhost:5000/api/terms \
  -H "Content-Type: application/json" \
  -d '{"term":"DNS","definition":"Domain Name System","example":"google.com"}'
```

### Update a term
```bash
curl -X PUT http://localhost:5000/api/terms/1 \
  -H "Content-Type: application/json" \
  -d '{"definition":"Updated definition"}'
```

### Delete a term
```bash
curl -X DELETE http://localhost:5000/api/terms/1
```

## Error Handling

The API returns appropriate HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request
- 404: Not Found
- 500: Internal Server Error

All error responses follow this format:
```json
{
  "success": false,
  "error": "Error message here"
}
```

## Notes

- This API uses in-memory storage, so data will be lost when the server restarts
- CORS is enabled for all origins
- The API runs on port 5000 by default
