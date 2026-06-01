from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None

    if request.method == "POST":
        plataforma = request.form["plataforma"]
        tipo_contenido = request.form["tipo_contenido"]
        frecuencia = request.form["frecuencia"]
        duracion = request.form["duracion"]
        tendencias = request.form["tendencias"]

        # Puntaje base de la simulación
        puntaje = 1000

        # Evaluación por plataforma
        if plataforma == "TikTok":
            puntaje += 950
        elif plataforma == "Instagram":
            puntaje += 850
        elif plataforma == "YouTube":
            puntaje += 650
        elif plataforma == "Facebook":
            puntaje += 450

        # Evaluación por tipo de contenido
        if tipo_contenido == "Video corto":
            puntaje += 1100
        elif tipo_contenido == "Carrusel":
            puntaje += 700
        elif tipo_contenido == "Imagen o fotografía":
            puntaje += 550
        elif tipo_contenido == "Historia":
            puntaje += 450
        elif tipo_contenido == "Publicación informativa":
            puntaje += 400

        # Evaluación por frecuencia
        if frecuencia == "Todos los días":
            puntaje += 850
        elif frecuencia == "3 a 4 veces por semana":
            puntaje += 650
        elif frecuencia == "1 o 2 veces por semana":
            puntaje += 350
        elif frecuencia == "Casi nunca":
            puntaje -= 250

        # Evaluación por duración
        if duracion == "Corta":
            puntaje += 500
        elif duracion == "Media":
            puntaje += 300
        elif duracion == "Larga":
            puntaje += 100

        # Evaluación por tendencias
        if tendencias == "Sí":
            puntaje += 750
        else:
            puntaje -= 150

        # Resultados simulados
        alcance = puntaje * 3
        visualizaciones = puntaje * 2
        likes = int(puntaje * 0.36)
        comentarios = int(puntaje * 0.09)
        compartidos = int(puntaje * 0.06)

        # Nivel de engagement
        if puntaje >= 4300:
            nivel = "Alto"
            porcentaje = 88
            recomendacion = "La estrategia muestra un alto potencial. Se recomienda mantener el formato elegido, usar tendencias y publicar con constancia."
        elif puntaje >= 2700:
            nivel = "Medio"
            porcentaje = 62
            recomendacion = "La estrategia puede funcionar, pero se recomienda reforzar el tipo de contenido, aumentar la frecuencia o aprovechar tendencias."
        else:
            nivel = "Bajo"
            porcentaje = 38
            recomendacion = "La estrategia necesita mejorar. Se recomienda usar videos cortos, publicar con mayor frecuencia y aprovechar tendencias actuales."

        resultado = {
            "plataforma": plataforma,
            "tipo_contenido": tipo_contenido,
            "frecuencia": frecuencia,
            "duracion": duracion,
            "tendencias": tendencias,
            "alcance": alcance,
            "visualizaciones": visualizaciones,
            "likes": likes,
            "comentarios": comentarios,
            "compartidos": compartidos,
            "nivel": nivel,
            "porcentaje": porcentaje,
            "recomendacion": recomendacion
        }

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)