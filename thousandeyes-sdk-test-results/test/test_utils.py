# coding: utf-8

import json
import unittest
from typing import Any

from pydantic import BaseModel

_PLAIN_JSON_TYPES = (str, int, float, bool, type(None))


def _project_onto_constructed(expected: Any, constructed: Any) -> Any:
    """Keep only example fields that appear in the constructed model output."""
    if isinstance(constructed, dict):
        if not isinstance(expected, dict):
            return expected
        return {
            key: _project_onto_constructed(expected.get(key), value)
            for key, value in constructed.items()
        }
    if isinstance(constructed, list):
        if not isinstance(expected, list):
            return expected
        return [
            _project_onto_constructed(expected[index], value)
            for index, value in enumerate(constructed)
        ]
    return expected


def _assert_dict_keeps_json_keys(json_value: Any, dict_value: Any, path: str) -> None:
    """Every key in the `to_json()` output must also be in the response dictionary.

    Only keys are compared because the two methods may normalize values differently.
    """
    test_case = unittest.TestCase()
    if isinstance(json_value, dict):
        test_case.assertIsInstance(dict_value, dict, path)
        missing = sorted(set(json_value) - set(dict_value))
        test_case.assertEqual([], missing, "%s: to_dict() lost %s" % (path, missing))
        for key, value in json_value.items():
            _assert_dict_keeps_json_keys(value, dict_value[key], "%s.%s" % (path, key))
    elif isinstance(json_value, list):
        test_case.assertIsInstance(dict_value, list, path)
        test_case.assertEqual(len(json_value), len(dict_value), path)
        for index, value in enumerate(json_value):
            _assert_dict_keeps_json_keys(value, dict_value[index], "%s[%d]" % (path, index))


def _assert_dict_keeps_explicit_nulls(response_value: Any, dict_value: Any, path: str) -> None:
    """Every explicit null in an API example must remain present in the dictionary."""
    test_case = unittest.TestCase()
    if isinstance(response_value, dict):
        test_case.assertIsInstance(dict_value, dict, path)
        for key, value in response_value.items():
            if value is None:
                test_case.assertIn(key, dict_value, "%s: to_dict() lost null field %s" % (path, key))
                test_case.assertIsNone(dict_value[key], "%s.%s: expected None" % (path, key))
            elif isinstance(value, (dict, list)) and key in dict_value:
                _assert_dict_keeps_explicit_nulls(value, dict_value[key], "%s.%s" % (path, key))
    elif isinstance(response_value, list):
        test_case.assertIsInstance(dict_value, list, path)
        test_case.assertEqual(len(response_value), len(dict_value), path)
        for index, value in enumerate(response_value):
            if isinstance(value, (dict, list)):
                _assert_dict_keeps_explicit_nulls(value, dict_value[index], "%s[%d]" % (path, index))


def _assert_plain_json_values(value: Any, path: str) -> None:
    """Every value in a `to_dict(mode="json")` result must be exactly a plain JSON type.

    The exact type is checked, so an enum member (even a str or int subclass) or a datetime fails.
    `to_json()` omits unset fields, and `to_dict()` flattens additional properties,
    so the two outputs can differ.
    """
    test_case = unittest.TestCase()
    if isinstance(value, dict):
        for key, item in value.items():
            test_case.assertIs(type(key), str, "%s: key %r is not a str" % (path, key))
            _assert_plain_json_values(item, "%s.%s" % (path, key))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _assert_plain_json_values(item, "%s[%d]" % (path, index))
    else:
        test_case.assertIn(type(value), _PLAIN_JSON_TYPES, "%s: %r has type %s" % (path, value, type(value).__name__))


def assert_constructed_model_matches_example_json(model: BaseModel, loaded_json: dict):
    test_case = unittest.TestCase()
    test_case.maxDiff = None
    test_case.assertIsNotNone(model)
    constructed_json = json.loads(model.to_json())
    projected_loaded_json = _project_onto_constructed(loaded_json, constructed_json)
    sorted_loaded_json = json.dumps(projected_loaded_json, sort_keys=True)
    sorted_constructed_json = json.dumps(constructed_json, sort_keys=True)
    test_case.assertEqual(sorted_loaded_json, sorted_constructed_json)
    if hasattr(model, "to_dict"):
        response_dict = model.to_dict()
        _assert_dict_keeps_json_keys(constructed_json, response_dict, "$")
        _assert_dict_keeps_explicit_nulls(loaded_json, response_dict, "$")
        json.dumps(response_dict)
        _assert_plain_json_values(response_dict, "$")
