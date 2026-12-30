#!/usr/bin/env python3
"""Build the Lua frontend archive using this compiler's exact shared headers."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMPILER = ROOT.parents[1]
NAME = "lua"
DISPLAY_NAME = "Lua"
SOURCE_ENDINGS = (".lua",)
CORE_CONTRACT = 2
MAKE_PREFIX = "LUA_FRONTEND"
ARCHIVE = "libziran-lua.a"
UNITS = (
    "lexer.c", "parser.c", "modules.c", "lower.c",
)
GUEST_SOURCES = ()
EXPORTS = (
    "lua_dump_tokens", "lua_language", "lua_lex_next", "lua_lex_peek", "lua_lex_start",
    "lua_lower", "lua_parse", "lua_token_name",
)
# The portable frontend restores its SDK libraries from prelink records.
REQUIRES = ()
PORTABLE_REQUIRES = REQUIRES
USES_TREE = False
USES_JVM = False
RECORD_PROVIDERS = (ROOT / "library_records.py",)


if __name__ == "__main__":
    tools = COMPILER / "tools/frontend_package.py"
    loader = {"__name__": "frontend_package", "__file__": str(tools)}
    exec(compile(tools.read_bytes(), str(tools), "exec"), loader)
    loader["package_main"](ROOT, __doc__)
