from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    input="What are the weaknesses of a Fire and Fighting type Pokemon?"
)

print(response.output_text)