"""
Healthcare Chatbot — FastAPI Backend
A simple Q&A chatbot that answers common health-related questions
using keyword matching against a curated knowledge base.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Healthcare Chatbot API", version="1.0.0")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


# ---------------------------------------------------------------------------
# Healthcare knowledge base — keyword → response mapping
# ---------------------------------------------------------------------------
HEALTH_KB: list[dict] = [
    {
        "keywords": ["headache", "head pain", "migraine"],
        "response": (
            "Headaches can be caused by stress, dehydration, lack of sleep, or eye strain. "
            "Try resting in a quiet, dark room, staying hydrated, and taking an over-the-counter "
            "pain reliever like acetaminophen or ibuprofen. If headaches are severe, frequent, or "
            "accompanied by vision changes, please consult a doctor."
        ),
    },
    {
        "keywords": ["fever", "high temperature", "temperature"],
        "response": (
            "A fever is usually a sign that your body is fighting an infection. Stay hydrated, "
            "rest, and take acetaminophen or ibuprofen to reduce the temperature. Seek medical "
            "attention if the fever exceeds 103°F (39.4°C), lasts more than 3 days, or is "
            "accompanied by severe symptoms like difficulty breathing or chest pain."
        ),
    },
    {
        "keywords": ["cold", "common cold", "runny nose", "sneezing", "stuffy nose"],
        "response": (
            "The common cold is a viral infection of the upper respiratory tract. Rest, drink "
            "plenty of fluids, and use over-the-counter decongestants or saline nasal spray. "
            "Most colds resolve within 7-10 days. See a doctor if symptoms worsen or last longer."
        ),
    },
    {
        "keywords": ["cough", "coughing"],
        "response": (
            "Coughs can be caused by colds, allergies, asthma, or infections. Stay hydrated, "
            "use honey (for adults), and try cough drops or an OTC cough suppressant. If the "
            "cough persists for more than 3 weeks, produces blood, or is accompanied by fever, "
            "please see a doctor."
        ),
    },
    {
        "keywords": ["diabetes", "blood sugar", "insulin"],
        "response": (
            "Diabetes is a chronic condition where the body cannot properly regulate blood sugar. "
            "Type 1 diabetes is autoimmune; Type 2 is often linked to lifestyle factors. Management "
            "includes monitoring blood sugar, a healthy diet, regular exercise, and medications or "
            "insulin as prescribed. Regular check-ups with your healthcare provider are essential."
        ),
    },
    {
        "keywords": ["blood pressure", "hypertension", "bp"],
        "response": (
            "High blood pressure (hypertension) increases the risk of heart disease and stroke. "
            "Maintain a healthy weight, reduce salt intake, exercise regularly, limit alcohol, "
            "and manage stress. Medications may be prescribed by your doctor. Regular monitoring "
            "is important — normal BP is around 120/80 mmHg."
        ),
    },
    {
        "keywords": ["stomach", "stomach ache", "abdominal pain", "belly pain", "nausea"],
        "response": (
            "Stomach aches can result from indigestion, gas, food intolerance, or infections. "
            "Try eating bland foods, staying hydrated, and avoiding spicy or fatty meals. If "
            "pain is severe, persistent, or accompanied by vomiting blood or high fever, seek "
            "immediate medical attention."
        ),
    },
    {
        "keywords": ["allergy", "allergies", "allergic", "itching", "rash"],
        "response": (
            "Allergies occur when the immune system reacts to substances like pollen, dust, "
            "pet dander, or certain foods. Antihistamines can help relieve symptoms. Avoid known "
            "triggers, keep your environment clean, and consult an allergist for severe or "
            "persistent allergies."
        ),
    },
    {
        "keywords": ["anxiety", "stress", "worried", "panic"],
        "response": (
            "Anxiety and stress are common but manageable. Try deep breathing exercises, "
            "meditation, regular physical activity, and adequate sleep. Limit caffeine and "
            "alcohol. If anxiety interferes with daily life, consider speaking with a mental "
            "health professional — therapy and medications can be very effective."
        ),
    },
    {
        "keywords": ["depression", "sad", "depressed", "hopeless"],
        "response": (
            "Depression is a serious but treatable condition. Symptoms include persistent sadness, "
            "loss of interest, fatigue, and changes in sleep or appetite. Please reach out to a "
            "mental health professional. Treatment typically involves therapy, medication, or both. "
            "You are not alone — help is available."
        ),
    },
    {
        "keywords": ["back pain", "backache", "lower back"],
        "response": (
            "Back pain is very common and can be caused by poor posture, muscle strain, or "
            "underlying conditions. Apply heat or ice, do gentle stretches, and take OTC pain "
            "relievers. Maintain good posture and strengthen your core muscles. See a doctor if "
            "pain is severe, radiates down your legs, or lasts more than a few weeks."
        ),
    },
    {
        "keywords": ["sleep", "insomnia", "can't sleep", "sleeping"],
        "response": (
            "Good sleep hygiene is essential: stick to a regular schedule, keep your room dark "
            "and cool, avoid screens before bed, and limit caffeine in the afternoon. If insomnia "
            "persists for more than a few weeks, consult your doctor — underlying conditions or "
            "sleep disorders may need treatment."
        ),
    },
    {
        "keywords": ["diet", "nutrition", "healthy eating", "weight loss", "weight"],
        "response": (
            "A balanced diet includes fruits, vegetables, whole grains, lean proteins, and healthy "
            "fats. Stay hydrated with water, limit processed foods and added sugars. For weight "
            "management, focus on portion control and regular physical activity. Consult a "
            "nutritionist for a personalised plan."
        ),
    },
    {
        "keywords": ["exercise", "workout", "fitness", "physical activity"],
        "response": (
            "Adults should aim for at least 150 minutes of moderate aerobic activity or 75 minutes "
            "of vigorous activity per week, plus strength training twice a week. Start slowly if "
            "you're new to exercise, and choose activities you enjoy. Always warm up and cool down "
            "to prevent injuries."
        ),
    },
    {
        "keywords": ["covid", "coronavirus", "corona"],
        "response": (
            "COVID-19 symptoms include fever, cough, fatigue, and loss of taste or smell. "
            "Isolate if you test positive, stay hydrated, rest, and monitor your symptoms. "
            "Seek emergency care if you experience difficulty breathing, chest pain, or confusion. "
            "Stay up to date with vaccinations as recommended by health authorities."
        ),
    },
    {
        "keywords": ["vitamin", "supplements", "deficiency"],
        "response": (
            "Common vitamin deficiencies include Vitamin D, B12, and iron. Symptoms may include "
            "fatigue, weakness, and mood changes. A balanced diet usually provides needed nutrients, "
            "but supplements may be recommended by your doctor based on blood tests. Don't self-"
            "prescribe high-dose supplements."
        ),
    },
    {
        "keywords": ["heart", "chest pain", "palpitation", "heart attack"],
        "response": (
            "Chest pain or heart palpitations should always be taken seriously. If you experience "
            "sudden chest pain, shortness of breath, pain radiating to the arm or jaw, or "
            "dizziness — call emergency services immediately. For occasional palpitations, reduce "
            "caffeine and stress, and see your doctor for evaluation."
        ),
    },
    {
        "keywords": ["pregnancy", "pregnant", "prenatal"],
        "response": (
            "During pregnancy, take prenatal vitamins (especially folic acid), eat a balanced diet, "
            "stay active with doctor-approved exercises, and attend all prenatal appointments. "
            "Avoid alcohol, smoking, and certain medications. Contact your healthcare provider if "
            "you experience unusual symptoms like bleeding or severe pain."
        ),
    },
    {
        "keywords": ["first aid", "wound", "cut", "burn", "injury"],
        "response": (
            "For minor cuts: clean the wound with water, apply antibiotic ointment, and cover with "
            "a bandage. For minor burns: cool under running water for 10-20 minutes. For any "
            "serious injury, deep wound, or burn — seek immediate medical attention. Keep your "
            "tetanus vaccination up to date."
        ),
    },
    {
        "keywords": ["hello", "hi", "hey", "good morning", "good evening"],
        "response": (
            "Hello! 👋 I'm your Healthcare Assistant. I can help answer questions about common "
            "symptoms, conditions, nutrition, mental health, and general wellness. How can I "
            "help you today?"
        ),
    },
    {
        "keywords": ["thank", "thanks", "thank you"],
        "response": (
            "You're welcome! 😊 Remember, I provide general health information only. Always "
            "consult a qualified healthcare professional for medical advice. Stay healthy!"
        ),
    },
    {
        "keywords": ["bye", "goodbye", "see you"],
        "response": (
            "Goodbye! Take care of your health. 💙 Don't hesitate to come back if you have "
            "more questions. Stay safe and healthy!"
        ),
    },
]

DEFAULT_RESPONSE = (
    "I'm not sure I understand your question. I can help with topics like headaches, "
    "fever, cold & cough, diabetes, blood pressure, allergies, mental health, diet, "
    "exercise, sleep, pregnancy, first aid, and more. Could you please rephrase or "
    "ask about one of these topics?"
)


def find_answer(user_message: str) -> str:
    """Match the user message against the knowledge base using keyword search."""
    text = user_message.lower().strip()
    for entry in HEALTH_KB:
        for keyword in entry["keywords"]:
            if keyword in text:
                return entry["response"]
    return DEFAULT_RESPONSE


# ---------------------------------------------------------------------------
# API Endpoints
# ---------------------------------------------------------------------------

@app.get("/")
async def root():
    return {"status": "ok", "message": "Healthcare Chatbot API is running 🏥"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Process a user message and return a healthcare-related response."""
    reply = find_answer(request.message)
    return ChatResponse(reply=reply)
