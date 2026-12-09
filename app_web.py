from flask import Flask
import sys
sys.path.append("src")
from view.web import estructura_app_web

app = Flask(__name__)

app.register_blueprint(estructura_app_web.blueprint)
print(app.url_map)

if __name__ == "__main__":
    app.run(debug=True)
