from flask import Flask, render_template
from random import sample

app = Flask(__name__)

estudiantes = [
    "Agustín Fuentes", "Antonia Rojas", "Benjamín Soto", "Camila Muñoz",
    "Catalina Vergara", "Cristóbal Araya", "Constanza Pino", "Diego Salazar",
    "Emilia Cortés", "Esteban Valdés", "Fernanda Riquelme", "Florencia Ortiz",
    "Gabriel Sepúlveda", "Ignacia Bravo", "Ignacio Herrera", "Isidora Fuenzalida",
    "Javiera Contreras", "Joaquín Espinoza", "Josefa Tapia", "Julieta Cárdenas",
    "Lucas Navarrete", "Magdalena Silva", "Martín Poblete", "Matías Godoy",
    "Maximiliano Lagos", "Mónica Aravena", "Nicolás Peña", "Paula Cifuentes",
    "Rodrigo Alarcón", "Sofía Miranda", "Tomás Quezada", "Valentina Toro",
    "Vicente Carrasco", "Amanda Gutiérrez", "Bastián Reyes", "Belén Sandoval",
    "Bruno Maldonado", "Clara Villalobos", "Damián Ossandón", "Elisa Cáceres",
    "Franco Zúñiga", "Gaspar Leiva", "Isabel Palma", "Julián Bustos",
    "Laura Yáñez", "León Guzmán", "Manuel Escobar", "Marcela Donoso",
    "Renata Figueroa", "Simón Correa", "Tamara Olivares", "Teresa Barría",
    "Uriel Mansilla", "Ximena Cabrera"
]

# Función auxiliar
def generar_sala(filas, columnas):
    total_asientos = filas * columnas
    
    if total_asientos <= len(estudiantes):
        estudiantes_seleccionados = sample(estudiantes, total_asientos)
    else:
        estudiantes_seleccionados = sample(estudiantes, len(estudiantes))
        puestos_faltantes = total_asientos - len(estudiantes)
        estudiantes_seleccionados.extend(["Puesto libre"] * puestos_faltantes)

    return render_template(
        "sala.html",
        filas=filas,
        columnas=columnas,
        estudiantes=estudiantes_seleccionados
    )

@app.route('/')
def home():
    return generar_sala(4, 4)

# Ruta 1: Nivel 1 (4x4)
@app.route("/sala")
def sala_default():
    return generar_sala(4, 4)

# Ruta 2: Nivel 2 (x filas, 4 columnas)
@app.route("/sala/<int:x>")
def sala_filas(x):
    return generar_sala(x, 4)

# Ruta 3: Nivel 3 / Bonus de Plata (x filas, y columnas)
@app.route("/sala/<int:x>/<int:y>")
def sala_filas_columnas(x, y):
    return generar_sala(x, y)

if __name__ == "__main__":
    app.run(debug=True)