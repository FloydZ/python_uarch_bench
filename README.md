# python_uarch_bench

Small Python wrapper around [uarch-bench](https://github.com/travisdowns/uarch-bench).
It runs the benchmark and turns its text output into dicts.

## Install

```bash
git clone --recursive https://github.com/FloydZ/python_uarch_bench
cd python_uarch_bench
./build.sh        # builds uarch-bench, needs root/msr for running it
pip install -e .
```

## Usage

Run uarch-bench and parse the result:

```python
from python_uarch_bench import get_uarch_bench_data

ok, metadata, groups = get_uarch_bench_data()
print(metadata["Model name"])
for b in groups["basic"]:
    print(b["benchmark"], b["cycles"])
```

If you already have the output saved somewhere, just parse it:

```python
from python_uarch_bench import parse_uarch_bench_output

with open("tests/data/zen4.txt") as f:
    metadata, groups = parse_uarch_bench_output(f.read().splitlines())

groups["basic"][0]
# {'benchmark': 'Dependent add chain', 'cycles': 1.0, 'nanos': 0.18}
```

See [DEVELOPMENT.md](DEVELOPMENT.md) for running tests.
