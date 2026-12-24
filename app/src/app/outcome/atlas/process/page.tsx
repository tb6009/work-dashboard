/* eslint-disable @next/next/no-page-custom-font */
import Link from 'next/link';
import PageShell from '@/components/layout/PageShell';
import story from '@/data/atlas-story.json';
import '../../works.css';

export const metadata = { title: '지도를 만든 과정 · jiniius' };

export default function AtlasProcessPage() {
  return (
    <PageShell active="outcome">
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
      <main className="wk">
        <section className="wk-pad">
          <p className="wk-kicker"><Link href="/outcome/atlas">← Atlas of AI Practice</Link></p>
          <h1 style={{ fontSize: 34, fontWeight: 300, margin: '0 0 8px' }}>지도를 만든 과정</h1>
          <p className="wk-deck">레퍼런스 12장을 보고, 폴더 줄기에서 프로젝트가 갈라지는 A1 세로 지면을 정했습니다. 그 뒤 구조를 여러 번 바꿔 보았습니다.</p>
          <div className="wk-steps6">
            {story.steps.map((x) => (
              <figure key={x.v}>
                <img src={x.src} alt={`${x.v} ${x.title}`} />
                <figcaption><b>{x.v} {x.title}</b>{x.note}</figcaption>
              </figure>
            ))}
          </div>
          <p className="wk-more"><Link href="/outcome/atlas">완성한 지도 보기 →</Link><a href="/outcome/insights.html">분야별 작업 방식 보기 →</a></p>
        </section>
      </main>
    </PageShell>
  );
}
