# NamuICT Research Blog

NamuICT R&D Center 의 연구 블로그 소스입니다.
구조 예측, 단백질·펩타이드 설계, co-folding 에 관한 작업 기록을 영문과 한국어로 싣습니다.

**사이트: https://namutechteam.github.io/blog/**

---

## 글 추가하기

글은 `_posts/` 에 마크다운으로 넣습니다. 파일 이름은 `YYYY-MM-DD-슬러그.md` 형식입니다.

**영문과 한국어를 한 쌍으로 만듭니다.** 한국어판은 파일 이름 끝에 `-ko` 를 붙이고,
서로를 `alt_url` 로 가리켜 머리말의 언어 전환 버튼이 동작하게 합니다.

```
_posts/2026-12-01-keap1-nrf2-peptide-design.md      영문
_posts/2026-12-01-keap1-nrf2-peptide-design-ko.md   한국어
```

머리말(front matter)은 이렇게 씁니다.

```yaml
---
layout: post
title: "제목"
date: 2026-12-01 01:00:00
lang: ko                                        # en 또는 ko
permalink: /ko/blog/2026/슬러그/                 # 한국어판에만 — 영문판은 생략
alt_url: /blog/2026/슬러그/                      # 반대쪽 언어판 주소
description: 목록과 검색 결과에 나오는 한두 문장
tags: 펩타이드설계 단백질설계
categories: 설계
thumbnail: assets/img/post-슬러그-toc.png
toc:
  sidebar: right
  collapse: expanded
---
```

그림은 `assets/img/` 에 넣고 본문에서 이렇게 부릅니다.

```liquid
{% include figure.liquid loading="eager" path="assets/img/파일명.png"
   class="img-fluid" alt="그림을 설명하는 문장" %}
```

논문에서 가져온 그림은 캡션에 **어느 Figure 인지와 출처**를 적습니다.

### 발행 전까지는 커밋하지 않습니다

이 저장소는 공개입니다. 커밋한 내용은 지워도 기록에 남아 누구나 꺼내 볼 수 있습니다.
초고는 로컬에 두고, 발행할 준비가 된 글만 커밋하세요.
논문 원본 PDF 처럼 공개하면 안 되는 자료는 이 저장소 안에 두지 않습니다.

## 로컬에서 미리 보기

Ruby 환경을 따로 맞출 필요 없이 도커로 띄웁니다.

```bash
docker run --rm -v "$PWD:/srv/jekyll" -p 4000:4000 \
  -u "$(id -u):$(id -g)" \
  amirpourmand/al-folio:latest \
  bundle exec jekyll serve --host 0.0.0.0
```

브라우저에서 http://localhost:4000/blog/ 로 들어갑니다.
`_config.yml` 의 `baseurl` 이 `/blog` 이므로 주소 끝의 `/blog/` 를 빼먹지 마세요.

## 배포

`main` 에 push 하면 GitHub Actions 가 자동으로 처리합니다.

```
main 에 push
  → Jekyll 빌드 (JEKYLL_ENV=production)
  → purgecss 로 미사용 CSS 제거
  → 결과물을 gh-pages 브랜치에 올림
  → GitHub Pages 가 gh-pages 를 서빙
```

손으로 `gh-pages` 브랜치를 건드릴 일은 없습니다.
진행 상황은 [Actions 탭](https://github.com/namutechteam/blog/actions)에서 볼 수 있습니다.

## 디렉터리

| 경로 | 내용 |
|---|---|
| `_posts/` | 글 |
| `_pages/` | 소개·목록·404 페이지 |
| `_layouts/`, `_includes/` | 템플릿 |
| `_sass/_custom.scss` | NamuICT 브랜드 스타일 (테마 기본값을 덮어씁니다) |
| `assets/img/` | 로고·마스코트·글에 쓰는 그림 |
| `tools/` | 마스코트와 배경 패턴을 만든 파이썬 스크립트 (사이트에는 게시되지 않습니다) |
| `_config.yml` | 사이트 설정 |

## 만든 기반

[al-folio](https://github.com/alshedivat/al-folio) 를 기반으로 만들었습니다. MIT 라이선스이며
원 저작권 표시는 [LICENSE](LICENSE) 에 있습니다.
