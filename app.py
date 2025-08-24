from flask import Flask, render_template

# Inicializamos la aplicación Flask
app = Flask(__name__)

# Página principal
@app.route("/")
def home():
    return render_template("index.html", title="Página de Inicio")

# Página de información
@app.route("/about")
def informacion():
    return render_template("about.html", title="Sobre Nosotros")

# Página de contacto
@app.route("/contact")
def contacto():
    return render_template("contact.html", title="Contáctanos")

# Página adicional (para diferenciar más tu proyecto)
@app.route("/services")
def servicios():
    return render_template("services.html", title="Nuestros Servicios")

# Punto de entrada de la aplicación
if __name__ == "__main__":
    # Ejecutar la aplicación en modo debug
    app.run(debug=True)