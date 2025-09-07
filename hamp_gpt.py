import ollama

response = ollama.chat(model='llama2', messages=[
  {'role': 'user', 'content': 'Explícame Odoo en pocas palabras'}
])

print(response['message']['content'])
