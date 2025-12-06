from flask import Flask

app = Flask(__name__)

# Import routes
from app.routes import main, competitions

# Register Blueprints if used
app.register_blueprint(main.bp)
app.register_blueprint(competitions.bp)
