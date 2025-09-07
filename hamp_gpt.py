import ollama
import json

# Función de prueba
def funcion_prueba(valor1, valor2):
    return f"Función ejecutada con valores: {valor1} y {valor2}"

# Mensaje del usuario
mensaje_usuario = "ejecuta una función con valores 10 y 20"

# Mensaje al modelo indicando cómo "llamar funciones"
response = ollama.chat(model='llama2', messages=[
    {
        'role': 'system',
        'content': (
            "Eres un asistente. "
            "Si quieres ejecutar una función, responde en JSON con este formato exacto: "
            '{"function":"funcion_prueba","args":[valor1, valor2]} '
            "Si no necesitas ejecutar función, responde normalmente en 'content'."
        )
    },
    {'role': 'user', 'content': mensaje_usuario}
])

# Verificar si el usuario indicó ejecutar función
if "ejecuta función" in mensaje_usuario.lower() or "llama a función" in mensaje_usuario.lower():
    # Intentar interpretar JSON
    try:
        data = json.loads(response['message']['content'])
        if 'function' in data:
            func_name = data['function']
            args = data.get('args', [])

            # Manejar posibles alias de nombres que devuelva el modelo
            if func_name in ['funcion_prueba', 'prueba']:
                resultado = funcion_prueba(*args)
                print("Resultado de la función:", resultado)
            else:
                print("Función desconocida:", func_name)
        else:
            print("Respuesta del modelo:", data.get('content', response['message']['content']))
    except json.JSONDecodeError:
        print("Respuesta del modelo:", response['message']['content'])
else:
    # Si el usuario no pidió ejecutar función, solo mostrar respuesta
    print("Respuesta del modelo:", response['message']['content'])
