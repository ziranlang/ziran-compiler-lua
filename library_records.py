"""SDK library probes and source dependencies for Lua."""
from pathlib import Path

LUA = {
    'total.lua': ('local function total(t) local n = 0; for _,v in ipairs(t) do n = n + v end; '
                  'return n end; print("sum: " .. total({2,3,5})); print("count: " .. #{"a","b"})'),
    'families.lua': 'print(type(_G))',
}
LUA_UNITS = ('lua', 'state', 'number_format', 'location', 'number_parse', 'base', 'text',
             'bit', 'coroutine', 'debug', 'ffi', 'io', 'jit', 'os', 'package', 'string', 'table')

MODULE = Path(__file__).resolve().parents[4] / 'modules/lua'
GROUPS = {'lua': (LUA, {'lua-' + name: MODULE / (name + '.c') for name in LUA_UNITS})}

# Ordinary package identities, with one record per source file.
GROUPS['lua-json'] = (
    {'decode.lua': 'local json = require("ziran/lua/json")\nprint(json.decode("[1.25,2]", nil)[1])'},
    {'lua-json': MODULE / 'json.c'}, (MODULE / 'zx-package.json',))
DEFAULT_PREFIXES = {'lua': ('lua', 'lua-'), 'lua-json': ('lua', 'lua-')}
