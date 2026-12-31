from pydantic import BaseModel, Field, ConfigDict, ValidationError


class Worker(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    name: str = Field(min_length=1)
    workers: int = Field(strict=True, ge=1, le=8)


def solve(rows):
    accepted, issues = [], []
    for index, row in enumerate(rows):
        try:
            accepted.append(Worker.model_validate(row).model_dump())
        except ValidationError as error:
            issues.extend(
                (index, str(detail["loc"][0]) if detail["loc"] else "<row>")
                for detail in error.errors()
            )
    return accepted, issues


if __name__ == "__main__":
    print(solve([{"name": " A ", "workers": 2}, {"name": "B", "workers": 0}]))
