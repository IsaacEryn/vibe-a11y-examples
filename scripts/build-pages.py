#!/usr/bin/env python3
"""마크다운 원본에서 사이트 페이지를 생성한다. 한국어와 영어 두 벌을 만든다.

  book/vibe-a11y/prompts/README.md            -> prompts/index.html
  book/vibe-a11y/rules/accessibility-rules.md -> rules/index.html
  book/vibe-a11y/en/prompts/README.md         -> en/prompts/index.html
  book/vibe-a11y/en/rules/accessibility-rules.md -> en/rules/index.html

원본 md는 책 원고에서 생성되므로(writer 저장소의 조립 과정) 여기서는
md를 단일 소스로 삼아 HTML만 다시 만든다.

사용: python3 scripts/build-pages.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'book' / 'vibe-a11y'

HEAD = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="{css}">
<script src="../assets/theme.js"></script>
</head>
<body>
<a class="skip" href="#main">{skip}</a>

<header>
  <p class="topnav"><a href="../">{hub}</a></p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
</header>

<main id="main">
'''

FOOT = '''</main>

<footer>
{foot}
</footer>

<script src="../assets/copy.js" defer></script>
</body>
</html>
'''


def slugify(text, seen):
    base = re.sub(r'[^0-9A-Za-z가-힣]+', '-', text).strip('-').lower() or 'item'
    slug, n = base, 2
    while slug in seen:
        slug, n = f'{base}-{n}', n + 1
    seen.add(slug)
    return slug


def snippet(title, body, slug, label, level='h3', note='', name=''):
    """제목 + 복사 버튼 + (안내 한 문단) + 코드 블록 한 덩어리."""
    note = f'  <p>{note}</p>\n' if note else ''
    # 보이는 글이 같은 버튼이 여럿이면 name으로 구별한다. 보이는 글을 앞에 그대로 둔다(WCAG 2.5.3).
    name = f' aria-label="{html.escape(name)}"' if name else ''
    return f'''<section class="snippet" id="{slug}">
  <div class="snippet-head">
    <{level}>{html.escape(title)}</{level}>
    <button type="button" class="subtle" data-copy="{slug}-text"{name}>{label}</button>
  </div>
{note}  <pre id="{slug}-text">{html.escape(body)}</pre>
</section>
'''


REPO = 'https://github.com/IsaacEryn/vibe-a11y-examples'

# 언어별 문구. ko 값은 처음 이 스크립트에 박혀 있던 문자열 그대로다(한국어 출력이 바뀌지 않게).
LANGS = {
    'ko': dict(
        dir=SITE, path='book/vibe-a11y', lang='ko', css='../assets/site.css',
        skip='본문으로 건너뛰기', hub='실습 데모 목록',
        foot=('  <p>이 페이지는 <a href="{src}">{srcname}</a>에서 생성됩니다. 내용 수정은 원본 파일에서 합니다.</p>\n'
              '  <p>《접근성까지 챙기는 바이브 코딩》 실습 데모 ·\n'
              '     <a href="https://github.com/IsaacEryn/vibe-a11y-examples">GitHub 저장소</a></p>'),
        p_title='복사해서 쓰는 프롬프트 모음 — 접근성까지 챙기는 바이브 코딩',
        p_desc='책 본문에 등장하는 접근성 프롬프트 전문. 버튼 한 번으로 복사해 AI에게 그대로 붙여 넣으세요.',
        p_h1='복사해서 쓰는 프롬프트 모음',
        p_lede='책 본문에 등장하는 프롬프트입니다. 복사해서 쓰되, 대괄호로 표시한 부분은 프로젝트에 맞게 바꿔주세요.',
        p_toc='이 페이지의 프롬프트', p_copy='프롬프트 복사',
        p_note=('  <p class="lede">복사 버튼을 누르면 결과를 스크린리더에도 알려줍니다.\n'
                '     화면 변화를 시각 외의 방법으로 전달하는 방식으로, 책 14장에서 다루는 상태 메시지의 실제 예입니다.</p>'),
        r_title='접근성 규칙 세트 — 접근성까지 챙기는 바이브 코딩',
        r_desc='AI 규칙 파일에 붙여 넣는 웹 접근성 규칙. 책 8장의 기본 규칙(규칙 8-1)과 선택 추가(규칙 8-2) 전문.',
        r_h1='접근성 규칙 세트',
        r_lede=('책 8장에서 만드는 규칙입니다. 기본 규칙(규칙 8-1)만으로 시작해도 됩니다. '
                '색 팔레트나 영상, 저절로 움직이는 화면이 있거나, 이미 운영하는 서비스라면 '
                '<a href="#rules-optional">선택 추가(규칙 8-2)</a>에서 해당하는 묶음만 골라 기본 규칙 아래에 붙이세요.'),
        r_intro=('  <p>AI 코딩 도구가 매번 읽는 규칙 파일(CLAUDE.md, AGENTS.md, Cursor Rules 등)에\n'
                 '     붙여 넣으세요. 한 번 넣어두면 AI가 화면을 만들 때마다 읽습니다.\n'
                 '     기본 규칙의 각 묶음이 어느 장의 내용인지는 책 8장에 있습니다.</p>'),
        r_blocks=(
            dict(slug='rules', copy='규칙 8-1 기본 규칙 복사', note='모든 UI 작업에 적용하는 규칙입니다.'),
            dict(slug='rules-optional', copy='규칙 8-2 선택 추가 복사',
                 note='언제 넣는지는 묶음마다 제목에 적혀 있습니다. 복사하면 네 묶음이 모두 담기니, '
                      '해당 없는 묶음은 지우고 대괄호 부분은 프로젝트에 맞게 바꾸세요.'),
        ),
    ),
    'en': dict(
        dir=SITE / 'en', path='book/vibe-a11y/en', lang='en', css='../../assets/site.css',
        skip='Skip to main content', hub='All demos',
        foot=('  <p>This page is generated from <a href="{src}">{srcname}</a>. To change its content, edit that source file.</p>\n'
              '  <p><cite>Accessible Vibe Coding</cite> companion demos ·\n'
              '     <a href="https://github.com/IsaacEryn/vibe-a11y-examples">GitHub repository</a></p>'),
        p_title='Copy-and-paste prompts — Accessible Vibe Coding',
        p_desc='The full text of the accessibility prompts in the book. Copy one with a single button and paste it into your AI tool.',
        p_h1='Copy-and-paste prompts',
        p_lede='These are the prompts from the book, in chapter order. Copy them as they are, and change the parts in square brackets to fit your project.',
        p_toc='Prompts on this page', p_copy='Copy prompt',
        p_note=('  <p class="lede">When you press a copy button, the result is also announced to screen readers.\n'
                '     It is a working example of the status messages covered in Chapter 14 of the book.</p>'),
        r_title='Accessibility rule sets — Accessible Vibe Coding',
        r_desc='Web accessibility rules to paste into your AI rules file: the basic set (Rules 8-1) and the optional additions (Rules 8-2) from Chapter 8 of the book.',
        r_h1='Accessibility rule sets',
        r_lede=("The rules you build in Chapter 8 of the book. The basic rules (Rules 8-1) are enough to start. "
                "If your project has a color palette, video, or anything that moves on its own, or if it's already live, pick the groups that apply "
                'from the <a href="#rules-optional">optional additions (Rules 8-2)</a> and paste them under the basic rules.'),
        r_intro=('  <p>Paste these rules into the file your AI coding tool reads every time (CLAUDE.md, AGENTS.md, Cursor Rules, and so on).\n'
                 '     Once they are in place, the AI reads them every time it builds a screen.\n'
                 '     Chapter 8 of the book shows which chapters cover each group of the basic rules.</p>'),
        r_blocks=(
            dict(slug='rules', copy='Copy Rules 8-1, basic set', note='These rules apply to all UI work.'),
            dict(slug='rules-optional', copy='Copy Rules 8-2, optional additions',
                 note='Each group heading says when it applies. The button copies all four groups, so delete '
                      "the ones you don't need and replace the part in square brackets with your own values."),
        ),
    ),
}


def head(L, title, desc, h1, lede):
    return HEAD.format(lang=L['lang'], css=L['css'], skip=L['skip'], hub=L['hub'],
                       title=title, desc=desc, h1=h1, lede=lede)


def foot(L, rel):
    src = f'{REPO}/blob/main/{L["path"]}/{rel}'
    return FOOT.format(foot=L['foot'].format(src=src, srcname=rel))


def build_prompts(code='ko'):
    L = LANGS[code]
    md = (L['dir'] / 'prompts' / 'README.md').read_text()
    items = re.findall(r'^## (.+?)\n\n```text\n(.*?)\n```', md, re.S | re.M)
    seen, toc, body = set(), [], []
    for title, text in items:
        slug = slugify(title, seen)
        toc.append(f'<li><a href="#{slug}">{html.escape(title)}</a></li>')
        body.append(snippet(title, text, slug, L['p_copy'], name=f"{L['p_copy']}: {title}"))

    out = head(L, L['p_title'], L['p_desc'], L['p_h1'], L['p_lede'])
    out += ('  <nav class="toc" aria-labelledby="toc-title">\n'
            f'    <h2 id="toc-title">{L["p_toc"]}</h2>\n'
            '    <ul>\n'
            + '\n'.join('      ' + t for t in toc) +
            '\n    </ul>\n'
            '  </nav>\n\n'
            + L['p_note'] + '\n\n'
            '  <p class="copy-status" role="status" aria-live="polite" id="copy-status"></p>\n\n'
            + '\n'.join(body))
    out += foot(L, 'prompts/README.md')
    (L['dir'] / 'prompts' / 'index.html').write_text(out)
    return len(items)


def build_rules(code='ko'):
    L = LANGS[code]
    md = (L['dir'] / 'rules' / 'accessibility-rules.md').read_text()
    blocks = re.findall(r'^## (.+?)\n\n```markdown\n(.*?)\n```$', md, re.S | re.M)
    assert len(blocks) == len(L['r_blocks']), f'규칙 블록 수가 다릅니다: {len(blocks)}'
    intro = (L['r_intro'] + '\n\n'
             '  <p class="copy-status" role="status" aria-live="polite" id="copy-status"></p>\n\n')
    out = head(L, L['r_title'], L['r_desc'], L['r_h1'], L['r_lede']) + intro + \
        '\n'.join(snippet(title, body, B['slug'], B['copy'], level='h2', note=B['note'])
                  for (title, body), B in zip(blocks, L['r_blocks']))
    out += foot(L, 'rules/accessibility-rules.md')
    (L['dir'] / 'rules' / 'index.html').write_text(out)
    return ' + '.join(str(body.count('\n') + 1) for _, body in blocks)


if __name__ == '__main__':
    for code in LANGS:
        pre = '' if code == 'ko' else f'{code}/'
        print(f'{pre}prompts/index.html — 프롬프트 {build_prompts(code)}개')
        print(f'{pre}rules/index.html — 규칙 {build_rules(code)}줄')
