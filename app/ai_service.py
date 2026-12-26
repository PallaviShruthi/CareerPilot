from huggingface_hub import InferenceClient

MODEL = "hf.co/bartowski/Llama-3.2-3B-Instruct-GGUF:Q4_K_M"
SYSTEM = ("You are CareerPilot, a placement mentor for engineering students. "
          "Answer briefly and practically in plain text, without Markdown. "
          "Say when you are unsure. Never invent company hiring rules.")

def ask_mentor(history, context):
    client = InferenceClient(base_url="http://localhost:11434/v1/",
                             api_key="ollama", timeout=300)
    messages = [{"role": "system", "content": f"{SYSTEM} {context}"}] + history
    reply = client.chat.completions.create(
        model=MODEL, messages=messages, max_tokens=500)
    return reply.choices[0].message.content