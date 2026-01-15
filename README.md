# AI Medical Emergency Assistant

An intelligent emergency medical guidance and triage system powered by AI (OpenAI GPT-3.5/GPT-4) that provides immediate medical assessment and recommendations during emergencies.

## ⚠️ Important Disclaimer

This application provides **AI-generated guidance only** and should never replace professional medical care. Always call emergency services (911 in the US) for life-threatening emergencies. This tool is meant to assist while waiting for professional help.

## Features

- **Emergency Assessment**: AI-powered evaluation of symptoms
- **Triage Support**: Quick severity classification
- **Patient Information Tracking**: Age and medical history considerations
- **Professional Recommendations**: Guidance on when to seek emergency care
- **Real-time Processing**: Fast response times using OpenAI API

## Architecture

### Backend (Python FastAPI)
- RESTful API for emergency assessments
- OpenAI integration for medical guidance
- CORS-enabled for frontend communication
- Health check endpoints

### Frontend (React + Vite)
- Responsive user interface
- Real-time form handling
- Assessment result display
- Mobile-friendly design

## Project Structure

```
AI Medical Emergency Assistant/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── ai_service.py        # OpenAI integration
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example         # Environment template
│   └── README.md            # Backend documentation
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── App.css          # Styling
│   │   ├── main.jsx         # Entry point
│   │   └── index.css        # Global styles
│   ├── index.html           # HTML template
│   ├── package.json         # Dependencies
│   ├── vite.config.js       # Vite configuration
│   └── README.md            # Frontend documentation
└── docs/
    └── API.md               # API documentation
```

## Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API key

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Add your OpenAI API key to `.env`

5. Run the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## API Endpoints

### Health Check
- **GET** `/health` - Check API status

### Emergency Assessment
- **POST** `/api/assess` - Submit symptoms for assessment

**Request Body:**
```json
{
  "symptoms": "Chest pain and shortness of breath",
  "patient_info": {
    "age": "45",
    "medical_history": "Hypertension, diabetes"
  }
}
```

**Response:**
```json
{
  "assessment": "Assessment result...",
  "severity": "URGENT",
  "recommendations": ["Call 911", "Sit down and rest"]
}
```

## Environment Variables

### Backend (.env)
- `OPENAI_API_KEY` - Your OpenAI API key
- `ENVIRONMENT` - Development or production
- `DATABASE_URL` - Database connection string
- `API_PORT` - Port for API server (default: 8000)

## Development

### Running Both Servers

Terminal 1 (Backend):
```bash
cd backend
python main.py
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### Building for Production

Backend:
```bash
# No build needed, deploy main.py with dependencies
```

Frontend:
```bash
cd frontend
npm run build
# Output in dist/
```

## Technologies Used

- **Backend**: FastAPI, Python, OpenAI API
- **Frontend**: React 18, Vite, Axios
- **Styling**: CSS3
- **API Communication**: REST

## Future Enhancements

- [ ] Database integration for patient history
- [ ] Multi-language support
- [ ] Mobile app (React Native)
- [ ] Real-time emergency alerts
- [ ] Integration with emergency services
- [ ] Video consultation support
- [ ] Offline mode for critical information
- [ ] User authentication and profiles
- [ ] Medical professional dashboard

## Security Considerations

1. **API Key Protection**: Store OpenAI API key securely in environment variables
2. **CORS**: Configured for localhost development; update for production
3. **Input Validation**: Always validate user inputs
4. **Data Privacy**: Don't store sensitive patient data without proper security

## Support & Contributing

For issues or contributions, please refer to the documentation in each module's README.

## License

This project is provided as-is for educational and emergency assistance purposes.

## Disclaimer

This tool is NOT a substitute for professional medical care. In any emergency:
- **Call 911** (or your local emergency number)
- Seek immediate professional medical attention
- Do not rely solely on AI guidance for medical decisions

Last Updated: January 2026
