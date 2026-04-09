# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

네이버 블로그 자동 포스팅 스크립트. Playwright 기반 브라우저 자동화로 로그인 후 블로그 글을 작성/게시한다.

## Setup

```bash
pip install playwright python-dotenv
playwright install chromium
```

`.env` 파일 생성:
```
NAVER_USERNAME=네이버아이디
NAVER_PASSWORD=비밀번호
```

## Running

```bash
python naver_blog.py
```

## Architecture

단일 파일 구조 (`naver_blog.py`):

- **`BlogPost`** (dataclass) — 포스트 데이터 모델 (title, content, tags, category)
- **`NaverBlogAutomation`** — 자동화 클래스
  - `_login()` — 키보드 입력 방식으로 로그인 (봇 탐지 우회)
  - `post()` — 브라우저 컨텍스트 생성 후 로그인 → 포스팅 수행, 게시된 URL 반환
  - `_write_post()` — Smart Editor 3 iframe 내부에서 제목/본문/태그 입력 후 게시

## Key Implementation Notes

- 네이버 Smart Editor 3는 `iframe#mainFrame` 안에 렌더링됨 → `frame_locator`로 접근
- 본문 입력은 `page.keyboard.type()`으로 처리 (`.fill()`은 contenteditable에서 동작 안 함)
- 로그인 시 `page.fill()` 대신 `keyboard.type(delay=80)`을 사용해 봇 탐지 회피
- `headless=False`가 기본값 — 캡차 발생 시 사용자가 직접 처리 가능
