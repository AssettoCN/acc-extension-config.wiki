#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""wiki_l10n.py — CSP wiki 汉化校验/修复/报告工具

实现 tools/L10N_SPEC.md v1.0 的机器校验（Linear ASS-72）。

用法：
  python tools/wiki_l10n.py check [--group 组名] [--file 文件名]
  python tools/wiki_l10n.py fix    [--apply] [--group 组名] [--file 文件名]
  python tools/wiki_l10n.py report [--out 输出文件.md]

check 退出码：0 = 全绿；1 = 存在问题（legacy/落后/未翻译/元数据异常/侧栏断链）。
"""
import argparse
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH_DIR = os.path.join(ROOT, 'locale', 'zh-CN')
os.chdir(ROOT)

try:
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    pass

# ---------------------------------------------------------------------------
# 常量（与 L10N_SPEC.md / pages_inventory.json 对齐）
# ---------------------------------------------------------------------------

# 上游遗留重复页（已有 Unrelated 版本），不计入未翻译
EXCLUDE_EN = {'About-content-auto-updates-system-(CUP)'}

# 已知错标修正表（audit 2026-09-09 实证；归一化规则已覆盖，此表兜底）
FIX_SLUG = {
    'Digital Instruments': 'Cars-–-Digital-instruments',
    'Cars - Visually adjustable wings': 'Cars-–-Visually-adjustable-wings',
    'Body flex': 'Cars-–-Body-flex',
    'Cars - Steering': 'Cars-–-Steering',
    'Driver weight shift': 'Cars-–-Driver-weight-shift',
    'General - Filtering': 'General-–-Filtering',
}

RE_HASH = re.compile(r'^[0-9a-f]{7,40}$')
RE_TIME = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+08:00$')

PHYSICS_CARS = {
    'Cars-–-Aerodynamics', 'Cars-–-Body-flex', 'Cars-–-Brakes',
    'Cars-–-Driver-weight-shift', 'Cars-–-New-inputs-for-dynamic-controllers',
    'Cars-–-Physics-scripts', 'Cars-–-Powertrain', 'Cars-–-Setup-controllers',
    'Cars-–-Steering', 'Cars-–-Suspension', 'Cars-–-Cosmic-Suspension',
    'Cars-–-COSMIC-Suspension', 'Cars-–-Traction-Control',
    'Cars-–-Tyre-Physics', 'Cars-–-Tyre-Thermal-Models', 'Cars-–-Tyre-Types',
    'Cars-–-Helper-Tools', 'Cars-–-Enabling-extended-physics',
}
PHYSICS_TRACKS = {
    'Tracks-–-Enabling-extended-physics', 'Tracks-–-General-extended-physics-options',
    'Tracks-–-Custom-raycasting', 'Tracks-–-Collision-parameters',
    'Tracks-–-Dynamic-physics-objects', 'Tracks-–-Geometric-colliders',
    'Tracks-–-Surface-tweaks',
}
COMMON_CFG = {
    'General-–-Extra-FX-flags', 'General-–-Extra-FX-emissive',
    'General-–-Model-replacements', 'General-–-Shader-replacements',
    'General-–-Scene-queries', 'General-–-UV2', 'Mesh-adjustment',
}
CAR_INSTRUMENTS = {
    'Cars-–-Instruments-options', 'Cars-–-Analog-instruments',
    'Cars-–-Analog-odometers', 'Cars-–-Animations', 'Cars-–-Digital-instruments',
    'Cars-–-Emissive-objects', 'Cars-–-Extra-switches', 'Cars-–-Instruments-inputs',
    'Cars-–-LED-panels', 'Cars-–-Multichannel-emissives',
    'Cars-–-Vintage-tachometers',
}


def group_of(slug):
    """英文 slug → 重译组名（与 pages_inventory.json 一致）。"""
    if slug == 'Home':
        return '首页'
    if slug in COMMON_CFG:
        return '车辆与赛道通用配置'
    if slug.startswith('General-'):
        return '通用信息'
    if slug in PHYSICS_CARS:
        return '车辆物理'
    if slug in PHYSICS_TRACKS:
        return '赛道物理'
    if slug in ('Cars-–-General-options', 'Cars-–-About-guessed-configs',
                'Cars-–-Tips-and-tricks'):
        return '车辆配置-通用'
    if slug in CAR_INSTRUMENTS:
        return '车辆配置-仪表'
    if slug == 'Extra-Lights' or slug.startswith('Cars-'):
        return '车辆配置-杂项'
    if slug.startswith('Tracks-'):
        return '赛道配置'
    if slug.startswith('Post-processing-'):
        return '后期处理'
    if slug.startswith('Python-Apps-'):
        return 'Python应用'
    if slug == 'Misc-–-Server-extra-options':
        return '服务器'
    if slug == 'Misc-–-KN5-Encryption':
        return '杂项'
    if slug.startswith('Other-Things-'):
        return '其他事项'
    if slug.startswith('Unrelated-'):
        return '无关内容'
    return '未归类'


# ---------------------------------------------------------------------------
# 基础数据
# ---------------------------------------------------------------------------

def en_pages():
    return {f[:-3] for f in os.listdir('.')
            if f.endswith('.md') and not f.startswith('_')}


def zh_pages():
    return sorted(f for f in os.listdir(ZH_DIR)
                  if f.endswith('.md') and not f.startswith('_'))


def last_hash(slug, cache={}):
    if slug not in cache:
        out = subprocess.run(
            ['git', 'log', '-1', '--format=%h', '--', slug + '.md'],
            capture_output=True, text=True).stdout.strip()
        cache[slug] = out or None
    return cache[slug]


# ---------------------------------------------------------------------------
# 元数据解析
# ---------------------------------------------------------------------------

def parse_meta(path):
    """解析中文页头部（首个标题 + 紧随引用块；标题级别不限，兼容 v0 的 ### 页）。"""
    text = open(path, encoding='utf-8').read()
    lines = text.split('\n')
    h1 = ''
    h1_idx = None
    for i, l in enumerate(lines[:10]):
        m = re.match(r'^(#{1,6})\s+(.+?)\s*$', l)
        if m:
            h1 = m.group(2).strip()
            h1_idx = i
            break
    block = []
    i = (h1_idx + 1) if h1_idx is not None else 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    while i < len(lines) and lines[i].startswith('>'):
        block.append(lines[i])
        i += 1
    meta = {}
    for l in block:
        m = re.match(r'>\s*([^：:]+)[：:]\s*(.*?)\s*$', l)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
    meta['_h1'] = h1
    meta['_block'] = block
    meta['_version'] = ('v1' if '原文页面' in meta
                        else 'v0' if '原文标题' in meta
                        else 'none')
    return meta, text, lines


