from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "My Jarvis"
    }
)

response = client.chat.completions.create(
    model="openai/gpt-4o",
    messages=[
        {"role": "user", "content": "Hi"}
    ],
    max_tokens=500
)

print(response.choices[0].message.content)
