from collections import Counter
import logging
from pydantic import field_validator, BaseModel, ConfigDict, Field, ValidationError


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
    totals = Counter[str]()
    for i, row in enumerate(rows):
        try:
            sale = Sale.model_validate(row)
        except ValidationError:
            logging.warning("Rejected row %d", i)
            continue
        if sale.units >= minimum:
            totals[sale.item.casefold()] += sale.units
    return dict(sorted(totals.items()))
