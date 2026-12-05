from app import app

def test_home():
    resposta = app.test_client().get("/")
    assert resposta.status_code == 200
    assert "esteira" in resposta.get_data(as_text=True)
    