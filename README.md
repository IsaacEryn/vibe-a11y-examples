# vibe-a11y-examples

《접근성까지 챙기는 바이브 코딩》 — 복사해 붙여 넣는 AI 프롬프트로 만드는 웹 접근성 실전 가이드(WCAG·KWCAG 2.2)의
**실습 데모 사이트·예제 저장소**입니다.

Companion demos and examples for *Accessible Vibe Coding*, a book on web accessibility for people
who build with AI coding tools. The English demos live under `book/vibe-a11y/en/`.
See [English](#english) below.

## 데모 사이트

- **https://demo.codeslog.com/book/vibe-a11y/** (한국어)
- **https://demo.codeslog.com/book/vibe-a11y/en/** (English)
- 책에서 다루는 접근성 문제를 브라우저에서 직접 겪어볼 수 있습니다 — 마우스를 치우고
  <kbd>Tab</kbd> 키로, 가능하면 스크린리더로도 써보세요.

## ⚠️ 일러두기 — 의도된 나쁜 예

이 저장소의 "나쁜 예(bad)" 페이지들은 접근성 문제를 체험하기 위해 **의도적으로 잘못 만든
교보재**입니다. 각 페이지 상단에 고지가 있으며, 실제 서비스에서 그대로 사용하면 안 됩니다.
좋은 예(good) 페이지와 데모 허브는 자동 검사(axe)와 키보드로 점검하고 있습니다.
문제를 발견하시면 GitHub 이슈로 알려 주세요. 확인해서 고치겠습니다.

## 구성

| 경로 | 내용 |
|---|---|
| `book/vibe-a11y/` | 데모 허브 — 장별 체험 페이지 목록 |
| `book/vibe-a11y/ch07/`, `ch08/` … | 장별 데모 (집필 진행에 따라 추가) |
| `book/vibe-a11y/rules/` | 복사해서 쓰는 접근성 규칙(기본 규칙 8-1, 선택 추가 8-2) |
| `book/vibe-a11y/prompts/` | 본문의 "복사해서 쓰는 프롬프트" 모음 |
| `book/vibe-a11y/en/` | 영어판 데모. 한국어판과 같은 장 번호·같은 파일 이름 |

## 저자

권기표(Kipyo Kwon)

- 웹 접근성 자동 검사 서비스 [A11YCHK](https://www.a11ychk.com/ko)
- 기술 블로그 [codeslog](https://www.codeslog.com)

## 라이선스

이 저장소에 있는 것은 아래와 같이 나눠 씁니다. 책에 실린 것도 같은 기준입니다.

- **프롬프트·규칙 세트·템플릿**(`rules/`, `prompts/`, `en/rules/`, `en/prompts/`의 글):
  크리에이티브 커먼즈 저작자표시 4.0 국제 라이선스(CC BY 4.0).
  출처를 밝히면 복사·수정·재배포할 수 있습니다. 프롬프트나 규칙 세트 안에 들어 있는 코드 조각도 이 라이선스를 따릅니다.
  자세한 내용은 [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md).
- **예제 코드**(HTML·CSS·JavaScript, 실습 zip, `scripts/`): MIT 라이선스. [LICENSE](LICENSE).
- **책 본문 산문과 그림**은 이 저장소에 없습니다. 저작권은 저자 권기표에게 있습니다(All rights reserved).

---

## English

Companion demos and examples for *Accessible Vibe Coding: AI Prompts and Workflows for Web
Accessibility (WCAG 2.2)*.

### Demo site

- **https://demo.codeslog.com/book/vibe-a11y/en/**
- Try the accessibility problems from the book in your own browser. Put the mouse away and use
  <kbd>Tab</kbd>, and a screen reader if you can.

### A note on the "bad" examples

The "bad" pages in this repository are **broken on purpose** so you can experience accessibility
problems first-hand. Each one says so at the top. Don't copy them into your own app or site.
The "good" pages and the demo hub are checked with automated tests (axe) and with the keyboard.
If you find a problem, please open a GitHub issue and I'll look into it and fix it.

### What's here

| Path | Contents |
|---|---|
| `book/vibe-a11y/en/` | Demo hub, with a list of demos by chapter |
| `book/vibe-a11y/en/ch05/`, `ch07/` … | Demos for each chapter (same chapter numbers and file names as the Korean edition) |
| `book/vibe-a11y/en/rules/` | The accessibility rules to copy: the basic set (Rules 8-1) and the optional additions (Rules 8-2) |
| `book/vibe-a11y/en/prompts/` | Every copy-and-paste prompt in the book |

### Author

Kipyo Kwon

- [A11YCHK](https://www.a11ychk.com/en), an automated web accessibility testing service
- [codeslog](https://www.codeslog.com), a tech blog

### Licenses

The material in this repository is licensed as follows. The same terms apply to the book.

- **Prompts, rule sets, and templates** (the text in `rules/`, `prompts/`, `en/rules/`, and
  `en/prompts/`): Creative Commons Attribution 4.0 International (CC BY 4.0). You may copy, adapt,
  and share them if you give credit. Code snippets that appear inside a prompt or rule set are covered
  by the same license. See [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md).
- **Example code** (HTML, CSS, JavaScript, the practice ZIP files, and `scripts/`): MIT License.
  See [LICENSE](LICENSE).
- **The book's prose and illustrations** are not in this repository. They are © Kipyo Kwon, all rights reserved.
