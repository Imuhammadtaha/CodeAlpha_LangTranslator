from flask import Flask, request, jsonify
from flask_cors import CORS
from translate import Translator

app = Flask(__name__)
CORS(app)

@app.route("/translate", methods=["POST"])
def translate_text():
    data = request.json
    text = data.get("text", "")
    source = data.get("source", "en")
    target = data.get("target", "ur")

    if not text:
        return jsonify({"error": "Text is required"}), 400

    try:
        translator = Translator(from_lang=source, to_lang=target)
        translated = translator.translate(text)
        return jsonify({"translated": translated})
    except Exception as e:
        return jsonify({"error": "Translation failed", "details": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
