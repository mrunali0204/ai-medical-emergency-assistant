import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [symptoms, setSymptoms] = useState('');
  const [patientInfo, setPatientInfo] = useState({
    age: '',
    medicalHistory: ''
  });
  const [assessment, setAssessment] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      const response = await axios.post('http://localhost:8000/api/assess', {
        symptoms,
        patient_info: {
          age: patientInfo.age,
          medical_history: patientInfo.medicalHistory
        }
      });
      
      setAssessment(response.data.assessment);
    } catch (error) {
      setAssessment('Error: Unable to process assessment. Please try again.');
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>AI Medical Emergency Assistant</h1>
        <p>Emergency Medical Guidance & Triage</p>
      </header>

      <main className="app-main">
        <div className="assessment-section">
          <form onSubmit={handleSubmit} className="assessment-form">
            <div className="form-group">
              <label htmlFor="age">Patient Age:</label>
              <input
                type="number"
                id="age"
                value={patientInfo.age}
                onChange={(e) => setPatientInfo({...patientInfo, age: e.target.value})}
                placeholder="Enter age"
              />
            </div>

            <div className="form-group">
              <label htmlFor="medical-history">Medical History:</label>
              <input
                type="text"
                id="medical-history"
                value={patientInfo.medicalHistory}
                onChange={(e) => setPatientInfo({...patientInfo, medicalHistory: e.target.value})}
                placeholder="Enter relevant medical history"
              />
            </div>

            <div className="form-group">
              <label htmlFor="symptoms">Describe Symptoms:</label>
              <textarea
                id="symptoms"
                value={symptoms}
                onChange={(e) => setSymptoms(e.target.value)}
                placeholder="Describe the emergency symptoms in detail..."
                rows="6"
              />
            </div>

            <button type="submit" disabled={loading} className="submit-btn">
              {loading ? 'Assessing...' : 'Get Emergency Assessment'}
            </button>
          </form>
        </div>

        {assessment && (
          <div className="assessment-result">
            <h2>Assessment Result</h2>
            <div className="result-content">
              {assessment}
            </div>
            <div className="warning-box">
              <strong>⚠️ Important:</strong> This is AI-generated guidance only. 
              Always seek professional medical help in emergencies.
            </div>
          </div>
        )}
      </main>

      <footer className="app-footer">
        <p>&copy; 2026 AI Medical Emergency Assistant | Always seek professional medical care</p>
      </footer>
    </div>
  );
}

export default App;
