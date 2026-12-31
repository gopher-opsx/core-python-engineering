import subprocess
import sys
import httpx

result = subprocess.run(
    [sys.executable, "-c", "import sys; print('tea'); sys.exit(2)"],
    capture_output=True,
    text=True,
    timeout=10,
)
print(result.returncode, result.stdout.strip(), repr(result.stderr))


def route(request: httpx.Request) -> httpx.Response:
    return httpx.Response(404 if request.url.path != "/tea" else 200, json={"stock": 2})


with httpx.Client(
    transport=httpx.MockTransport(route), timeout=2, trust_env=False
) as client:
    for item in ("tea", "milk"):
        response = client.get(f"https://shop.invalid/{item}")
        try:
            response.raise_for_status()
        except httpx.HTTPStatusError:
            print(item, response.status_code)
        else:
            print(item, response.json()["stock"])
