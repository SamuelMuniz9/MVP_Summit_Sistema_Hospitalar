import requests
import random
import time

URL = "http://127.0.0.1:5000/enviar" #aqui ele envia para o endereço local

def gerar_dados(device_id):
    return {
        "device_id": device_id,
        "batimento": random.randint(60, 120),
        "temperatura": round(random.uniform(36.0, 39.0), 1)
    }

while True: #loop infinito para ficar enviando os dados
    for i in range(1, 4):  # Simula 3 Pis # simula 3 sinais de 3 rasp ao mesmo tempo
        dados = gerar_dados(f"raspi_{i}")
        try:
            requests.post(URL, json=dados)
            print("Enviado:", dados)
        except:
            print("Erro ao enviar")
    time.sleep(3) # envia a cada 3 segundos uma atualização dos dados, mantendo eles em tempo real desta forma
