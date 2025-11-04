import httpx
import json


def do_GET() -> None:
    """Requisição simples GET"""
    response = httpx.request("GET", "https://jsonplaceholder.typicode.com/posts/1")
    print(f"{response.status_code} {json.loads(response.content)}")


def do_POST() -> None:
    """Requisição simples POST"""
    json_req = {"title": "foo", "body": "bar", "userId": 1}
    response = httpx.request(
        "POST", "https://jsonplaceholder.typicode.com/posts", json=json_req
    )
    print(f"{response.status_code} {json.loads(response.content)}")


def main() -> None:
    do_GET()
    do_POST()


if __name__ == "__main__":
    main()
