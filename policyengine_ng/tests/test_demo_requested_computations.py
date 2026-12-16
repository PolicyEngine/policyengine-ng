"""Tests for the cells the Streamlit demo in docs/ asks the model to calculate."""

import importlib.util
from pathlib import Path

import pytest

DEMO_API_UTILS_PATH = Path(__file__).resolve().parents[2] / "docs" / "api_utils.py"


@pytest.fixture(scope="module")
def demo_api_utils():
    # docs/ isn't a package, so load the demo's module from its file.
    spec = importlib.util.spec_from_file_location("demo_api_utils", DEMO_API_UTILS_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_lists_cells_set_to_none_in_entry_order(demo_api_utils):
    household = {
        "people": {
            "parent": {
                "employment_income": {"2023": 30_000},
                "tax": {"2023": None},
            },
            "child": {
                "age": {"2023": 10},
                "tax": {"2024": None, "2023": None},
            },
        },
        "households": {"household": {"members": ["parent", "child"]}},
        "axes": [
            [
                {
                    "name": "employment_income",
                    "period": "2023",
                    "min": 0,
                    "max": 100_000,
                    "count": 2,
                    "index": None,
                }
            ]
        ],
    }

    assert demo_api_utils.get_requested_computations(household) == [
        ("people", "parent", "tax", "2023"),
        ("people", "child", "tax", "2024"),
        ("people", "child", "tax", "2023"),
    ]


@pytest.mark.parametrize("person_name", ["Ann/Bo", ""])
def test_any_person_name_is_kept(demo_api_utils, person_name):
    household = {
        "people": {
            person_name: {
                "employment_income": {"2023": 30_000},
                "tax": {"2023": None},
            }
        },
        "households": {"household": {"members": [person_name]}},
    }

    assert demo_api_utils.get_requested_computations(household) == [
        ("people", person_name, "tax", "2023"),
    ]
