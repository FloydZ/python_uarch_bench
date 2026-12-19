#!/usr/bin/env bash
# fetch uarch-bench (and its libpfm4 submodule) and build it
set -e
cd "$(dirname "$0")"
git submodule update --init --recursive
make -C src/python_uarch_bench/deps/uarch-bench