def resolve_slug(meta, ens=None):
    """v0「原文标题」→ 英文 slug。归一化 + 后缀唯一匹配，FIX 表兜底。"""
    if meta['_version'] == 'v1':
        return meta.get('原文页面') or None
    t = meta.get('原文标题', '').strip()
    if not t:
        return None
    if t in FIX_SLUG:
        return FIX_SLUG[t]
    ens = ens or en_pages()
    s = re.sub(r'\s+-\s+', '-–-', t)   # ASCII " - " → "-–-"
    s = re.sub(r'\s+', '-', s)          # 其余空白 → "-"
    if s in ens:
        return s
    low = s.lower()
    cands = [e for e in ens if e.lower().endswith(low)]
    if len(cands) == 1:
        return cands[0]
    return None


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------

def check(pages, ens):
    ok, legacy, outdated, errors, mapped = [], [], [], [], set()
    for f in pages:
        path = os.path.join(ZH_DIR, f)
        meta, _, _ = parse_meta(path)
        slug = resolve_slug(meta, ens)
        if meta['_version'] == 'none':
            errors.append((f, '元数据缺失（无 v0/v1 头）'))
            continue
        if meta['_version'] == 'v0':
            if slug is None:
                errors.append((f, 'v0「原文标题」无法解析为英文 slug: %r'
                               % meta.get('原文标题')))
            else:
                legacy.append((f, slug))
                mapped.add(slug)
            continue
        # v1
        problems = []
        if not meta.get('汉化标题'):
            problems.append('缺 汉化标题')
        if slug not in ens:
            problems.append('原文页面 %r 不存在' % slug)
        if not RE_HASH.match(meta.get('原文锚点', '')):
            problems.append('原文锚点格式非法: %r' % meta.get('原文锚点'))
        if not RE_TIME.match(meta.get('汉化时间', '')):
            problems.append('汉化时间非 ISO8601+08:00: %r' % meta.get('汉化时间'))
        if problems:
            errors.append((f, '；'.join(problems)))
            if slug and slug in ens:
                mapped.add(slug)
            continue
        mapped.add(slug)
        cur = last_hash(slug)
        if cur and meta['原文锚点'] != cur:
            outdated.append((f, slug, meta['原文锚点'], cur))
        else:
            ok.append((f, slug))
    untranslated = sorted(
        s for s in ens if s not in mapped and s not in EXCLUDE_EN)
    return ok, legacy, outdated, errors, untranslated


