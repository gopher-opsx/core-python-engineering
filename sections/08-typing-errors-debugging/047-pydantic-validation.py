from pydantic import BaseModel, Field, ValidationError, field_validator


class Line(BaseModel):
    units: int = Field(gt=0)


class Order(BaseModel):
    name: str
    line: Line

    @field_validator("name")
    @classmethod
    def clean(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("blank")
        return value.strip()


data = {"name": " Ada ", "line": {"units": "2"}}
print(Order.model_validate(data).model_dump())
try:
    Order.model_validate(data, strict=True)
except ValidationError as error:
    print(error.errors()[0]["loc"])
