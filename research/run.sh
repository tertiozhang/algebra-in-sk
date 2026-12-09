#!/bin/bash
# Run with bash run.sh. All build products and regenerated tables stay in a fresh directory.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
src="$here/../code/project/monadic"
work="$(mktemp -d "${TMPDIR:-/tmp}/monadic-check.XXXXXXXX")"
echo "Build and results: $work"
cd "$work"
sources=()
for f in "$src"/CMd*.cpp; do
  case ${f##*/} in
    CMdTimeCounter.cpp|CMdSourceBuilder.cpp) continue ;;  # x86-only timer and its unused caller
  esac
  sources+=("$f")
done
cxx="${CXX:-clang++}"
"$cxx" -std=c++11 -O2 -I"$src" -c "${sources[@]}"
"$cxx" -std=c++11 -O2 -I"$src" "$src/main.cpp" ./*.o -o solver
"$cxx" -std=c++11 -O2 -I"$src" "$here/check.cpp" ./*.o -o check
cp "$here/and.source" .
echo and.source | ./solver
cat and.result
grep -Fxq 'define:f=((s s) k)' and.result
grep -Fxq 'equ_result:true' and.result
./check "$src/circle.md" "$here"/../code/circle*.md
python3 -B "$here/analyze.py"
