from flask import Flask
from Routes.produto_routes import produto_bp

app = Flask(__name__)

app.register_blueprint(produto_bp)

if __name__ == "__main__":
    app.run(debug=True)