# Diccionario con preguntas y respuestas
encuesta = {
    "¿Te gusta Python?": [],
    "¿Programas a diario?": []
}

# Función para registrar respuesta
def responder(pregunta, respuesta):
    if pregunta in encuesta:
        encuesta[pregunta].append(respuesta)
        return "Respuesta registrada"
    return "Pregunta inválida"

responder("¿Te gusta Python?","Sí")
responder("¿Te gusta Python?","No")
responder("¿Programas a diario?","Sí")

print("Resultados de encuesta:", encuesta)