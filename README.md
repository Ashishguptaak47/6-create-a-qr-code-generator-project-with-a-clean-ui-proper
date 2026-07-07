# Modern QR Code Generator

A beautiful, clean, responsive QR Code generator built using Flask, Tailwind CSS, and Python's `qrcode` library. This app allows real-time generation, color customization, error correction customization, and downloading of high-quality QR codes.

## Features

- **Real-time Preview**: Generates/updates QR codes instantly.
- **Custom Styling**: Choose custom Foreground (Fill) and Background colors.
- **Size Adjustments**: Fine-tune QR block size and border spacing.
- **Error Correction**: Select from Low, Medium, Quartile, or High error resilience.
- **Sleek UI**: Modern design with dark-mode elements and Tailwind CSS.
- **Download Support**: Easily download generated QR codes as PNG.

## Setup and Installation

1. Ensure you have Python 3.8+ installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To run the local server:
```bash
python main.py
```
Navigate to `http://localhost:5000` in your web browser.

## Running Tests

To execute tests, run:
```bash
pytest
```
