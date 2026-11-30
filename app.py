
from flask import Flask, render_template, request, jsonify
from manuscriptmate_three_script_mapper import convert
from shivalipi import transcribe
from PIL import Image, UnidentifiedImageError

from gemini_ai import (
    analyze_manuscript,
    transcribe_to_marathi,
    translate_text
)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# RECOGNITION PAGE
@app.route("/recognition")
def recognition():
    return render_template("recognition.html")


# THREE SCRIPT CONVERTER PAGE
@app.route("/converter")
def converter():
    return render_template("converter.html")


# THREE SCRIPT VIRTUAL KEYBOARD PAGE
@app.route("/keyboard")
def keyboard():
    return render_template("keyboard.html")


# CONVERTER PROCESSING
@app.route("/convert", methods=["POST"])
def convert_text():
    data = request.get_json(silent=True) or request.form
    text = data.get("text", "")
    script_name = data.get("script_name", "grantha")

    try:
        result = convert(text, script_name)
        return jsonify({"result": result})

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


# OCR PROCESSING
@app.route("/ocr", methods=["POST"])
def ocr_image():
    uploaded = request.files.get("image")

    if uploaded is None or not uploaded.filename:
        return jsonify({"error": "Please choose an image file."}), 400

    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}

    extension = (
        uploaded.filename.rsplit(".", 1)[-1].lower()
        if "." in uploaded.filename else ""
    )

    if f".{extension}" not in allowed_extensions:
        return jsonify({
            "error": "Please upload a JPG, JPEG, PNG or WEBP image."
        }), 400

    try:
        image = Image.open(uploaded.stream).convert("RGB")
        result = transcribe(image)
        result = ' '.join(result.split()[:100])

        return jsonify({"result": result})

    except (UnidentifiedImageError, OSError):
        return jsonify({
            "error": "The uploaded file is not a valid readable image."
        }), 400

    except Exception as error:
        app.logger.exception("Shivalipi OCR failed")

        return jsonify({
            "error": f"OCR could not process this image: {error}"
        }), 500


# AI TRANSCRIPTION AND TRANSLATION
@app.route("/ai-analyze", methods=["POST"])
def ai_analyze():
    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    task = data.get("task", "transcribe").strip().lower()
    target_language = data.get("target_language", "English").strip()

    if not text:
        return jsonify({
            "error": "Please enter OCR text."
        }), 400

    try:
        if task == "transcribe":
            result = transcribe_to_marathi(text)

        elif task == "translate":
            if not target_language:
                return jsonify({
                    "error": "Please select a target language."
                }), 400

            result = translate_text(text, target_language)

        elif task == "analyze":
            result = analyze_manuscript(text)

        else:
            return jsonify({
                "error": "Invalid AI task."
            }), 400

        return jsonify({
            "result": result
        })

    except Exception:
        app.logger.exception("OpenRouter AI processing failed")

        return jsonify({
            "error": "AI processing failed. Check your API key, model access and internet connection."
        }), 500


# FILE SIZE ERROR
@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({
        "error": "Image is too large. Maximum upload size is 10 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
