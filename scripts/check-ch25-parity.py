#!/usr/bin/env python3
"""25장 보고서·해설의 한국어판과 영어판이 같은 사례에서 같은 수치와 분류를 보이는지,
그리고 5장 비교 페이지의 .send 규칙이 카드 밖으로 나가지 않게 box-sizing을 갖는지 검사한다.

  book/vibe-a11y/ch25/report.html   <-> en/ch25/report.html
  book/vibe-a11y/ch25/answers.html  <-> en/ch25/answers.html
  book/vibe-a11y/ch05/compare.html, en/ch05/compare.html 의 .send 규칙

수치의 기준은 axe-core 4.13이 시작 코드 세 페이지에서 실제로 보고하는 값이다
(색 대비 18건, 확대 차단 3건, 규칙 2개 실패, 통과 11개 → 84.6%). 값이 바뀌면 두 판을 함께 고친다.

사용: python3 scripts/check-ch25-parity.py   (실패하면 종료 코드 1)
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / 'book' / 'vibe-a11y'
EXPECT = {'before_pct': '84.6', 'before_issues': '21', 'before_rules': '2', 'after_pct': '100', 'after_issues': '0'}


class Grab(HTMLParser):
    """class별 글, 표 행(그룹 머리 포함), strong 글, h3 글을 모은다."""

    def __init__(self):
        super().__init__()
        self.stack = []
        self.by_class = {}
        self.rows = []      # ('grp', 글) 또는 ('row', [칸 글...])
        self.strong = []
        self.h3 = []
        self._cell = None
        self._row = None
        self._row_grp = False
        self._buf = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get('class') or '').split()
        self.stack.append((tag, cls))
        if tag == 'tr':
            self._row = []
            self._row_grp = 'grp' in cls
        if tag in ('td', 'th') and self._row is not None:
            self._cell = []
        if tag in ('strong', 'h3'):
            self._buf[tag] = []
        for c in cls:
            if c in ('num', 'sub'):
                self._buf[c] = []

    def handle_data(self, data):
        for k in self._buf:
            self._buf[k].append(data)
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if self.stack:
            _, cls = self.stack.pop()
        else:
            cls = []
        if tag in ('td', 'th') and self._cell is not None:
            self._row.append(''.join(self._cell).strip())
            self._cell = None
        if tag == 'tr' and self._row is not None:
            if self._row_grp:
                self.rows.append(('grp', self._row[0]))
            elif self._row and not all(c == '' for c in self._row):
                self.rows.append(('row', self._row))
            self._row = None
        if tag in ('strong', 'h3') and tag in self._buf:
            text = ''.join(self._buf.pop(tag)).strip()
            (self.strong if tag == 'strong' else self.h3).append(text)
        for c in cls:
            if c in ('num', 'sub') and c in self._buf:
                self.by_class.setdefault(c, []).append(''.join(self._buf.pop(c)).strip())


def grab(path):
    g = Grab()
    g.feed(path.read_text(encoding='utf-8'))
    return g


def digits(s):
    return re.findall(r'\d+(?:\.\d+)?', s)


def shape(cell):
    """칸의 숫자만 남기고, 숫자가 없는 칸(해결/Fixed, 전역/Global)은 '글'로 둔다."""
    d = digits(cell)
    return d if d else ['글']


def report_facts(g):
    nums, subs = g.by_class['num'], g.by_class['sub']
    rows, grp = [], 0
    for kind, v in g.rows:
        if kind == 'grp':
            grp += 1
        elif len(v) == 4:
            rows.append((grp, tuple(shape(v[2])), tuple(shape(v[3]))))
    return {'pct': nums, 'sub': [digits(s) for s in subs], 'rows': rows, 'groups': grp}


def answers_facts(g):
    tables = [tuple(tuple(digits(c)) for c in v) for kind, v in g.rows if kind == 'row']
    return {'table': tables, 'strong': [digits(s) for s in g.strong if digits(s)], 'h3': [tuple(digits(t)) for t in g.h3]}


def main():
    errs = []
    ko_r, en_r = report_facts(grab(SITE / 'ch25/report.html')), report_facts(grab(SITE / 'en/ch25/report.html'))
    for key in ko_r:
        if ko_r[key] != en_r[key]:
            errs.append(f'report.html {key}: ko={ko_r[key]} en={en_r[key]}')
    for name, r in (('ko', ko_r), ('en', en_r)):
        if r['pct'] != [EXPECT['before_pct'] + '%', EXPECT['after_pct'] + '%']:
            errs.append(f'{name} report.html 비율이 axe 측정값과 다름: {r["pct"]}')
        if r['sub'][0] != [EXPECT['before_issues'], EXPECT['before_rules']] or r['sub'][1] != [EXPECT['after_issues']]:
            errs.append(f'{name} report.html 건수·규칙 수가 axe 측정값과 다름: {r["sub"]}')
        if r['groups'] != 2:
            errs.append(f'{name} report.html 분류 묶음이 둘(자동·사람)이 아님: {r["groups"]}')
        auto = [x for x in r['rows'] if x[0] == 1]
        if len(auto) != 2 or sum(int(x[1][0]) for x in auto) != int(EXPECT['before_issues']):
            errs.append(f'{name} report.html 자동 검사 묶음이 axe가 보고한 둘(합 {EXPECT["before_issues"]})이 아님: {auto}')
    ko_a, en_a = answers_facts(grab(SITE / 'ch25/answers.html')), answers_facts(grab(SITE / 'en/ch25/answers.html'))
    for key in ko_a:
        if ko_a[key] != en_a[key]:
            errs.append(f'answers.html {key}: ko={ko_a[key]} en={en_a[key]}')
    for rel in ('ch05/compare.html', 'en/ch05/compare.html'):
        css = (SITE / rel).read_text(encoding='utf-8')
        m = re.search(r'\.send\s*\{([^}]*)\}', css)
        if not m or not re.search(r'box-sizing\s*:\s*border-box', m.group(1)):
            errs.append(f'{rel}: .send에 box-sizing:border-box가 없음(보내기 막대가 카드 밖으로 나옴)')
    for e in errs:
        print('실패:', e)
    print('통과' if not errs else f'실패 {len(errs)}건')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
