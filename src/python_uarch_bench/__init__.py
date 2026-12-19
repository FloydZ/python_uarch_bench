"""Python wrapper around uarch-bench."""

from .uarch_bench import get_uarch_bench_data, parse_uarch_bench_output

__all__ = ["get_uarch_bench_data", "parse_uarch_bench_output"]
