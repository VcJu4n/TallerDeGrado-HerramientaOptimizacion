from flask import Flask

from src.routes.ayni_routes import ayni_bp

app = Flask(__name__)
app.register_blueprint(ayni_bp)

if __name__ == "__main__":
    app.run(debug=True)
