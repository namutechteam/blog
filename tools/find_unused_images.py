#!/usr/bin/env python3
"""안 쓰는 그림을 찾는다.

글을 지워도 그림은 저장소에 남는다. 글 파일에는 그림 자체가 아니라 그림의
주소만 적혀 있어서, 글을 지우는 것은 주소가 적힌 쪽지를 버리는 일이기
때문이다. 그래서 쌓인 그림을 따로 치워야 한다.

판정은 보수적으로 한다. 파일 이름이 저장소 어딘가에 글자로 한 번이라도
나오면 "쓰는 중"으로 본다. 글이 그림을 가리키는 방법이 여러 가지라서다.

    thumbnail: /blog/assets/img/a.png          머리말
    ![](/blog/assets/img/a.png)                마크다운
    {% include figure.liquid path="assets/img/a.png" %}   Liquid
    background: url("../img/a.png")            스타일시트

이름만 보고 판정하므로, 주소를 조각내어 조립하는 코드가 있으면 못 찾는다.
지금 저장소에는 그런 코드가 없다. 생기면 이 파일을 고쳐야 한다.

실수로 지우면 곤란한 그림은 KEEP 에 적어 둔다.
"""
import os
import re
import subprocess
import sys

IMG_DIR = "assets/img"

# 글이 가리키지 않아도 지우면 안 되는 것들.
# 브랜드 자산은 보통 _config.yml 이나 스타일시트가 가리키므로 아래 검사에
# 걸리지만, 한 군데서 빠지는 날 로고가 사라지면 곤란하므로 못 박아 둔다.
KEEP = re.compile(
    r"^(namuict-logo|deinon|protein-hero|contour-tile|favicon|apple-touch)",
)

# 그림을 찾을 때 뒤지지 않을 곳.
# assets/img 자신을 뒤지면 파일이 제 이름을 가지고 있어 전부 "쓰는 중"이 된다.
SKIP_DIRS = {".git", "_site", ".jekyll-cache", "node_modules", "vendor", IMG_DIR}


def tracked_images():
    # -z 로 받는다. 그냥 받으면 git 이 한글 이름을 "\354\212\244..." 로
    # 따옴표에 싸서 돌려줘, 그 글자로는 파일을 못 연다.
    out = subprocess.run(
        ["git", "ls-files", "-z", IMG_DIR],
        capture_output=True, check=True,
    ).stdout.decode("utf-8")
    return [p for p in out.split("\0") if p.strip()]


def haystack():
    """저장소의 글자 파일을 전부 이어 붙인 것."""
    chunks = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [
            d for d in dirs
            if d not in SKIP_DIRS
            and os.path.relpath(os.path.join(root, d), ".") not in SKIP_DIRS
        ]
        for name in files:
            path = os.path.join(root, name)
            if os.path.getsize(path) > 2_000_000:
                continue
            try:
                with open(path, encoding="utf-8") as fh:
                    chunks.append(fh.read())
            except (UnicodeDecodeError, OSError):
                continue  # 그림·글꼴 같은 이진 파일
    return "\n".join(chunks)


def main():
    text = haystack()
    unused = []
    for path in tracked_images():
        name = os.path.basename(path)
        if KEEP.match(name):
            continue
        # 확장자를 뗀 이름으로도 찾는다. al-folio 가 그림을 여러 크기로
        # 만들면서 a.png -> a-480.webp 처럼 이름을 바꿔 쓰기 때문이다.
        stem = os.path.splitext(name)[0]
        if name in text or stem in text:
            continue
        unused.append(path)

    for path in sorted(unused):
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
