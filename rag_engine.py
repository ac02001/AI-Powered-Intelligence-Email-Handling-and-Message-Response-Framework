from ollama_engine import generate_ai_reply

def get_rag_reply(query, df):
    context = ""

    for _, row in df.iterrows():
        if row['keyword'].lower() in query.lower():
            context += row['reply'] + "\n"

    return generate_ai_reply(query, context)