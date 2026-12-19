"""Tests for the uarch-bench wrapper."""

import os
from pathlib import Path

import pytest

from python_uarch_bench import get_uarch_bench_data, parse_uarch_bench_output
from python_uarch_bench.uarch_bench import UARCH_BENCH

DATA = Path(__file__).parent / "data" / "zen4.txt"


def test_parse_zen4():
    metadata, groups = parse_uarch_bench_output(DATA.read_text().splitlines())
    assert metadata["Model name"] == "AMD Ryzen 5 7600X 6-Core Processor"
    assert len(groups) == 9
    assert len(groups["basic"]) == 48
    assert groups["basic"][0] == {"benchmark": "Dependent add chain", "cycles": 1.0, "nanos": 0.18}


def test_parse_empty():
    assert parse_uarch_bench_output([]) == ({}, {})


@pytest.mark.skipif(not os.access(UARCH_BENCH, os.X_OK), reason="uarch-bench not built")
def test_get_data():
    ok, _, groups = get_uarch_bench_data()
    assert ok
    assert groups
