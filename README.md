## ~/virtual_env/bin/activate # Ativa (Linux)

## Ex01
Utilizar o comando:<br>`python3 do_HTTP.py`<br>

## Ex02
Utilizar o comando:<br>`python3 format_json.py`<br>

## Ex03
Utilizar os comandos:<br>
`python3 response.py https://www.google.com`<br>
200 OK
`python3 response.py https://42.fr/unknown`<br>
404 Not Found
`python3 response.py https://invalidaddress`<br>
Error: ConnectError

## Ex04
Para executar a aplicação:<br>
`uvicorn converter:app --reload --reload-include 'static/*.html'`<br>
1. Abra o navegador na URL http://127.0.0.1:8000/ e realize algumas conversões.<br>
2. Agora começa o trabalho real. Sua missão é acrescentar mais uma rota na aplicação,
para decodificar os caracteres, usando o mesmo formato de saída da rota "/encode".<br>
A nova rota usará o caminho "/decode". Exemplo, se a consulta for para decodificar
a string ’NDIK’, o HTML exibirá ’42’.<br>
3. Em caso de erro de conversão, seu código deverá levantar uma exceção HTTPException
com o status_code 422. Importe este tipo de exceção diretamente da biblioteca
fastapi.<br>
4. Você deve criar ao menos um teste para sua nova rota<br>

## Ex05

