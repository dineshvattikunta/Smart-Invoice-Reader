import os
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
from PIL import Image
import pytesseract
import re

app = Flask(__name__, static_folder='static')
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Set Tesseract cmd path if not in default location
pytesseract.pytesseract.tesseract_cmd = r"E:\Tesseract-OCR\tesseract.exe"  # Update if different!

def extract_fields(text):
    # Regex for amount (e.g., $123.45, INR 1234.56, 1234.00)
    amount_match = re.search(r'(?:\$|INR)?\s?(\d{1,5}(?:[.,]\d{1,2})?)', text)
    amount = amount_match.group(0) if amount_match else ""

    # Regex for date (e.g., 09/11/2025, 2025-11-09)
    date_match = re.search(r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}[/-]\d{1,2}[/-]\d{1,2})', text)
    date = date_match.group(0) if date_match else ""

    # Regex for vendor (looks for Vendor: or From: or Bill To:)
    vendor_match = re.search(r'(?:Vendor|From|Bill To)[:\-]?\s*([A-Za-z0-9\s&,.]+)', text)
    vendor = vendor_match.group(1).strip() if vendor_match else ""

    return amount, date, vendor

@app.route('/read_invoice', methods=['POST'])
def read_invoice():
    file = request.files.get('invoiceImage')
    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    try:
        img = Image.open(filepath)
        text = pytesseract.image_to_string(img)
        amount, date, vendor = extract_fields(text)
        return jsonify({
            "text": text,
            "amount": amount,
            "date": date,
            "vendor": vendor
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/', methods=['GET'])
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True)