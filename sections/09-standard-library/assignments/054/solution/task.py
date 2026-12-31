import httpx


def solve(client: httpx.Client, number: int):
    response = client.get(f"/books/{number}", timeout=2)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()["title"]
