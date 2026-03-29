# from fastapi import FastAPI, UploadFile, File
# from fastapi.responses import FileResponse
# import shutil
# import uuid
# import os
# import shutil
# import whisper
# from fastapi import FastAPI, UploadFile, File, Form
# from deep_translator import GoogleTranslator
# from gtts import gTTS
# import base64
# import requests
# from TTS.api import TTS
# from deep_translator import GoogleTranslator

# app = FastAPI()

# # Load Whisper model (Base is fast and accurate enough)
# model = whisper.load_model("base")

# # tts = TTS(model_name="tts_models/multilingual/multi-dataset/your_tts", progress_bar=False)

# @app.post("/process")
# async def process_audio(file: UploadFile = File(...), target_lang: str = Form(...)):
#     # 1. Save uploaded file temporarily
#     temp_filename = f"temp_{file.filename}"
#     with open(temp_filename, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)

#     # 2. STT: Speech to Text
#     result = model.transcribe(temp_filename)
#     original_text = result['text']

#     # 3. Translation
#     # Map selection to google codes
#     lang_map = {"Hindi": "hi", "Kannada": "kn", "English": "en"}
#     dest_code = lang_map.get(target_lang, "en")
    
#     translated_text = GoogleTranslator(source='auto', target=dest_code).translate(original_text)

#     # 4. TTS: Text to Speech
#     tts = gTTS(text=translated_text, lang=dest_code)
#     output_audio = "output.mp3"
#     tts.save(output_audio)

#     # 5. Encode audio to Base64 to send back to React
#     with open(output_audio, "rb") as audio_file:
#         audio_base64 = base64.b64encode(audio_file.read()).decode('utf-8')

#     # Cleanup
#     os.remove(temp_filename)
#     os.remove(output_audio)

#     return {
#         "originalText": original_text,
#         "translatedText": translated_text,
#         "audio": audio_base64
#     }




# # @app.post("/process-audio")
# # async def process_audio(file: UploadFile = File(...)):
# #     try:
# #         input_path = f"input_{uuid.uuid4()}.wav"
# #         output_path = f"output_{uuid.uuid4()}.mp3"

# #         # Save file
# #         with open(input_path, "wb") as buffer:
# #             content = await file.read()
# #             buffer.write(content)

# #         print("🎤 Audio received")

# #         # 🧠 Speech to Text
# #         result = model.transcribe(input_path)
# #         text = result["text"]

# #         print("📝 Transcribed:", text)

# #         # 🌍 Simple Translation (Demo: Hindi → English)
# #         # (abhi basic mapping, baad me AI translation add karenge)
# #         translated_text = text  # same rakha for now

# #         print("🌍 Translated:", translated_text)

# #         # 🔊 Text to Speech
# #         tts = gTTS(text=translated_text, lang="en")
# #         tts.save(output_path)

# #         return FileResponse(output_path, media_type="audio/mpeg")

# #     except Exception as e:
# #         print("ERROR:", str(e))
# #         return {"error": str(e)}


# @app.post("/process-audio")
# async def process_audio(file: UploadFile = File(...)):
#     try:
#         input_path = f"input_{uuid.uuid4()}.wav"
#         output_path = f"output_{uuid.uuid4()}.mp3"

#         # Save file
#         with open(input_path, "wb") as f:
#             f.write(await file.read())

#         print("🎤 Audio received")

#         # 🧠 Speech → Text
#         result = model.transcribe(input_path)
#         text = result["text"]
#         print("📝 Text:", text)

#         # 🌍 Translation (REAL)
#         translated_text = GoogleTranslator(source='auto', target='en').translate(text)
#         print("🌍 Translated:", translated_text)

#         # 🔊 Text → Speech
#         tts = gTTS(text=translated_text, lang="en")
#         tts.save(output_path)

#         # Convert audio to base64
#         with open(output_path, "rb") as audio_file:
#             audio_base64 = base64.b64encode(audio_file.read()).decode('utf-8')

#         # Cleanup
#         os.remove(input_path)
#         os.remove(output_path)

#         return {
#             "originalText": text,
#             "translatedText": translated_text,
#             "audio": audio_base64
#         }

#     except Exception as e:
#         print("❌ ERROR:", str(e))
#         return {"error": str(e)}

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)




from fastapi import FastAPI, UploadFile, File
import whisper
import uuid
import os
import base64
from deep_translator import GoogleTranslator
from gtts import gTTS

app = FastAPI()

# Load Whisper model
model = whisper.load_model("base")

@app.post("/process-audio")
async def process_audio(file: UploadFile = File(...)):
    try:
        input_path = f"input_{uuid.uuid4()}.wav"
        output_path = f"output_{uuid.uuid4()}.mp3"

        # Save file
        with open(input_path, "wb") as f:
            f.write(await file.read())

        print("🎤 Audio received")

        # 🧠 Speech → Text
        result = model.transcribe(input_path, language="hi")

        text = result["text"]
        print("📝 Text:", text)

        # 🌍 Translation (REAL)
        translated_text = GoogleTranslator(source='auto', target='en').translate(text)
        print("🌍 Translated:", translated_text)

        # 🔊 Text → Speech
        tts = gTTS(text=translated_text, lang="en")
        tts.save(output_path)

        # Convert audio to base64
        with open(output_path, "rb") as audio_file:
            audio_base64 = base64.b64encode(audio_file.read()).decode('utf-8')

        # Cleanup
        os.remove(input_path)
        os.remove(output_path)

        return {
            "originalText": text,
            "translatedText": translated_text,
            "audio": audio_base64
        }

    except Exception as e:
        print("❌ ERROR:", str(e))
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


