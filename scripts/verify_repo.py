#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Repo checks for spark-prairie-fire (星火燎原).

Run:  python scripts/verify_repo.py
CI:   .github/workflows/verify.yml (push / pull_request)

Checks: required files, SKILL frontmatter fields, 123 criteria with four parts,
continuous numbering, cross references, quote balance / ASCII quotes, source
keys, version consistency, markdown file references, stale status strings.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BT = chr(96)

FILES = [
    'SKILL.md', '编一-事实.md', '编二-定性.md', '编三-矛盾.md', '编四-根源.md', '编五-形势.md',
    '编六-策略.md', '编七-检验.md', '编八-表达.md', '编九-防病.md',
    '样板册-三篇经典分析拆解.md', 'tests/scenarios.md', 'INSTALL.md', 'AGENTS.md', 'CLAUDE.md',
    'README.md', 'LICENSE', 'CHANGELOG.md', 'CHECKLIST.md', 'REVIEW.md', 'NOTICE.md',
    '.claude/skills/spark-prairie-fire/SKILL.md', '.agents/skills/spark-prairie-fire/SKILL.md',
    'scripts/verify_repo.py',
]

errors = []
ok = []


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


for f in FILES:
    if not os.path.exists(os.path.join(ROOT, f)):
        errors.append('missing required file: ' + f)
ok.append('required files present')

skill = read('SKILL.md')

# --- frontmatter -----------------------------------------------------------
m = re.match(r'^---\n(.*?)\n---\n', skill, re.S)
if not m:
    errors.append('SKILL.md has no frontmatter')
    fm = ''
else:
    fm = m.group(1)
for key in ['name', 'version', 'display_name', 'display_name_en', 'description_zh',
            'description_en', 'description', 'whenToUse']:
    if not re.search(r'^%s:\s*\S' % key, fm, re.M):
        errors.append('SKILL frontmatter missing key: ' + key)
if not re.search(r'^name:\s*spark-prairie-fire\s*$', fm, re.M):
    errors.append('SKILL name must be spark-prairie-fire')
ok.append('SKILL frontmatter fields present')

m = re.search(r'^version:\s*([0-9][0-9A-Za-z.\-]*)\s*$', fm, re.M)
version = m.group(1) if m else ''
changelog = read('CHANGELOG.md')
mc = re.search(r'^##\s+([0-9][0-9A-Za-z.\-]*)', changelog, re.M)
cl_ver = mc.group(1) if mc else ''
if version and version != cl_ver:
    errors.append('version mismatch: SKILL %s vs CHANGELOG top %s' % (version, cl_ver))
for f in ['README.md', 'CHECKLIST.md', 'NOTICE.md']:
    if version and version not in read(f):
        errors.append('version %s not mentioned in %s' % (version, f))
ok.append('version consistent: ' + (version or '?'))

# --- criteria --------------------------------------------------------------
BAN = ['编一-事实.md', '编二-定性.md', '编三-矛盾.md', '编四-根源.md', '编五-形势.md',
       '编六-策略.md', '编七-检验.md', '编八-表达.md', '编九-防病.md']
blocks = []
for i, fn in enumerate(BAN, 1):
    s = read(fn)
    parts = re.split(r'\n### 判据 ', s)[1:]
    ns = []
    for b in parts:
        head = b.split('\n')[0]
        num = head.split(' ')[0]
        ns.append(int(num.split('-')[1]))
        blocks.append((fn, num, b))
    if ns != list(range(1, max(ns) + 1)):
        errors.append('numbering gap in %s: %s' % (fn, ns))
    if not parts:
        errors.append('no criteria in ' + fn)

nums = [b[1] for b in blocks]
if len(nums) != 123:
    errors.append('expected 123 criteria, found %d' % len(nums))
if len(set(nums)) != len(nums):
    errors.append('duplicate criterion number')

bad = 0
for fn, num, b in blocks:
    for tag in ['【判据】', '【为什么】', '【失效条件】', '【出处】']:
        if b.count(tag) != 1:
            errors.append('%s: %s count %d' % (num, tag, b.count(tag)))
            bad += 1
    x = re.search(r'【失效条件】([^\n]*)', b)
    if not x or len(x.group(1).strip()) < 8:
        errors.append('%s: empty 失效条件' % num)
        bad += 1
    c = re.search(r'【出处】([^\n]*)', b)
    if not c or BT not in c.group(1):
        errors.append('%s: 出处 has no source key' % num)
        bad += 1
if bad == 0:
    ok.append('123 criteria: four parts + source keys complete')

# --- cross references ------------------------------------------------------
known = set(nums)
for f in ['SKILL.md', '样板册-三篇经典分析拆解.md', 'tests/scenarios.md'] + BAN:
    s = read(f)
    for mm in re.finditer(r'(?<![\d\-])([1-9]-\d{2})(?![\d])', s):
        if mm.group(1) not in known:
            errors.append('cross reference to missing criterion in %s: %s' % (f, mm.group(1)))
ok.append('cross references resolve')

# --- quote balance / ASCII quotes ------------------------------------------
mds = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in ('.git', '__pycache__')]
    for f in fn:
        if f.endswith('.md'):
            mds.append(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, '/'))
core = set(BAN + ['SKILL.md', '样板册-三篇经典分析拆解.md', 'tests/scenarios.md'])
for f in sorted(mds):
    s = read(f)
    for a, b in [('「', '」'), ('『', '』'), ('“', '”')]:
        if s.count(a) != s.count(b):
            errors.append('unbalanced %s/%s in %s' % (a, b, f))
    if f in core and ('"' in s or "'" in s):
        errors.append('ASCII quote found in skill doc %s' % f)
ok.append('quotes balanced; skill docs have no ASCII quotes')

# --- markdown file references ----------------------------------------------
allfiles = set()
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in ('.git', '__pycache__')]
    for f in fn:
        allfiles.add(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, '/'))
base = {os.path.basename(x) for x in allfiles}
for f in sorted(mds):
    s = read(f)
    for tok in re.findall(r'[^\s`*\[\]()（），。；：、]+\.md', s):
        tok = tok.strip('`')
        if '/' in tok:
            if tok not in allfiles and os.path.basename(tok) not in base:
                errors.append('broken md path in %s: %s' % (f, tok))
        else:
            if tok not in base:
                errors.append('broken md ref in %s: %s' % (f, tok))
ok.append('markdown file references resolve')

# --- stale status strings --------------------------------------------------
stale = ['批 3 待写', '待批 5', '78,595', '待写']
for f in sorted(mds):
    s = read(f)
    for kw in stale:
        if kw in s:
            errors.append('stale string in %s: %s' % (f, kw))
ok.append('no stale status strings')

# --- adapters --------------------------------------------------------------
for p in ['.claude/skills/spark-prairie-fire/SKILL.md', '.agents/skills/spark-prairie-fire/SKILL.md']:
    s = read(p)
    if 'name: spark-prairie-fire' not in s or 'root `SKILL.md`' not in s:
        errors.append('adapter pointer incomplete: ' + p)
ok.append('platform adapters present')

# --- report ----------------------------------------------------------------
print('spark-prairie-fire repo check  |  version %s  |  %d criteria  |  %d md files'
      % (version or '?', len(nums), len(mds)))
for x in ok:
    print('  ok   ' + x)
if errors:
    print('\nFAIL (%d):' % len(errors))
    for e in errors:
        print('  - ' + e)
    sys.exit(1)
print('\nALL CHECKS PASSED')
