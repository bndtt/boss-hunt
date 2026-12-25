#!/bin/sh
# The saving tests, and a look through the code itself: one file may fetch DataStoreService, and nothing may turn it on.
cd "$(dirname "$0")/.." || exit 1
bad() { echo "FAIL $1"; exit 1; }
[ "$(grep -c '^RealStore.ENABLED = false$' src/server/RealStore.luau)" = 1 ] || bad "RealStore.ENABLED is not false"
[ "$(grep -rnE 'ENABLED *= ' src | wc -l)" = "$(grep -rnE 'enabled = RealStore.ENABLED|^[^:]*:[0-9]*:RealStore.ENABLED = false$' src | wc -l)" ] || bad "something else sets ENABLED"
[ "$(grep -rl 'GetService("DataStoreService")' src)" = src/server/Main.server.luau ] || bad "another file fetches DataStoreService"
[ "$(grep -rnE 'GetDataStore|GetOrderedDataStore|GetGlobalDataStore|FindService|MemoryStoreService' src | grep -v '^src/server/RealStore.luau' | wc -l)" = 0 ] || bad "another file reaches a data store"
tools/bin/luau tests/main_store.luau -a "$(cat src/server/Main.server.luau)" || exit 1
exec tools/bin/luau tests/store.luau
