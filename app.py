from flask import Flask, render_template_string

app = Flask(__name__)

# Landing page de ejemplo: todo el HTML y CSS están dentro de este archivo.
HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Landing Page</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: Arial, Helvetica, sans-serif;
            color: #172033;
            background: #f5f8fc;
            line-height: 1.6;
        }
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 22px 8%;
            background: #ffffff;
        }
        .logo { font-size: 1.4rem; font-weight: 800; color: #1769e0; }
        nav a {
            margin-left: 24px;
            color: #344054;
            text-decoration: none;
            font-weight: 600;
        }
        .hero {
            min-height: 75vh;
            display: flex;
            align-items: center;
            padding: 70px 8%;
            background: linear-gradient(120deg, #e8f1ff, #f7fbff);
        }
        .hero-content { max-width: 680px; }
        .eyebrow {
            color: #1769e0;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 2px;
            font-size: .82rem;
        }
        h1 {
            margin: 16px 0;
            font-size: clamp(2.5rem, 6vw, 4.5rem);
            line-height: 1.08;
        }
        .hero p { max-width: 570px; color: #596579; font-size: 1.1rem; }
        .button {
            display: inline-block;
            margin-top: 28px;
            padding: 14px 25px;
            border-radius: 8px;
            background: #1769e0;
            color: white;
            text-decoration: none;
            font-weight: 700;
            transition: background .2s, transform .2s;
        }
        .button:hover { background: #0f50b5; transform: translateY(-2px); }
        .features {
            padding: 70px 8%;
            text-align: center;
        }
        .features h2 { font-size: 2rem; margin-bottom: 12px; }
        .features-intro { color: #667085; margin-bottom: 35px; }
        .cards {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 22px;
            text-align: left;
        }
        .card {
            padding: 28px;
            background: white;
            border: 1px solid #e6eaf0;
            border-radius: 14px;
            box-shadow: 0 8px 24px rgba(20, 40, 80, .05);
        }
        .card .icon { font-size: 1.8rem; }
        .card h3 { margin: 12px 0 8px; }
        .card p { color: #667085; }
        footer {
            padding: 24px 8%;
            text-align: center;
            color: #667085;
            background: white;
        }
        @media (max-width: 700px) {
            header { padding: 18px 6%; }
            nav a { margin-left: 12px; font-size: .9rem; }
            .hero, .features { padding-left: 6%; padding-right: 6%; }
            .cards { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <header>
        <div class="logo">MiProyecto</div>
        <nav>
            <a href="#inicio">Inicio</a>
            <a href="#servicios">Servicios</a>
        </nav>
    </header>

    <main>
        <section class="hero" id="inicio">
            <div class="hero-content">
                <span class="eyebrow">Bienvenido a MiProyecto</span>
                <h1>Ideas simples que generan grandes resultados.</h1>
                <p>
                    Esta es una landing page de ejemplo desarrollada con Flask.
                    Puedes modificar sus textos, colores y secciones para adaptarla
                    a tu propio proyecto.
                </p>
                <a class="button" href="#servicios">Conocer más</a>
            </div>
        </section>

        <section class="features" id="servicios">
            <h2>¿Qué ofrecemos?</h2>
            <p class="features-intro">Una presentación sencilla para mostrar lo mejor de tu proyecto.</p>
            <div class="cards">
                <article class="card">
                    <div class="icon">🚀</div>
                    <h3>Rápido</h3>
                    <p>Una estructura ligera para comenzar tu sitio web sin complicaciones.</p>
                </article>
                <article class="card">
                    <div class="icon">💡</div>
                    <h3>Creativo</h3>
                    <p>Un diseño moderno que puedes personalizar según tus necesidades.</p>
                </article>
                <article class="card">
                    <div class="icon">📱</div>
                    <h3> adaptable</h3>
                    <p>Diseño responsive para visualizar la página en computadoras y celulares.</p>
                </article>
            </div>
        </section>
    </main>

    <footer>
        © 2026 MiProyecto. Landing page de ejemplo con Flask.
    </footer>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
