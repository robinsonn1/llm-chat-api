from fastapi import FastAPI, Request
from fastapi.responses import Response
from dotenv import load_dotenv
import os

from openai import OpenAI
from twilio.twiml.messaging_response import MessagingResponse

# Load environment variables
load_dotenv()

# Initialize FastAPI
app = FastAPI()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/")
def root():
    return {"message": "SMS AI Bot is running 🚀"}

@app.post("/sms")
async def sms_reply(request: Request):
    form = await request.form()
    incoming_msg = form.get("Body")

    print(f"Incoming message: {incoming_msg}")

    try:
        # Send message to OpenAI
        ai_response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"Reply concisely and helpfully: {incoming_msg}"
        )

        reply_text = ai_response.output[0].content[0].text

    except Exception as e:
        print(f"Error: {e}")
        reply_text = "Sorry, something went wrong 🤖"

    # Create Twilio response
    twilio_resp = MessagingResponse()
    twilio_resp.message(reply_text)

    return Response(content=str(twilio_resp), media_type="application/xml")