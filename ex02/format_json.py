import httpx

# Endpoint fornecido
url = "https://assets.breatheco.de/apis/fake/sample/project1.php"

# Fazendo o request GET
response = httpx.get(url)

# Verificando se o request foi bem-sucedido
response.raise_for_status()

# Convertendo a resposta para JSON
data = response.json()

# Extraindo as informações solicitadas
project_name = data.get("name")
first_image_url = data.get("images", [])[0] if data.get("images") else None

# Exibindo o resultado
print(f"Projeto:", project_name, ", Imagem:", first_image_url)
