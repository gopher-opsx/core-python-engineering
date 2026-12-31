from pydantic import BaseModel, Field, ConfigDict


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid")
    retries: int = Field()


def solve(data):
    # TODO Constrain the field above and return validated data.
    raise NotImplementedError
