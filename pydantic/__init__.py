from typing import Any, Callable

def ignore_empty_values(instance: BaseModel, key: str, value: Any) -> bool:
    return isinstance(value, (list, dict, str, NoneType)) and not value

class Anything(BaseModel):
    a: Optional[int]
    b: Optional[List]
    c: Optional[Dict]
    d: Optional[str]

    def model_dump(self, exclude_if: Optional[Callable] = None) -> dict:
        if exclude_if:
            return {k: v for k, v in self.__dict__.items() if not exclude_if(self, k, v)}
        return self.__dict__