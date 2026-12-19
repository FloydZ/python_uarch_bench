#!/usr/bin/env bash
# fetch uarch-bench (and its libpfm4 submodule) and build it
set -e
cd "$(dirname "$0")"
git submodule update --init --recursive
# USE_LIBPFC=0: libpfc kernel module does not build on recent kernels
make -C src/python_uarch_bench/deps/uarch-bench USE_LIBPFC=0
