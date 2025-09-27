from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    text = request.form.get('text')
    target_lang = request.form.get('language')

    if not text or not target_lang:
        return "Error: Please provide text and target language."

    try:
        translated_text = GoogleTranslator(source='auto', target=target_lang).translate(text)
    except Exception as e:
        return f"Translation error: {str(e)}"

    return f"<h2>Original Text:</h2><p>{text}</p><h2>Translated Text:</h2><p>{translated_text}</p>"

if __name__ == '__main__':
    app.run(debug=True)