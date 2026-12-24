/* eslint-disable @next/next/no-page-custom-font */
import Link from 'next/link';
import PageShell from '@/components/layout/PageShell';
import poster from '@/data/atlas-poster.json';
import story from '@/data/atlas-story.json';
import '../works.css';

export const metadata = { title: 'Atlas of AI Practice · jiniius' };

export default function AtlasPage() {
  return (
    <PageShell active="outcome">
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
      <main className="wk">
        <div className="wk-pad">
          <p className="wk-kicker"><Link href="/outcome">← Works</Link></p>
          <h1 style={{ fontSize: 34, fontWeight: 300, margin: '0 0 8px' }}>Atlas of AI Practice</h1>
          <p className="wk-deck">2026년 2월부터 12월까지의 AI 작업을 폴더, 프로젝트, 시간의 흐름으로 그린 A1 지도입니다.</p>
          <p className="wk-more"><Link href="/outcome/atlas/process">지도를 만든 과정 →</Link><a href="/outcome/insights.html">분야별 작업 방식 직접 눌러 보기 →</a><a href="/outcome/rhythm.html">일별 작업 리듬 →</a></p>
          <div className="wk-poster" dangerouslySetInnerHTML={{ __html: poster.svg }} />
        </div>
        <hr className="wk-rule" />

        <section className="wk-pad">
          <p className="wk-kicker">Insight</p>
          <h2 style={{ fontSize: 28, fontWeight: 300, margin: '0 0 8px' }}>분야마다, 일하는 방식이 다르다</h2>
          <p className="wk-deck">이미지·시각화는 시각 제작(64%), 개인 도구는 구현·자동화(35%), jiniius 조사는 검증·검수(51%) 태그가 가장 높게 붙었습니다.</p>
          <p className="wk-meta">작업 로그 섹션에 붙은 태그의 비율입니다. 작업 시간이나 성과를 뜻하지 않습니다. 2026-12-16 화면 기준.</p>
          <p className="wk-more"><a href="/outcome/insights.html">크게 보기 →</a></p>
          <iframe src="/outcome/insights.html" title="분야별 작업 방식 비교" style={{ width: '100%', height: 1100, border: '1px solid #e6e6e6' }} />
          <h2 style={{ fontSize: 28, fontWeight: 300, margin: '48px 0 8px' }}>일별 작업 리듬</h2>
          <p className="wk-meta">점은 파일 수정 시각입니다. 복사나 자동 생성도 섞일 수 있습니다.</p>
          <p className="wk-more"><a href="/outcome/rhythm.html">크게 보기 →</a></p>
          <iframe src="/outcome/rhythm.html" title="일별 작업 리듬" style={{ width: '100%', height: 1100, border: '1px solid #e6e6e6' }} />
        </section>
      </main>
    </PageShell>
  );
}
