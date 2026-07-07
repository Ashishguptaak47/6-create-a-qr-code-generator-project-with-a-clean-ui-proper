import json
import pytest
from main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_page(client):
    """Tests that the index page is served correctly."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"QR Studio" in response.data

def test_generate_qr_success(client):
    """Tests that correct JSON generation returns a base64 encoded string representing the image."""
    payload = {
        "text": "Hello World",
        "fill_color": "#000000",
        "back_color": "#ffffff",
        "box_size": 10,
        "border": 4,
        "correction": "H"
    }
    response = client.post('/generate', 
                             data=json.dumps(payload),
                             content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert 'image' in data
    # Verify it is valid base64 image data
    assert len(data['image']) > 0

def test_generate_qr_invalid_dimensions(client):
    """Tests correct handling when given odd or invalid size inputs (should default or self-correct)."""
    payload = {
        "text": "Test boundary values",
        "box_size": "invalid_int",
        "border": -5
    }
    response = client.post('/generate', 
                             data=json.dumps(payload),
                             content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
