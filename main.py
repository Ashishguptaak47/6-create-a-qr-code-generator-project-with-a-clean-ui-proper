import base64
import io
from flask import Flask, render_template, request, jsonify
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H

app = Flask(__name__)

CORRECTION_LEVELS = {
    'L': ERROR_CORRECT_L,
    'M': ERROR_CORRECT_M,
    'Q': ERROR_CORRECT_Q,
    'H': ERROR_CORRECT_H
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json or {}
    text = data.get('text', '').strip()
    
    # Fallback to standard text if empty
    if not text:
        text = "https://github.com"

    fill_color = data.get('fill_color', '#000000')
    back_color = data.get('back_color', '#ffffff')
    
    try:
        box_size = max(1, min(100, int(data.get('box_size', 10))))
        border = max(0, min(20, int(data.get('border', 4))))
    except ValueError:
        box_size = 10
        border = 4

    correction = data.get('correction', 'M')
    error_correction = CORRECTION_LEVELS.get(correction, ERROR_CORRECT_M)

    try:
        qr = qrcode.QRCode(
            version=None,  # auto-detect grid size
            error_correction=error_correction,
            box_size=box_size,
            border=border
        )
        qr.add_data(text)
        qr.make(fit=True)

        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
        
        return jsonify({
            'success': True,
            'image': img_str
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
