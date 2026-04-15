# Name-Classify-API

A lightweight REST API that predicts the gender of a person based on their name. It provides probability scores, confidence levels, and statistical data to help you make informed decisions when gender classification is needed.

## Features

- **Gender Prediction**: Classifies names as male or female with probability scores
- **Confidence Scoring**: Includes confidence metrics based on sample size and probability threshold
- **CORS Support**: Ready for cross-origin requests from web applications
- **Error Handling**: Comprehensive error responses for invalid or unprocessable inputs
- **Timestamps**: Processes all requests with UTC timestamps for audit trails

## Getting Started

### Prerequisites

- Python 3.7+
- Flask
- Flask-CORS
- Requests

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Name-Classify-API
```

2. Install dependencies:
```bash
pip install flask flask-cors requests
```

3. Run the application:
```bash
python main.py
```

The API will start on `http://localhost:5000`

## API Endpoints

### Classify a Name

**Request:**
```
GET /api/classify/<name>
```

**Parameters:**
- `name` (required): The name to classify

**Example:**
```bash
curl http://localhost:5000/api/classify/John
```

**Response (Success):**
```json
{
  "status": "success",
  "data": {
    "name": "John",
    "gender": "male",
    "probability": 0.98,
    "sample_size": 5234,
    "is_confident": true,
    "processed_at": "2026-04-15T10:30:45Z"
  }
}
```

**Response Fields:**
- `status`: Request status (`success` or `error`)
- `name`: The input name
- `gender`: Predicted gender (`male` or `female`)
- `probability`: Confidence probability (0.0 to 1.0)
- `sample_size`: Number of data points used for prediction
- `is_confident`: Boolean indicating high confidence (probability ≥ 0.7 and sample_size ≥ 100)
- `processed_at`: UTC timestamp of processing

**Error Responses:**

Empty name:
```json
{
  "status": "error",
  "message": "Empty Name (Bad Request)"
}
```

Invalid input (numeric):
```json
{
  "status": "error",
  "message": "Not a string (Unprocessable Entity)"
}
```

No prediction available:
```json
{
  "status": "error",
  "message": "No prediction available for the provided name"
}
```

## Usage Examples

### JavaScript/Fetch
```javascript
fetch('http://localhost:5000/api/classify/Sarah')
  .then(res => res.json())
  .then(data => {
    if (data.status === 'success') {
      console.log(`Name: ${data.data.name}`);
      console.log(`Gender: ${data.data.gender}`);
      console.log(`Confidence: ${data.data.is_confident}`);
    }
  });
```

### Python/Requests
```python
import requests

response = requests.get('http://localhost:5000/api/classify/Michael')
data = response.json()

if data['status'] == 'success':
    print(f"Gender: {data['data']['gender']}")
    print(f"Probability: {data['data']['probability']}")
```

## Error Codes

| Status Code | Meaning |
|-------------|---------|
| 200 | Success |
| 400 | Bad Request (empty name or no prediction available) |
| 422 | Unprocessable Entity (numeric input) |
| 404 | Not Found |
| 500 | Server Error |
| 502 | Service Temporarily Unavailable |

## Notes

- The API uses Nigerian (NG) country context for name classification
- Confidence is determined by probability ≥ 0.7 AND sample size ≥ 100
- Names with low sample sizes may have lower accuracy
- All responses include ISO 8601 formatted UTC timestamps
