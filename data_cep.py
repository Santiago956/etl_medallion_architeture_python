import requests
import pandas as pd

def get_address_by_cep(cep):

    cep = cep.replace("-", "").strip()
    

    if len(cep) != 8 or not cep.isdigit():
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        if response.status_code != 200 or "erro" in data:
            return None

        return {
            "rua": data.get("logradouro"),
            "bairro": data.get("bairro"),
            "cidade": data.get("localidade"),
            "estado": data.get("uf"),
            "cep": data.get("cep")
        }

    except requests.RequestException as e:
        print(f"Erro ao buscar endereço: {e}")
        return None


user_path = "bronze/users.csv"
df_users = pd.read_csv(user_path)

cep_list = df_users['cep'].tolist()
cep_info_list = []


for cep in cep_list:
    address = get_address_by_cep(cep)
    if address:
        cep_info_list.append(address)

cep_info_df = pd.DataFrame(cep_info_list)
cep_info_df.to_csv("bronze/cep_info.csv", index=False)