from flask import Flask
from routes.auth import auth_routes
from routes.dashboard import dashboard_routes

app = Flask(__name__)

app.register_blueprint(auth_routes, url_prefix='/api')
app.register_blueprint(dashboard_routes, url_prefix='/api')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)