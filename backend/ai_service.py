"""
AI Service Module
Handles integration with OpenAI API for medical guidance
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class MedicalAIService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-3.5-turbo"
    
    def assess_emergency(self, symptoms: str, patient_info: dict) -> dict:
        """
        Assess emergency based on symptoms and patient information
        """
        prompt = self._build_assessment_prompt(symptoms, patient_info)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are a professional medical emergency triage assistant. 
Your responsibilities:
1. Evaluate symptoms objectively based on medical knowledge
2. Classify severity as: CRITICAL, URGENT, or NON-URGENT
3. Provide clear, actionable emergency guidance
4. ALWAYS recommend seeking professional medical help
5. Be empathetic but direct in your recommendations
6. Include specific action steps (e.g., call 911, position body, use medications if applicable)

CRITICAL - Life-threatening emergency requiring immediate 911 call
URGENT - Serious condition requiring prompt medical attention  
NON-URGENT - Can be handled in urgent care or scheduled visit"""
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            return {
                "assessment": response.choices[0].message.content,
                "success": True
            }
        except Exception as e:
            return {
                "assessment": f"Error: {str(e)}",
                "success": False
            }
    
    def _build_assessment_prompt(self, symptoms: str, patient_info: dict) -> str:
        """Build prompt for AI assessment"""
        age = patient_info.get("age", "unknown")
        medical_history = patient_info.get("medical_history", "none")
        
        return f"""
        Patient Age: {age}
        Medical History: {medical_history}
        Current Symptoms: {symptoms}
        
        Please provide:
        1. Initial severity assessment
        2. Potential conditions to consider
        3. Immediate action recommendations
        4. When to seek emergency care
        """