def check_sidebar(ens, mapped_zh_names):
    """根与 locale/zh-CN 两组 _Sidebar.md 的 wiki 内链逐个可达（双侧栏制，见规范第 3 节）。"""
    broken = []
    targets = ['_Sidebar.md', os.path.join(ZH_DIR, '_Sidebar.md')]
    for sb in targets:
        if not os.path.isfile(sb):
            if sb.endswith('zh-CN' + os.sep + '_Sidebar.md'):
                broken.append('(缺少 locale/zh-CN/_Sidebar.md)')
            continue
        text = open(sb, encoding='utf-8').read()
        for m in re.finditer(r'\[[^\]]+\]\(((?:[^()]|\([^()]*\))+)\)', text):
            t = m.group(1).strip()
            if not t or t.startswith(('#', 'http', 'mailto:')):
                continue
            page = t.split('#')[0]
            if not page:
                continue
            if not (os.path.isfile(page + '.md')
                    or page in mapped_zh_names
                    or os.path.isfile(os.path.join(ZH_DIR, page + '.md'))):
                broken.append('%s: %s' % (sb, page))
    return broken


# ---------------------------------------------------------------------------
# fix
# ---------------------------------------------------------------------------

def build_v1_block(h1, slug, anchor, when):
    return [
        '> 汉化标题：%s  ' % h1,
        '> 原文页面：%s  ' % slug,
        '> 原文锚点：%s  ' % anchor,
        '> 汉化时间：%s  ' % when,
    ]


def fix(pages, ens, apply=False):
    now = datetime.datetime.now(
        datetime.timezone(datetime.timedelta(hours=8))
    ).strftime('%Y-%m-%dT%H:%M:%S+08:00')
    planned, done, skipped = [], 0, []
    for f in pages:
        path = os.path.join(ZH_DIR, f)
        meta, text, lines = parse_meta(path)
        if meta['_version'] != 'v0':
            skipped.append((f, '非 v0（%s），跳过' % meta['_version']))
            continue
        slug = resolve_slug(meta, ens)
        if slug is None or slug not in ens:
            skipped.append((f, 'slug 无法解析，跳过'))
            continue
        anchor = last_hash(slug)
        new_block = build_v1_block(meta['_h1'] or f[:-3], slug, anchor, now)
        # 定位旧块
        h1_idx = next((i for i, l in enumerate(lines[:10])
                       if re.match(r'^#{1,6}\s+\S', l)), None)
        i = (h1_idx + 1) if h1_idx is not None else 0
        while i < len(lines) and not lines[i].strip():
            i += 1
        j = i
        while j < len(lines) and lines[j].startswith('>'):
            j += 1
        planned.append((f, meta.get('原文标题', ''), slug, anchor))
        if apply:
            new_lines = lines[:i] + new_block + lines[j:]
            open(path, 'w', encoding='utf-8', newline='\n').write(
                '\n'.join(new_lines))
            done += 1
    return planned, done, skipped


# ---------------------------------------------------------------------------
# 输出
# ---------------------------------------------------------------------------

def pick(args):
    ens = en_pages()
    pages = zh_pages()
    if args.file:
        name = os.path.basename(args.file.replace('\\', '/'))
        pages = [f for f in pages if f == name or f == args.file]
    if args.group:
        sel = []
        for f in pages:
            meta, _, _ = parse_meta(os.path.join(ZH_DIR, f))
            slug = resolve_slug(meta, ens) or ''
            if group_of(slug) == args.group or f == args.group:
                sel.append(f)
        pages = sel
    return pages, ens


