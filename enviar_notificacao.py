import requests

url = "http://127.0.0.1:8001/api/notificacoes/criar/"

headers = {
    "X-Api-Key": "cca34caaacc02ba1",
    "Content-Type": "application/json"
}

dados = {
    "user_id": 1,
    "titulo": "Sistema Automático",
    "mensagem": "Esta notificação foi enviada por um script Python."
}

response = requests.post(
    url,
    json=dados,
    headers=headers
)
                                        
print("Status:", response.status_code)
print("Resposta:", response.text)
