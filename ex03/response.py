import httpx
import sys


def request(path_url: str) -> None:
    """Realiza request GET para uma URL"""
    try:
        response = httpx.request("GET", url=path_url)
        print(f"{response.status_code} {response.reason_phrase}")
    except httpx.RequestError as exc:
        print(f"Error: {exc.__class__.__name__}")


def main() -> None:
    request(sys.argv[1])


if __name__ == "__main__":
    main()
