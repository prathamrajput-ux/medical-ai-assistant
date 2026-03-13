<div align="center">
<h1>🩺 Medical AI ASSISTANT </h1>
<p><b>Your Personal AI-Powered Medical Diagnostician</b></p>
</div>

👋 Hey there! Welcome to Medical AI ASSISTANT.

Ever looked at a doctor's prescription and wondered what those squiggly lines mean? Or stared at a complex blood report, googling every single term to figure out if you're okay? 






Medical AI ASSISTANT is built to solve exactly this problem. It is an advanced, multilingual Medical AI assistant that acts as a bridge between complex medical jargon and a common man's understanding.

✨ What makes it special? (Features)

🧠 Smart Vision Engine: Upload a picture of a messy prescription or a lab report. The AI meticulously extracts the medicines, dosages, and abnormal values using Google's powerful Gemini Vision models. 





🗣️ The "Bhai" Language (Hinglish): Medical advice shouldn't sound like a textbook. Prathomix can explain your reports in pure English, pure Hindi, or our very own Hinglish (using English alphabets to speak Hindi), making it incredibly natural to read. 





🎨 Ultra-Premium UI: Built with a beautiful, responsive Glassmorphism design. It includes live typing animations, a high-contrast mode for better accessibility, and a seamless Dark/Light theme toggle. 





📄 Instant PDF Export: Discussed your health with the AI? Click one button to download the entire analysis as a neatly formatted PDF for your personal records or to share with your actual doctor. 





🛡️ Bulletproof Backend: Features a smart auto-fallback engine. If an API rate limit is hit (Error 429) or a specific model isn't available (Error 404), the system gracefully switches to a backup model without crashing the app.

🛠️ Tech Stack Built On

Backend: Python, FastAPI, Uvicorn

AI Engine: Google Generative AI (Gemini 1.5 Pro & Flash)

Frontend: HTML5, CSS3 (Custom Variables & Glassmorphism), Vanilla JavaScript

Utilities: HTML2PDF.js, FontAwesome (Inline SVGs)

🚀 How to Run this Locally?

Want to test Medical AI ASSISTANT on your own machine? It's super easy:

Step 1: Clone this repository to your local machine. 




Step 2: Install the required Python dependencies by running: 




pip install fastapi uvicorn google-generativeai pillow python-multipart 






Step 3: Open main.py and replace the placeholder API key with your own Google Gemini API key. 






Step 4: Start the backend server by running: 




uvicorn main:app --reload 






Step 5: Simply open the index.html file in your favorite browser. No complex frontend setup required!

⚠️ Disclaimer

Prathomix AI is a technological demonstration of LLMs in healthcare. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider with any questions you may have regarding a medical condition.

<div align="center">
<p>Built with ❤️ and a vision for the future of AI healthcare by <b>Pratham Kumar Singh</b>.</p>
</div>
