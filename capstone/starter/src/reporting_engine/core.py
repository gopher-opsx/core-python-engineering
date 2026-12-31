from pydantic import field_validator, BaseModel, ConfigDict, Field


class Sale(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    item: str = Field(min_length=1)
    units: int = Field(gt=0)

    @field_validator("units", mode="before")
    @classmethod
    def check_units(cls, value: object) -> object:
        if type(value) is int or (
            isinstance(value, str) and value.isascii() and value.isdecimal()
        ):
            return value
        raise ValueError("expected whole units")


def summarize(rows: list[object], minimum: int) -> dict[str, int]:
    # TODO Implement the documented contract.
    raise NotImplementedError
