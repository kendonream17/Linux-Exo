import importlib


def test_import_main_without_requiring_dashboard_assets():
    module = importlib.import_module("nexus.main")

    assert hasattr(module, "main")
