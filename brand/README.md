# 에너지안보환경협회 브랜드·홍보 자료

새 작업 창(세션)에서도 계속 쓸 수 있도록 협회 홍보 자료를 모아 둔 폴더입니다.

## 폴더 구성

| 폴더 | 내용 |
|---|---|
| `logo/` | 협회 로고 컬러A 원본(PDF)과 투명 배경 PNG(600dpi) |
| `mascot/` | 마스코트 '에안이'(에너지 안보환경 수호자) 투명 배경 PNG. `_정리본`은 가장자리 배경 얼룩을 지운 썸네일용 |
| `thumbnails/` | 완성 썸네일 PNG와 `template/`(HTML 틀·렌더 스크립트) |
| `blog/` | 네이버 블로그 게시용 HWP 초안 |
| `tools/` | HWP 파일을 만들고 읽는 스크립트 |

## 도구 사용법

```bash
pip install python-hwpx olefile
```

- `tools/make_blog_hwp_example.py`: 블로그 초안을 HWPX로 만든 뒤 옛 한글에서도 열리는 HWP(5.x)로 바꿉니다.
  사용: `python3 tools/make_blog_hwp_example.py 출력.hwpx 출력.hwp`
- `tools/hwp_to_text.py`: HWP(5.x) 파일의 본문 글자를 뽑아냅니다.
  사용: `python3 tools/hwp_to_text.py 파일.hwp` (같은 위치에 `.txt` 생성)

## 썸네일 규칙 (지금까지 쓴 방식)

- 크기: 네이버 블로그용 정사각형 2160×2160 PNG
- 위쪽에 로고, 큰 제목 2줄, 실천 3단계, 오른쪽에 에안이와 말풍선, 맨 아래 띠
- 색: 남색 #10335C, 파랑 #1577C6, 주황 #F08A12, 초록 #6CC234, 노랑 #FFD43B (로고 색과 맞춤)

## 썸네일 다시 만들기

`thumbnails/template/thumb.html`의 글자를 고친 뒤 실행합니다(Playwright 필요).

```bash
cd brand/thumbnails/template
node shot.js "$PWD/thumb.html" "$PWD/../새_썸네일.png" 2
```
