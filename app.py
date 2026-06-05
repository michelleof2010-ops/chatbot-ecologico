import streamlit as st

st.title("🌱 Chatbot Ecológico")

pregunta = st.text_input("Escribe tu pregunta:")

if pregunta:

    texto = pregunta.lower()

    if "contaminacion" in texto:
        respuesta = """
La contaminación es la presencia de sustancias o residuos que dañan el medio ambiente.
Puede afectar el aire, el agua y el suelo, provocando problemas de salud en las personas,
daños a los ecosistemas y pérdida de biodiversidad. Reducir la contaminación es una tarea
que requiere la participación de gobiernos, empresas y ciudadanos.
"""

    elif "aire" in texto:
        respuesta = """
La contaminación del aire ocurre cuando gases y partículas nocivas se acumulan en la atmósfera.
Las principales causas son los vehículos, las fábricas y la quema de combustibles fósiles.
Puede provocar enfermedades respiratorias, afectar a los animales y contribuir al cambio climático.
"""

    elif "agua" in texto:
        respuesta = """
La contaminación del agua sucede cuando sustancias químicas, basura o desechos llegan a ríos,
lagos y océanos. Esto afecta a los seres vivos que dependen del agua y puede poner en riesgo
la salud humana. Ahorrar agua y evitar tirar residuos ayuda a proteger este recurso.
"""

    elif "suelo" in texto:
        respuesta = """
La contaminación del suelo se produce por la acumulación de basura, productos químicos y residuos.
Esto reduce la fertilidad de la tierra y puede afectar la agricultura y los ecosistemas.
El reciclaje y la correcta gestión de residuos ayudan a disminuir este problema.
"""

    elif "reciclar" in texto or "reciclaje" in texto:
        respuesta = """
El reciclaje consiste en transformar materiales usados en nuevos productos.
Gracias al reciclaje se reduce la cantidad de basura, se ahorran recursos naturales y se disminuye
la contaminación ambiental. Es una de las acciones más sencillas para cuidar el planeta.
"""

    elif "plastico" in texto:
        respuesta = """
El plástico es uno de los residuos más comunes en el mundo.
Muchos plásticos tardan cientos de años en degradarse y pueden terminar en océanos y ríos,
afectando a animales y ecosistemas. Reducir el uso de plásticos de un solo uso es fundamental.
"""

    elif "cambio climatico" in texto:
        respuesta = """
El cambio climático es la alteración de las condiciones climáticas del planeta debido principalmente
al aumento de gases de efecto invernadero. Esto provoca fenómenos como olas de calor, sequías,
inundaciones y cambios en los ecosistemas.
"""

    elif "medio ambiente" in texto:
        respuesta = """
El medio ambiente está formado por todos los elementos naturales que nos rodean, como el aire,
el agua, el suelo, las plantas y los animales. Cuidarlo es esencial para garantizar una buena
calidad de vida para las generaciones actuales y futuras.
"""

    else:
        respuesta = """
Lo siento, no tengo información suficiente sobre esa pregunta.
Prueba preguntando sobre contaminación, agua, aire, suelo, reciclaje,
plástico, cambio climático o medio ambiente.
"""

    st.write("### Respuesta:")
    st.write(respuesta)