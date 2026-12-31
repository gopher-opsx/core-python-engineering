from pathlib import Path
from runpy import run_path
import pytest


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    import httpx

    def route(request):
        assert request.extensions["timeout"]["read"] == 2
        return httpx.Response(
            {"/books/1": 200, "/books/2": 404, "/books/3": 500}[request.url.path],
            json={"title": "Sea"},
        )

    with httpx.Client(
        base_url="https://library.invalid", transport=httpx.MockTransport(route)
    ) as client:
        assert solve(client, 1) == "Sea" and solve(client, 2) is None
        with pytest.raises(httpx.HTTPStatusError):
            solve(client, 3)
        assert not client.is_closed


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
