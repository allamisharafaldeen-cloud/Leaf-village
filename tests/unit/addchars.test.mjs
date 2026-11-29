/* tools/add_characters.py reads the mission kinds straight out of leaf-engine.js: both must list the same kinds */
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import E from '../../leaf-engine.js';
const TOOLS = fileURLToPath(new URL('../../tools/', import.meta.url));

test('the add-a-character tool knows every mission kind the engine counts, and the folder starts empty', () => {
  const r = spawnSync('python3', ['-c', 'import json, add_characters as A; print(json.dumps(sorted(A.engine_kinds())))'], {cwd:TOOLS, encoding:'utf8'});
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(JSON.parse(r.stdout), Object.keys(E.CUSTOM_KINDS).sort());
  const c = spawnSync('python3', ['add_characters.py', '--check'], {cwd:TOOLS, encoding:'utf8'});
  assert.equal(c.status, 0, c.stdout + c.stderr); assert.match(c.stdout, /No characters waiting|All good/);
  for(const f of E.CUSTOM_FORMS){ assert.ok(E.CUSTOM_KINDS[f.kind], f.id + ' has a known kind'); assert.match(f.from, /^\d{4}-\d{2}-\d{2}$/); }
});
