#!/usr/bin/env python3
"""离线查阅 EVO CRM 图表、图层、变量与布局。无需第三方包，无网络访问。"""
import argparse
import json
import math
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HOME = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((HOME / name).read_text(encoding='utf-8'))


CATALOG = read('references/catalog.json')
CARDS = CATALOG['cards']
SOURCE = CATALOG['source']
BY_SLUG = {x['slug']: x for x in CARDS}


def normalize(s):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFKC', s).casefold())


def key_for(s):
    s = s.strip()
    if '://' in s:
        u = urlsplit(s)
        if SOURCE['fileKey'] not in u.path.split('/'):
            raise ValueError('此链接不属于 EVO Crm 原文件。请按卡片名称检索。')
        s = parse_qs(u.query).get('node-id', [''])[0]
        if not s:
            raise ValueError('链接中缺少具体节点。')
    return s.replace('-', ':') if re.fullmatch(r'\d+-\d+', s) else s


def exact(s):
    key = key_for(s)
    if not normalize(key):
        raise ValueError('请给出卡片名、短名或原节点 ID。')
    if key.lower() in BY_SLUG:
        return BY_SLUG[key.lower()]
    if key.isdigit():
        key = '2560:' + key
    matches = [x for x in CARDS if x['id'] == key or any(
        normalize(t) == normalize(key) for t in [x['label'], x['figmaName'], *x['aliases']])]
    if len(matches) == 1:
        return matches[0]
    if matches:
        raise ValueError('匹配多张卡，请指定短名。' + '、'.join(c['slug'] for c in matches))
    raise ValueError('没有完全匹配的卡片。可运行 find 搜索候选项。')


def search(query):
    if not query.strip():
        return CARDS
    raw = key_for(query)
    q = normalize(raw)
    if not q:
        return []
    if re.fullmatch(r'(?:\d+:)?\d+', raw):
        full_id = raw if ':' in raw else '2560:' + raw
        if full_id == SOURCE['id']:
            return CARDS
        for row in CATALOG['rows']:
            if full_id == row['id']:
                return [BY_SLUG[k] for k in row['cards']]
        return [c for c in CARDS if c['id'] == full_id or any(
            part['id'] == full_id for part in c['parts'])]
    def has(*terms):
        return any(term in q for term in terms)
    multiple = has('多区', '几个区', '各个区域', '各区', '各大区', '各地', '各部门', '各团队',
                   '多个目标', '分公司', '区域对比', '区域间', '不同区域', '区之间', '区和')
    multiple |= bool(re.search(r'(?:[2-9]|[1-9]\d+|[两二三四五六七八九十多])个?(?:大区|区域|部门|团队)', q))
    multiple |= has('大区', '区域') and has('比较', '对比', '各自', '分别', '哪些')
    targets = has('目标', '达标', '达成', '完成率', '进度', '落后')
    shares_only = (has('来源','渠道') and has('百分比','占比','份额','比例')
                   and has('只有','仅有','仅知道','没有路径','缺少流量','只知道','只提供'))
    # 关注比较对象与所需维度。显式命名的图种优先于单个指标关键词。
    cues = {
        'bullet': multiple and targets and not has('指标卡', '仪表盘', '单个', '单张kpi'),
        'combo': has('赢单率','成交率') and has('金额','商机额','回款额','营收'),
        'heatmap': has('电话','跟进','触达','拜访') and has('活跃','频次','每天','每日','几次','次数','日期'),
        'sankey': has('来源','渠道','线索') and has('流向','到赢单','到成交','最终结果','路径'),
        'donut': shares_only,
        'restricted': has('权限不足','无权','没权限','没有权限','无权限','申请权限','无查看权限'),
        'empty': has('没有数据','没有记录','无记录','查不到','无结果','暂无数据','筛选后为空'),
        'ranking': has('排名','排前','排行','榜单','top10','前十名','前五名'),
        'boxplot': has('天数','周期') and has('分布','异常','中位','离群','分位'),
        'waterfall': has('管道','期初') and has('增加','减少','增减','变化','变动','净增','期末','变了'),
    }
    grams = set(re.findall(r'(?=([\u3400-\u9fff]{2}))',q))
    def score(c):
        names = [normalize(p) for p in [c['slug'], c['label'], c['figmaName'], *c['aliases']]]
        if q in names:
            return 500
        if q == normalize(c['category']):
            return 450
        bonus = 130 if cues.get(c['slug']) else 0
        if c['slug'] == 'donut' and shares_only:
            return 400
        phrases = [p for p in names if len(p) >= 2 and p in q
                   and (not p.isascii() or p == 'kpi' or len(p) >= 3)]
        if phrases:
            return 150 + max(map(len, phrases)) * 3 + len(set(phrases)) + bonus
        if bonus:
            return 180
        if any(q in p for p in names):
            return 120
        if len(q) >= 2 and q in normalize(c['intent'] + ' ' + c['fields']):
            return 60
        if len(q) < 3:
            return 0
        # 利用中文相邻词片段召回口语提问，完整名称和别名优先。
        labels = ' '.join(names)
        body = normalize(c['intent'])
        a = sum(g in labels for g in grams)
        b = sum(g in body for g in grams)
        return (3 * a + b) if a >= 2 or (a and b) or b >= 3 else 0
    ranked = sorted(((score(c), c) for c in CARDS), key=lambda pair: -pair[0])
    minimum = 120 if ranked[0][0] >= 150 else 0
    return [c for s, c in ranked if s > minimum]


