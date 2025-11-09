# Smart Invoice Reader

A simple Machine Learning + OCR project demo for automatic invoice processing! Easily run on your laptop and showcase results on your mobile browser. Upload scanned or photographed invoices and extract key info (total amount, date, vendor) instantly.

---

## Features

- Upload invoice images from any device (mobile, laptop).
- Uses Tesseract OCR to extract text from invoices.
- Uses simple regex-based parsing to find key fields.
- Returns extracted invoice summary and full OCR text.
- Mobile-friendly web frontend.

---

## Folder Structure

```
smart-invoice-reader/
├── app.py                # Main Flask backend
├── requirements.txt      # Python dependencies
├── static/               # Frontend files (web demo)
│   └── index.html
├── uploads/              # Stores uploaded invoice images
├── utils/                # Helper scripts (parsing, etc.)
│   └── parser.py
├── test_samples/         # Example/sample invoice images
├── data/                 # (Optional) Saved extracted data
├── README.md             # This file!
```

---

## Quickstart

### 1. Setup

- Install Python (≥3.7)
- Make sure Tesseract OCR is installed on your system  
  - [Windows install](https://github.com/tesseract-ocr/tesseract/wiki#windows)
  - [Linux/macOS install](https://github.com/tesseract-ocr/tesseract/wiki)

- Clone this repo and install Python dependencies:

```bash
pip install -r requirements.txt
```

### 2. Collect or Download Invoice Images

- Put sample invoice images in `test_samples/`
- Get public datasets from:
  - [SROIE Dataset (Kaggle)](https://www.kaggle.com/datasets/ashishpatel26/sroie-2019)
  - [Jigsaw Invoices for OCR (Kaggle)](https://www.kaggle.com/datasets/teslertr/jigsaw-invoices-for-ocr)
  - Or use your own/fake invoices

### 3. Run Server

```bash
python app.py
```

### 4. Demo from Mobile

- Connect your phone to the same Wi-Fi network as your laptop.
- Find your laptop’s IP address (`ipconfig` on Windows or `ifconfig` on Mac/Linux).
- Open browser:  
  ```
  http://<your-laptop-ip>:5000/static/index.html
  ```
- Upload invoice image, instantly view extracted results!

---

## Key Files

- **app.py**  
  Main backend for image upload, OCR, and parsing.
- **static/index.html**  
  Minimal mobile-friendly upload form.
- **utils/parser.py**  
  (Optional) More advanced parsing logic can go here.
- **test_samples/**  
  Add sample images here to test the flow.

---

## Customization & Extensions

- Expand regex parsing for your invoice styles.
- Swap parsing for ML-based field extraction (spaCy/BERT/NER).
- Build interactive graphs of spending using extracted data.
- Store results to a database for analysis.
- Stylize the web frontend for more impact.

---

## Dataset Licensing

- Always respect dataset licenses. Use public/fake invoices for demo.  
- Do NOT share sensitive billing info.

---

## Troubleshooting

1. **No OCR output?**
   - Make sure Tesseract is installed and `pytesseract` is configured.
2. **Regex misses data?**
   - Update regex patterns in `app.py` and `parser.py` as per your invoice format.
3. **App not accessible on mobile?**
   - Use correct IP address (not `localhost`).

---

## Credits

- Built with [Flask](https://flask.palletsprojects.com/), [pytesseract](https://github.com/madmaze/pytesseract), [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
- Invoice samples from [SROIE Dataset](https://www.kaggle.com/datasets/ashishpatel26/sroie-2019) and [Jigsaw Invoices for OCR](https://www.kaggle.com/datasets/teslertr/jigsaw-invoices-for-ocr)

---

Happy hacking and showcasing! 🚀