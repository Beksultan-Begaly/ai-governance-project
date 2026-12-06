
import os
from dotenv import load_dotenv
from openai import OpenAI

from app.privacy import mask_pii
from app.human_review import review_request
from app.audit_logger import log_event

load_dotenv()

client = None

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("AI Chatbot with Governance started!")
print("Responses are AI-generated. Type 'quit' to stop.")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["quit", "exit"]:
        print("Chat ended.")
        break

    log_event("USER_REQUEST_RECEIVED")

    # PII Protection
    safe_input = mask_pii(user_input)

    if safe_input != user_input:
        log_event("PII_MASKED")
        log_event("GOVERNANCE_CONTROL_TRIGGERED")
        print("Protected input:", safe_input)

    # Human Oversight
    review = review_request(safe_input)

    if review["status"] == "PENDING_REVIEW":
        log_event("HUMAN_REVIEW_REQUESTED")
        log_event("GOVERNANCE_CONTROL_TRIGGERED")
        print("Status:", review["status"])
        print(review["message"])
        continue

    # AI Response
    try:
        if client is None:
            client = OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=os.getenv("OPENROUTER_API_KEY")
            )

        response = client.chat.completions.create(
            model="nvidia/nemotron-3-super-120b-a12b:free",
            messages=messages + [
                {"role": "user", "content": safe_input}
            ]
        )

        reply = response.choices[0].message.content
        reply = mask_pii(reply or "")

        print("AI:", reply)
        log_event("AI_RESPONSE_GENERATED")

        messages.append({"role": "user", "content": safe_input})
        messages.append({"role": "assistant", "content": reply})

    except Exception:
        log_event("AI_REQUEST_FAILED")
        print("Error: AI service unavailable. Check API configuration.")
