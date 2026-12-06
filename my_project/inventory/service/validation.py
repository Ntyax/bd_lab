import re
from dataclasses import dataclass
from datetime import date
from typing import Optional, Sequence

from ...utils.errors import ValidationError

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class Field:
    name: str
    kind: str                       
    max_len: Optional[int] = None
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    required: bool = True
    ref: bool = False               
    choices: Optional[Sequence[str]] = None
    default: object = None          


def require_json(data):
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object")
    return data


def parse(f, value):
    if value is None:
        if f.required:
            raise ValidationError(f"Field '{f.name}' is required")
        return None
    if f.kind in ("str", "email"):
        if not isinstance(value, str) or not value.strip():
            if f.required:
                raise ValidationError(f"Field '{f.name}' must be a non-empty string")
            return None
        value = value.strip()
        if f.max_len and len(value) > f.max_len:
            raise ValidationError(f"Field '{f.name}' must be at most {f.max_len} characters")
        if f.kind == "email" and not _EMAIL.match(value):
            raise ValidationError(f"Field '{f.name}' must be a valid e-mail address")
        return value
    if f.kind in ("int", "number"):
        ok = isinstance(value, int) if f.kind == "int" else isinstance(value, (int, float))
        if isinstance(value, bool) or not ok:
            raise ValidationError(f"Field '{f.name}' must be {'an integer' if f.kind == 'int' else 'a number'}")
        if f.min_value is not None and value < f.min_value:
            raise ValidationError(f"Field '{f.name}' must be >= {f.min_value:g}")
        if f.max_value is not None and value > f.max_value:
            raise ValidationError(f"Field '{f.name}' must be <= {f.max_value:g}")
        return value
    if f.kind == "date":
        try:
            return date.fromisoformat(value).isoformat()
        except (TypeError, ValueError):
            raise ValidationError(f"Field '{f.name}' must be a date in format YYYY-MM-DD")
    if f.kind == "enum":
        if value not in f.choices:
            raise ValidationError(f"Field '{f.name}' must be one of: {', '.join(f.choices)}")
        return value
    raise ValidationError(f"Unsupported field kind '{f.kind}'")
