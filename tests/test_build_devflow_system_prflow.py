"""Automated unit tests for `scripts.build_devflow_system`."""

import inspect
import importlib


def test_import_build_devflow_system_module():
    module = importlib.import_module("scripts.build_devflow_system")
    assert module is not None

def test_generate_java_module_is_callable():
    module = importlib.import_module("scripts.build_devflow_system")
    fn = getattr(module, "generate_java_module")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 3

def test_run_cmd_is_callable():
    module = importlib.import_module("scripts.build_devflow_system")
    fn = getattr(module, "run_cmd")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 2

def test_main_is_callable():
    module = importlib.import_module("scripts.build_devflow_system")
    fn = getattr(module, "main")
    assert callable(fn)
    sig = inspect.signature(fn)
    assert len(sig.parameters) == 0
