"""Automated unit tests for `scripts.measure_loc`."""

import inspect
import importlib


def test_import_measure_loc_module():
    module = importlib.import_module("scripts.measure_loc")
    assert module is not None

def test_is_test_file_is_callable():
    module = importlib.import_module("scripts.measure_loc")
    fn = getattr(module, "is_test_file")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 2

def test_count_file_lines_is_callable():
    module = importlib.import_module("scripts.measure_loc")
    fn = getattr(module, "count_file_lines")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 1

def test_measure_repository_is_callable():
    module = importlib.import_module("scripts.measure_loc")
    fn = getattr(module, "measure_repository")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 1
