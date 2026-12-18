# coding: utf-8

import json
import unittest
from enum import Enum
from typing import Any

from pydantic import BaseModel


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


def _assert_enum_values_only_replace_enums(default_value: Any, plain_value: Any, path: str) -> None:
    """`use_enum_values=True` replaces enum members by their values and changes nothing else."""
    test_case = unittest.TestCase()
    if isinstance(default_value, Enum):
        test_case.assertNotIsInstance(plain_value, Enum, path)
        test_case.assertEqual(default_value.value, plain_value, path)
    elif isinstance(default_value, dict):
        test_case.assertIsInstance(plain_value, dict, path)
        test_case.assertEqual(
            [_plain_enum_key(key) for key in default_value], list(plain_value), "%s: keys differ" % path)
        for key, value in default_value.items():
            _assert_enum_values_only_replace_enums(value, plain_value[_plain_enum_key(key)], "%s.%s" % (path, key))
    elif isinstance(default_value, (list, tuple)):
        test_case.assertIsInstance(plain_value, type(default_value), path)
        test_case.assertEqual(len(default_value), len(plain_value), path)
        for index, value in enumerate(default_value):
            _assert_enum_values_only_replace_enums(value, plain_value[index], "%s[%d]" % (path, index))
    else:
        test_case.assertEqual(default_value, plain_value, path)


def _plain_enum_key(key: Any) -> Any:
    return key.value if isinstance(key, Enum) else key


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
        response_dict = model.to_dict(include_read_only=True)
        _assert_dict_keeps_json_keys(constructed_json, response_dict, "$")
        _assert_dict_keeps_explicit_nulls(loaded_json, response_dict, "$")
        _assert_enum_values_only_replace_enums(
            response_dict, model.to_dict(include_read_only=True, use_enum_values=True), "$")
        _assert_enum_values_only_replace_enums(model.to_dict(), model.to_dict(use_enum_values=True), "$")
