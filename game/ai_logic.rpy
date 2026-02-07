init python:
    import json

    # --- CONFIGURATION ---
    AI_ENDPOINT = "http://localhost:11434/api/chat"
    AI_KEY = ""
    AI_MODEL = "llama3"

    def get_ai_response(history):
        """Sends the conversation history to the AI and returns the text response."""

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {AI_KEY}"
        }

        # Note: Ollama doesn't need the Authorization header
        if not AI_KEY:
            headers.pop("Authorization", None)

        payload = {
            "model": AI_MODEL,
            "messages": history,
            "stream": False
        }

        try:
            response = renpy.fetch(
                AI_ENDPOINT,
                method="POST",
                json=payload,
                headers=headers,
                timeout=15.0,
                result="json"
            )

            renpy.log(f"AI response: {response}")

            if "message" in response: # Ollama format
                return response["message"]["content"]
            return "I'm having trouble thinking right now..."

        except Exception as e:
            return f"Error ABCD: {str(e)}"
