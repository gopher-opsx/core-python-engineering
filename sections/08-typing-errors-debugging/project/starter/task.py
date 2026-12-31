from pydantic import BaseModel, Field, ConfigDict, ValidationError


class Worker(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    name: str = Field(min_length=1)
    workers: int = Field(strict=True, ge=1, le=8)


def solve(rows):
    accepted, issues = [], []
    for index, row in enumerate(rows):
        try:
            # TODO Validate each row.
            raise NotImplementedError
        except ValidationError:
            # TODO Collect locations.
            raise NotImplementedError
    return accepted, issues


if __name__ == "__main__":
    print(solve([{"name": " A ", "workers": 2}, {"name": "B", "workers": 0}]))
