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
Para executar o pytest:<br>
`pytest . -v'`<br><br>
Para executar a aplicação:<br>
`uvicorn converter:app --reload --reload-include 'static/*.html'`<br>
1. Abra o navegador na URL http://127.0.0.1:8000/ e realize algumas conversões.<br>
2. Digitar ’NDIK’ e clicar em Decode, o HTML exibirá ’42’.<br>
3. Digitar 'Hello word' e clicar em Encode, o HTML exibirá ’SGVsbG8gd29yZA==’<br>
4. Digitar 'aaaaaaa$$$$' e clicar em Decode, o HTML exibirá a mensagem de erro ’Error 422: Failed to convert to base64’<br><br>
Para sair digite: <>CTRL+C><br>
## Ex05

