#!/usr/bin/env python3
"""A large Lua chunk needs registers for live locals and a statement's temporaries."""
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[6]

with tempfile.TemporaryDirectory() as folder:
    work = Path(folder)
    source = work / 'chunk.lua'
    image = work / 'chunk.zx'
    source.write_text('local x, step = 1, 2\nlocal function get() return x end\n' +
                      'do local a = {x, step} if a[1] then x = a[1] + a[2] end end\n' * 600 +
                      'local function result() return get() + step end\nprint(result())\n')
    subprocess.run([ROOT / 'build/ziran-compile', 'source', source, '-o', image],
                   env=dict(os.environ, ZIRAN_ROOT=str(ROOT)), check=True, timeout=120)
    output = subprocess.check_output([ROOT / 'build/ziran-run', image], timeout=30)
    assert output == b'1203\n', output
    print('PASS Lua chunk register reuse across blocks and closures')
