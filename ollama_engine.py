import requests

def generate_ai_reply(query, context):
    prompt = f"""
You are a professional email assistant.

Context:
{context}

User Query:
{query}

Write a helpful reply:
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        data = response.json()
        print("DEBUG:", data)

        if "response" in data and data["response"].strip():
            return data["response"]

        if "error" in data:
            return f"Ollama Error: {data['error']}"

        return None

    except Exception as e:
        print("Ollama Exception:", e)
        return None