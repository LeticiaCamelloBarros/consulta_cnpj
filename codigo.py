import requests 
import json

API_key = "99614088-1e85-42f6-9f6e-54d0ed3175c0-18fec4c4-509e-4e25-8578-be3487af1ef8"
def consultar_CNPJ(cnpj:str) -> dict : 
    cnpj_limpo =  cnpj.replace(".","").replace("/","").replace("-","")
    url = f"https://api.cnpja.com/office/{cnpj_limpo}"
    headers = {"Authorization": API_key}
    response = requests.get(url,headers=headers)
    if response.status_code == 200: 
        return response.json()
    else:
        raise Exception(f"Erro {response.status_code}: {response.text}")
    # Exemplo de uso
    
dados = consultar_CNPJ("12345678000195")
print(json.dumps(consultar_CNPJ("12345678000195"), indent=2, ensure_ascii=False))