def zh_page_names():
    return {f[:-3] for f in os.listdir(ZH_DIR)
            if f.endswith('.md') and not f.startswith('_')}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name in ('check', 'fix'):
        p = sub.add_parser(name)
        p.add_argument('--group')
        p.add_argument('--file')
        if name == 'fix':
            p.add_argument('--apply', action='store_true',
                           help='落盘（默认 dry-run）')
    p = sub.add_parser('report')
    p.add_argument('--out')
    args = ap.parse_args()
    if args.cmd == 'check':
        pages, ens = pick(args)
        ok, legacy, outdated, errors, untranslated = check(pages, ens)
        single = bool(args.file)
        if args.group:
            untranslated = [s for s in untranslated
                            if group_of(s) == args.group]
        broken = [] if single else check_sidebar(ens, zh_page_names())
        if single:
            untranslated = []
        print('== check（%d 个中文页）==' % len(pages))
        print('  ✅ v1 同步: %d' % len(ok))
        print('  📦 v0 待迁移(legacy): %d' % len(legacy))
        print('  ⏰ v1 落后原文: %d' % len(outdated))
        print('  ❌ 元数据异常: %d' % len(errors))
        print('  🈳 未翻译英文页: %d' % len(untranslated))
        print('  🔗 侧栏断链: %d' % len(broken))
        for f, slug in legacy:
            print('    [legacy] %s -> %s' % (f, slug))
        for f, slug, old, cur in outdated:
            print('    [落后] %s（%s: %s → %s）' % (f, slug, old, cur))
        for f, msg in errors:
            print('    [异常] %s: %s' % (f, msg))
        for s in untranslated:
            print('    [未译] %s（%s）' % (s, group_of(s)))
        for b in broken:
            print('    [断链] %s' % b)
        bad = (len(legacy) + len(outdated) + len(errors)
               + len(untranslated) + len(broken))
        print('结论: %s（问题 %d 项）' % ('全绿 ✅' if bad == 0 else '未通过 ❌', bad))
        sys.exit(0 if bad == 0 else 1)

    elif args.cmd == 'fix':
        pages, ens = pick(args)
        planned, done, skipped = fix(pages, ens, apply=args.apply)
        for f, old, slug, anchor in planned:
            print('  %s%s: 原文标题 %r -> 原文页面 %s（锚点 %s）'
                  % ('[DRY] ' if not args.apply else '[FIX] ', f, old, slug, anchor))
        for f, why in skipped:
            print('  [SKIP] %s: %s' % (f, why))
        print('计划迁移 %d 页%s' % (len(planned),
              '，已落盘 %d 页' % done if args.apply else '（dry-run，加 --apply 落盘）'))
        sys.exit(0)

    elif args.cmd == 'report':
        pages, ens = pick(argparse.Namespace(group=None, file=None))
        ok, legacy, outdated, errors, untranslated = check(pages, ens)
        today = datetime.date.today().isoformat()
        out = ['# wiki 汉化同步报告（%s）\n' % today]
        out.append('| 状态 | 数量 |\n| -- | -- |')
        out.append('| v1 同步 | %d |' % len(ok))
        out.append('| v0 待迁移 | %d |' % len(legacy))
        out.append('| v1 落后 | %d |' % len(outdated))
        out.append('| 元数据异常 | %d |' % len(errors))
        out.append('| 未翻译 | %d |' % len(untranslated))
        out.append('\n## 明细\n')
        for tag, rows in (('落后', outdated), ('异常', errors)):
            if rows:
                out.append('### %s\n' % tag)
                for r in rows:
                    out.append('- %s' % ' | '.join(str(x) for x in r))
        if untranslated:
            out.append('\n### 未翻译\n')
            out.extend('- %s（%s）' % (s, group_of(s)) for s in untranslated)
        text = '\n'.join(out) + '\n'
        if args.out:
            open(args.out, 'w', encoding='utf-8').write(text)
            print('已写入 %s' % args.out)
        else:
            print(text)


if __name__ == '__main__':
    main()