def grid(width, spans, equal):
    if not math.isfinite(width) or width <= 0:
        raise ValueError('请提供有效的正数净宽。')
    if equal is not None:
        if spans or not 1 <= equal <= 4:
            raise ValueError('--equal 只接受 1 至 4 张，不能同时输入栏跨度。')
        if width <= (equal - 1) * 8:
            raise ValueError('净宽不足以容纳卡片之间的 8 px 槽。')
        positions = [(i * (width + 8) / equal, (width + 8) / equal - 8) for i in range(equal)]
        mode = '等分容器，复刻原行' if equal == 3 else '等分容器'
    else:
        if width <= 63 * 8:
            raise ValueError('净宽必须大于 504 px 才能容纳 64 栏和 63 个 8 px 槽。窄屏可用 --equal 1 单列重排。')
        if not spans or any(x < 16 or x > 64 for x in spans) or sum(spans) > 64:
            raise ValueError('每张卡需占 16 至 64 个整数栏，每行合计最多 64 栏。')
        unit = (width + 8) / 64
        positions = [(sum(spans[:i]) * unit, span * unit - 8) for i, span in enumerate(spans)]
        mode = '64 栏吸附'
    boxes = [{'x': round(x, 4), 'width': round(w, 4),
              **({'span': spans[i]} if spans else {})} for i, (x, w) in enumerate(positions)]
    return {'mode': mode, 'contentWidth': width, 'gap': 8, 'cards': boxes,
            'unusedColumns': 64 - sum(spans) if spans else 0}


def summary(c):
    return {k: c[k] for k in ('slug', 'label', 'id', 'size', 'intent')}


def walk(node):
    yield node
    for child in node.get('children', []):
        yield from walk(child)


def inspect_layer(c, node, depth, texts):
    root = read(c['layers'])
    if node:
        nid = key_for(node)
        if nid.isdigit():
            nid = '2560:' + nid
        root = next((n for n in walk(root) if n['id'] == nid), None)
        if root is None:
            raise ValueError('该图层不属于选定的原卡，副本请从新 ID 向下查。')
    if texts:
        return [{k: n[k] for k in ('id', 'characters', 'fontName', 'fontSize', 'width', 'height')}
                for n in walk(root) if n['type'] == 'TEXT']
    def trim(n, remaining):
        out = {k: v for k, v in n.items() if k != 'children'}
        children = n.get('children', [])
        if children:
            if remaining > 0:
                out['children'] = [trim(ch, remaining - 1) for ch in children]
            else:
                out['childCount'] = len(children)
        return out
    return trim(root, depth)


def row_info(index):
    row = CATALOG['rows'][index].copy()
    row['cards'] = [summary(BY_SLUG[c]) for c in row['cards']]
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('find', help='按业务词、图名或 Figma ID 找候选卡，缺省列出全部')
    p.add_argument('query', nargs='*')
    p.add_argument('--limit', type=int, default=31, choices=range(1, 32), metavar='N')
    p = sub.add_parser('show', help='查原节点、所需数据、复刻要点和预览路径')
    p.add_argument('card')
    p = sub.add_parser('layers', help='查原卡图层树或文本样式')
    p.add_argument('card')
    p.add_argument('--node', help='指定原卡内图层 ID')
    p.add_argument('--depth', type=int, default=1, choices=range(0, 13), metavar='0-12')
    p.add_argument('--texts', action='store_true', help='只列出文字图层')
    p = sub.add_parser('row', help='查原稿整行，不做栅格换算')
    p.add_argument('index', type=int, choices=range(12))
    p = sub.add_parser('grid', help='按去除左右边距后的净宽计算布局')
    p.add_argument('width', type=float)
    p.add_argument('spans', nargs='*', type=int, help='各卡占用的栏数，如 48 16')
    p.add_argument('--equal', type=int, help='等宽张数，三等分时沿用原稿的弹性行')
    p = sub.add_parser('tokens', help='按变量名、ID、色值或 Web、iOS 名称查询')
    p.add_argument('keyword', nargs='?', default='')
    args = parser.parse_args()
    try:
        if args.cmd == 'find':
            results = search(' '.join(args.query))[:args.limit]
            if not results:
                print('没有匹配项。运行 find 列出全部，或查看 references/index.md。', file=sys.stderr)
                return 1
            for c in results:
                print(c['slug'],c['label'],c['id'],'×'.join(map(str,c['size'])),c['intent'],sep='  ')
            return 0
        if args.cmd == 'show':
            result = dict(exact(args.card))
            result['previewPath'] = str(HOME / result['preview'])
        elif args.cmd == 'layers':
            result = inspect_layer(exact(args.card), args.node, args.depth, args.texts)
        elif args.cmd == 'row':
            result = row_info(args.index)
        elif args.cmd == 'grid':
            result = grid(args.width, args.spans, args.equal)
        elif args.cmd == 'tokens':
            result = read('references/tokens.json')
            keyword = args.keyword.casefold()
            result['tokens'] = [t for t in result['tokens'] if any(
                keyword in str(v).casefold() for v in t.values())]
            if not result['tokens']:
                raise ValueError('当前变量集没有匹配项。手写规范中的补充色见 references/design.md。')
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    sys.exit(main())
