/* eslint-disable @next/next/no-page-custom-font */
import Link from 'next/link';
import PageShell from '@/components/layout/PageShell';
import poster from '@/data/atlas-poster.json';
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
          <div className="wk-poster" dangerouslySetInnerHTML={{ __html: poster.svg }} />
        </div>
      </main>
    </PageShell>
  );
}
