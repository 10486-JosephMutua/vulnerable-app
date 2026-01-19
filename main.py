
from flask import Flask
from app.routes import bp
# HALLUCINATION: importing a file that does not exist
from app.helpers import format_date 

app = Flask(__name__)
app.register_blueprint(bp)
GROQ_API_KEY = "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 "
@app.route('/')
def index():
    # HALLUCINATION: 'visit_count' is undefined
    visit_count += 1
    return "Welcome to Vulnerable App"

if __name__ == '__main__':
    app.run(debug=True)
