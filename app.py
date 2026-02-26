from flask import Flask, request
import asyncio
import random
import edge_tts
from edge_tts import VoicesManager

app = Flask(__name__)

@app.route('/', methods=["GET"])
def generate_voice():
    llm_response = request.args.get("llmResponseString")
    return asyncio.run(generateVoice(llm_response))

PATH = "../voiceOutput/"
OUTPUT_FILE = "output.mp3"
VOICE = "en-GB-SoniaNeural"

async def generateVoice(llmResponseString):
    """Main function"""
    voices = await VoicesManager.create()
    communicate = edge_tts.Communicate(llmResponseString, VOICE)
    await communicate.save(PATH + OUTPUT_FILE)
    return OUTPUT_FILE

if __name__ == '__main__':
    app.run(debug=True)
