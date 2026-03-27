from chatbot import app

def test_home():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200

def test_chat():
    client = app.test_client()
    response = client.post('/chat', json={'mensagem': 'como faço matrícula'})
    assert response.status_code == 200