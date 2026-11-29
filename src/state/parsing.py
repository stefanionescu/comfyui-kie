"""Parse JSON, and refuse duplicate keys and values that JSON cannot hold."""

import json
import math
from typing import cast

from . import Json
from .errors import KIEError, ErrorCode
from ..config.messages.requests import JSON_SYNTAX, JSON_VALUES, JSON_MAPPING, JSON_DUPLICATE_KEY


def _build_fields(pairs: list[tuple[str, Json]]) -> dict[str, Json]:
    """Build a JSON object, and refuse a key that appears twice.

    Args:
        pairs: The keys and values of one JSON object, in the order they were read.

    Returns:
        The object with every key once.

    Raises:
        ValueError: When a key appears twice.

    """
    result: dict[str, Json] = {}
    for key, value in pairs:
        if key in result:
            message = JSON_DUPLICATE_KEY
            raise ValueError(message)
        result[key] = value
    return result


def _validate_json(value: object) -> Json:
    """Copy JSON values, and refuse other Python objects.

    Args:
        value: The parsed value to check.

    Returns:
        The checked copy of the value.

    Raises:
        KIEError: When the value holds something JSON cannot hold.

    """
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return value
    if isinstance(value, list):
        items = cast('list[object]', value)
        return [_validate_json(item) for item in items]
    if isinstance(value, dict):
        entries = cast('dict[object, object]', value)
        if all(isinstance(key, str) for key in entries):
            return {cast('str', key): _validate_json(item) for key, item in entries.items()}
    raise KIEError(ErrorCode.INVALID_INPUT, JSON_VALUES)


def parse_json(text: str) -> Json:
    """Refuse JSON that has a repeated key or holds a value that is not finite.

    Args:
        text: The JSON text to parse.

    Returns:
        The parsed JSON value.

    Raises:
        KIEError: When the text is not valid JSON, repeats a key in one object, or holds a value that is not finite.

    """
    try:
        value = cast('object', json.loads(text, object_pairs_hook=_build_fields))
        return _validate_json(value)
    except (ValueError, RecursionError) as error:
        raise KIEError(ErrorCode.INVALID_INPUT, JSON_SYNTAX) from error


def parse_fields(text: str) -> dict[str, Json]:
    """Parse JSON as parse_json does, and refuse anything but an object.

    Args:
        text: The JSON text of one object.

    Returns:
        The parsed JSON object.

    Raises:
        KIEError: When the text fails the checks of parse_json or is not an object.

    """
    value = parse_json(text)
    if not isinstance(value, dict):
        raise KIEError(ErrorCode.INVALID_INPUT, JSON_MAPPING)
    return value


__all__ = ['parse_fields', 'parse_json']
