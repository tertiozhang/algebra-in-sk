PYTHON ?= python3
CC ?= cc
CFLAGS ?= -O3 -std=c11 -Wall -Wextra -Werror
BUILD := ../build
EXT := $(shell $(PYTHON) -c 'import sysconfig; print(sysconfig.get_config_var("EXT_SUFFIX"))')
INC := $(shell $(PYTHON) -c 'import sysconfig; print(sysconfig.get_path("include"))')
LIB := $(BUILD)/_sknative$(EXT)
ifeq ($(shell uname -s),Darwin)
SHARED := -bundle -undefined dynamic_lookup
else
SHARED := -shared
endif

.PHONY: all python
all: python
python: $(LIB)

$(BUILD):
	mkdir -p $@

ifeq ($(shell uname -s),Darwin)
GPU := $(BUILD)/metal.o
FRAMEWORKS := -framework Metal -framework Foundation
$(BUILD)/probe.inc: probe.h | $(BUILD)
	$(PYTHON) -c 'import json,sys; print(json.dumps(sys.stdin.read()))' < $< > $@

$(BUILD)/metal.o: metal.m table.h sk.h $(BUILD)/probe.inc
	$(CC) $(CFLAGS) -fobjc-arc -I$(BUILD) -c $< -o $@
endif

$(LIB): sk.c sk.h dispatch.c dispatch.h python.c table.c table.h probe.h $(GPU) | $(BUILD)
	$(CC) $(CFLAGS) -fPIC -pthread $(SHARED) -I"$(INC)" sk.c table.c dispatch.c python.c $(GPU) $(FRAMEWORKS) -o $@

.PHONY: search
all: search
search: $(BUILD)/sk-search
$(BUILD)/sk-search: search.c sk.c sk.h dispatch.c dispatch.h table.c table.h probe.h $(GPU) | $(BUILD)
	$(CC) $(CFLAGS) -pthread sk.c table.c dispatch.c search.c $(GPU) $(FRAMEWORKS) -o $@

.PHONY: test test-metal sanitize legacy
$(BUILD)/test-sk: test.c sk.h sk.c dispatch.c dispatch.h table.h table.c probe.h | $(BUILD)
	$(CC) $(CFLAGS) -pthread -DSK_NO_METAL test.c sk.c table.c dispatch.c -o $@

legacy: $(BUILD)/sk-old-search
$(BUILD)/sk-old-search: ../research/reuse/search.cpp | $(BUILD)
	$(CXX) -O3 -std=c++17 $< -o $@

test: all $(BUILD)/test-sk
	$(BUILD)/test-sk
	SK_ENGINE=native $(PYTHON) -B test_engine.py
	SK_ENGINE=native $(PYTHON) -B ../research/reduction_peak.py
	SK_ENGINE=native $(PYTHON) -B test_dispatch.py
	$(BUILD)/sk-search --cpu --check > $(BUILD)/cpu-results.txt
	cmp ../research/reuse/results.txt $(BUILD)/cpu-results.txt

ifeq ($(shell uname -s),Darwin)
$(BUILD)/test-grid: test.c sk.h sk.c dispatch.c dispatch.h table.h table.c probe.h $(GPU) | $(BUILD)
	$(CC) $(CFLAGS) -pthread -DTEST_METAL test.c sk.c table.c dispatch.c $(GPU) $(FRAMEWORKS) -o $@

test-metal: all $(BUILD)/test-grid
	$(BUILD)/test-grid
	SK_ENGINE=native $(PYTHON) -B test_engine.py --metal
	SK_ENGINE=native SK_TEST_METAL=1 $(PYTHON) -B test_dispatch.py
	$(BUILD)/sk-search --metal --check > $(BUILD)/gpu-results.txt
	cmp ../research/reuse/results.txt $(BUILD)/gpu-results.txt
	$(BUILD)/sk-search --metal-rows --check > $(BUILD)/rows.txt
	cmp ../research/reuse/results.txt $(BUILD)/rows.txt
else
test-metal:
	@echo "Metal requires macOS"
	@exit 1
endif

sanitize: | $(BUILD)
	$(CC) -O1 -g -std=c11 -pthread -fsanitize=address,undefined -fno-omit-frame-pointer -DSK_NO_METAL test.c sk.c table.c dispatch.c -o $(BUILD)/sk-asan
	UBSAN_OPTIONS=halt_on_error=1 $(BUILD)/sk-asan

OLD := ../code/project/monadic
OLD_SRC := $(addprefix $(OLD)/,CMdCalculator.cpp CMdNode.cpp CMdMemory.cpp CMdPoint.cpp)
legacy: $(BUILD)/sk-2018
$(BUILD)/sk-2018: bench_2018.cpp sk.c sk.h $(OLD_SRC) | $(BUILD)
	$(CC) $(CFLAGS) -c sk.c -o $(BUILD)/bench-sk.o
	$(CXX) -std=c++11 -O3 -I$(OLD) bench_2018.cpp $(OLD_SRC) $(BUILD)/bench-sk.o -o $@

# Comprehensive checks. Keep timing separate from pass/fail assertions.
JOBS ?= 6
.PHONY: check check-metal
check-metal: test-metal
check check-metal: test sanitize
	$(BUILD)/sk-search --auto --check > $(BUILD)/auto-results.txt
	cmp ../research/reuse/results.txt $(BUILD)/auto-results.txt
	SK_ENGINE=native $(PYTHON) -B ../verify.py -j $(JOBS)
