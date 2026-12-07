# 2026 의왕시 디자인터칭데이 기업분석 배포 사이트 (`99_배포사이트`)

이 폴더는 외부 상위 경로 의존성이 전혀 없는 **독립 정적 웹사이트 번들**입니다.

## 바로 배포하는 방법 (3가지)
1. **Netlify Drop (가장 빠름 · 10초)**: https://app.netlify.com/drop 접속 후 이 폴더(`99_배포사이트`) 또는 `2026_의왕시_디자인터칭데이_기업분석사이트.zip`을 드래그 앤 드롭합니다.
2. **Cloudflare Pages**: Cloudflare 대시보드 → Workers & Pages → Create → Direct Upload에서 `99_배포사이트` 폴더 또는 ZIP 파일을 올립니다.
3. **GitHub Pages / Vercel**: 이 폴더를 저장소 루트(또는 `docs/`)에 올리면 즉시 정적 사이트로 배포됩니다.

## 로컬 미리보기
```bash
python3 -m http.server 8765 --directory .
```
브라우저에서 `http://127.0.0.1:8765/` 접속.
