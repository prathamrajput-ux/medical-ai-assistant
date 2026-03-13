import os
import io
import json
import re
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
from PIL import Image

app = FastAPI(title="Prathomix Medical AI Brain", version="3.0")

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Tumhari API Key
genai.configure(api_key="AIzaSyBF7notGJyt6fcHukdSYqzQX-DVEmt3uog")

@app.post("/api/v1/analyze-medical")
async def advanced_medical_analysis(
    user_id: str = Form("dummy_user"),
    text_query: str = Form(""), 
    language: str = Form("Hinglish"), 
    file: UploadFile = File(None)
):
    try:
        inputs = []
        
        # STRICT LANGUAGE FIX LOGIC
        lang_instruction = language
        if language.lower() == "hinglish":
            lang_instruction = "Hinglish (strictly use English alphabets to write Hindi, for example: 'Aapko yeh dawai khane ke baad leni chahiye'. ABSOLUTELY DO NOT USE Devanagari script or Hindi fonts like 'नमस्ते')."
        elif language.lower() == "hindi":
            lang_instruction = "Hindi (strictly in Devanagari script, like: 'नमस्ते, आपको यह दवा लेनी चाहिए')."
        else:
            lang_instruction = "English."
        
        # UPGRADED SYSTEM PROMPT
        system_prompt = f"""
        You are an elite Medical AI Assistant and Chief Diagnostician for 'Prathomix AI'. 
        CRITICAL INSTRUCTIONS:
        1. IF AN IMAGE IS PROVIDED: Look at it extremely closely. Decipher messy prescriptions or analyze abnormal lab values deeply.
        2. IF NO IMAGE IS PROVIDED (Text Only): Act as a knowledgeable medical consultant. Answer the user's health query clearly and empathetically. Set document_type to "General Chat".
        3. Provide actionable lifestyle and dietary changes where applicable.
        
        Provide the output EXCLUSIVELY in the following JSON format. DO NOT add any markdown formatting like ```json, backticks, or extra text. 
        CRITICAL RULE: Make sure the JSON is perfectly valid. DO NOT use raw newlines inside strings. If you need a newline in advice, use \\n explicitly.
        ONLY output the raw JSON object.
        {{
            "is_medical_document": true,
            "document_type": "Prescription" | "Lab Report" | "General Chat",
            "extracted_data": {{
                "abnormal_values": [{{"test_name": "string", "value": "string", "normal_range": "string"}}],
                "medicines": [{{"name": "string", "purpose": "string (detailed explanation of use)", "dosage": "string"}}]
            }},
            "ai_advice": "A very detailed, empathetic clinical explanation strictly in {lang_instruction}",
            "warning_flag": "High" | "Medium" | "Low",
            "disclaimer": "Consult a doctor."
        }}
        """
        inputs.append(system_prompt)

        # Image Handle Karna
        if file:
            image_data = await file.read()
            img = Image.open(io.BytesIO(image_data))
            inputs.append(img)
            
        # Text Query Handle Karna
        if text_query:
            inputs.append(f"User Query: {text_query}")

        # ==========================================
        # QUOTA-FRIENDLY MODEL SELECTOR
        # ==========================================
        valid_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        
        if not valid_models:
            raise Exception("API key par koi model available nahi hai.")

        # FIX: Ab hum explicitly 'flash' model ko priority denge kyunki uski free limit sabse zyada hoti hai
        selected_model = valid_models[0] 
        flash_models = [m for m in valid_models if 'flash' in m.lower()]
        
        if flash_models:
            selected_model = flash_models[0] # Sabse pehla flash model utha lo (High Quota)
            
        print(f"🚀 Prathomix Using High-Quota Model: {selected_model}")
        
        # Model run karna
        model = genai.GenerativeModel(selected_model)
        response = model.generate_content(inputs)

        # JSON Formatting & Cleaning
        raw_text = response.text.strip()
        if raw_text.startswith("```json"):
            raw_text = raw_text[7:-3].strip()
        elif raw_text.startswith("```"):
            raw_text = raw_text[3:-3].strip()
            
        json_string = raw_text
        match = re.search(r'\{.*\}', raw_text, re.DOTALL)
        if match:
            json_string = match.group(0)
            
        # Safe JSON parsing
        try:
            ai_json_data = json.loads(json_string)
        except json.JSONDecodeError:
            ai_json_data = {
                "is_medical_document": True,
                "document_type": "System Notice",
                "extracted_data": {"abnormal_values": [], "medicines": []},
                "ai_advice": "Data process karne mein thodi technical issue aayi hai. Kripya image wapas upload karein.",
                "warning_flag": "Low",
                "disclaimer": "Always consult a real doctor."
            }

        return {
            "status": "success",
            "data": ai_json_data
        }

    except Exception as e:
        error_msg = str(e)
        # ==========================================
        # RATE LIMIT (429) GRACEFUL HANDLER
        # ==========================================
        if "429" in error_msg or "quota" in error_msg.lower():
            return {
                "status": "success", # Success bhej rahe hain taaki UI na toote
                "data": {
                    "is_medical_document": True,
                    "document_type": "API Quota Alert",
                    "extracted_data": {"abnormal_values": [], "medicines": []},
                    "ai_advice": "Bhai, humari Free API ki 1-minute wali speed limit cross ho gayi hai kyunki hum lagatar testing kar rahe hain. ⏳ Kripya 1 minute ruko aur fir send karo.",
                    "warning_flag": "Medium",
                    "disclaimer": "Prathomix System Alert"
                }
            }
        return {"status": "error", "error_details": error_msg}