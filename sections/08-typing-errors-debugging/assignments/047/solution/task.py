from pydantic import BaseModel, Field, ConfigDict


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    retries: int = Field(strict=True, ge=0, le=5)


def solve(data):
    return Settings.model_validate(data).model_dump()
