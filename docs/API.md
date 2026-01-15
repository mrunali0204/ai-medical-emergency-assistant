# API Documentation

## Base URL
```
http://localhost:8000
```

## Endpoints

### 1. Health Check
**Endpoint:** `GET /health`

**Description:** Check if the API is running and healthy.

**Response (200 OK):**
```json
{
  "status": "healthy",
  "service": "AI Medical Emergency Assistant"
}
```

---

### 2. Emergency Assessment
**Endpoint:** `POST /api/assess`

**Description:** Submit patient symptoms and information for AI-powered emergency assessment.

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "symptoms": "string - Description of current symptoms",
  "patient_info": {
    "age": "string - Patient age",
    "medical_history": "string - Relevant medical history"
  }
}
```

**Example Request:**
```bash
curl -X POST http://localhost:8000/api/assess \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "Severe chest pain, difficulty breathing, dizziness",
    "patient_info": {
      "age": "55",
      "medical_history": "Hypertension, previous heart attack"
    }
  }'
```

**Response (200 OK):**
```json
{
  "assessment": "Based on your symptoms of severe chest pain, difficulty breathing, and dizziness, combined with your history of hypertension and previous heart attack, this appears to be a CRITICAL emergency situation.\n\nImmediate recommendations:\n1. CALL 911 IMMEDIATELY\n2. Stop all activities and sit/lie down\n3. If available and trained, use aspirin if not allergic\n4. Try to stay calm and focus on breathing\n5. Have someone stay with you until help arrives",
  "severity": "CRITICAL",
  "recommendations": [
    "Call emergency services (911)",
    "Immediate hospitalization required",
    "Cardiac evaluation needed",
    "Do not attempt to drive yourself"
  ]
}
```

**Severity Levels:**
- `CRITICAL` - Life-threatening emergency, call 911 immediately
- `URGENT` - Serious condition requiring prompt medical attention
- `NON-URGENT` - Can be treated in urgent care or scheduled visit

---

## Error Handling

**500 Internal Server Error:**
```json
{
  "assessment": "Error: [error message]",
  "success": false
}
```

---

## Usage Examples

### Python
```python
import requests

url = "http://localhost:8000/api/assess"
data = {
    "symptoms": "Severe headache and fever",
    "patient_info": {
        "age": "30",
        "medical_history": "Migraines"
    }
}

response = requests.post(url, json=data)
result = response.json()
print(result["assessment"])
```

### JavaScript/Fetch
```javascript
const assess = async (symptoms, patientInfo) => {
  const response = await fetch('http://localhost:8000/api/assess', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      symptoms: symptoms,
      patient_info: patientInfo
    })
  });
  
  return await response.json();
};

// Usage
const result = await assess(
  'Severe headache and fever',
  { age: '30', medical_history: 'Migraines' }
);
console.log(result.assessment);
```

---

## Rate Limiting

Currently not implemented. Will be added in production deployment.

---

## Authentication

Currently not required for development. Will be implemented with JWT tokens for production.

---

## CORS Configuration

**Allowed Origins (Development):**
- `http://localhost:3000` (Frontend)
- `http://localhost:5173` (Vite dev server)

**Update for Production:**
Modify CORS settings in `main.py` for your production domain.

---

## Response Codes

| Code | Description |
|------|-------------|
| 200  | Success |
| 400  | Bad Request |
| 500  | Internal Server Error |

---

## Important Notes

1. **AI-Generated Content**: All assessments are AI-generated and should not replace professional medical judgment
2. **Emergency Priority**: Always call 911 for emergencies; don't wait for AI assessment
3. **Data Privacy**: Don't send sensitive information that shouldn't be stored
4. **API Rate**: Monitor OpenAI API usage and costs

---

**Last Updated:** January 2026
