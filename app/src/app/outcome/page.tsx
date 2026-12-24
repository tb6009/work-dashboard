/* eslint-disable @next/next/no-img-element, @next/next/no-page-custom-font */
import Link from 'next/link';
import PageShell from '@/components/layout/PageShell';
import outcomes from '@/data/outcomes.json';
import covers from '@/data/outcome-covers.json';
import atlasCover from '@/data/atlas-cover.json';
import './works.css';

export const metadata = { title: 'jiniius Works' };
const no = (n: number) => String(n).padStart(2, '0');

export default function OutcomePage() {
  const [top, ...rest] = covers;
  const latest = outcomes[0]?.date ?? '';
  return (
    <PageShell active="outcome">
      <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@200;400;700&display=swap" />
      <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />
      <main className="wk">
        <div className="wk-head"><span></span><span>{latest} · {covers.length} projects · {outcomes.length} pages</span></div>
        <header className="wk-pad" style={{ paddingTop: 0 }}>
          <h1 className="wk-title"><small>jiniius</small><span>Works</span></h1>
          <p className="wk-lead">연구, 디자인, 기업 조사에서 만든 결과를 한 권으로 모았습니다. 최근에 갱신한 작업부터 실었습니다.</p>
        </header>
        <hr className="wk-rule" />

        <section className="wk-pad">
          <p className="wk-kicker">About</p>
          <div className="wk-about">
            <h2><a href="/jiniius-system/about.html" target="_blank" rel="noreferrer">jiniius system<img className="wk-shot" src="/jiniius-system/intro/compass-flow.svg" alt="지니어스 컴파스 진행 순서" style={{ marginTop: 16 }} /></a></h2>
            <div>
              <p style={{ marginTop: 0 }}>검색어와 후기에서 고객의 질문을 찾아, 지역 중소기업이 먼저 바꿀 일을 정하는 연구입니다. 결과는 지니어스 컴파스의 공백 지도와 방향 제안으로 나옵니다. 의왕시 디자인터칭데이 기업과 함께 진행합니다.</p>
              <p className="wk-links">
                <a href="/jiniius-system/about.html" target="_blank" rel="noreferrer">연구 소개 →</a>
                <a href="/jiniius-system/index.html" target="_blank" rel="noreferrer">jiniius 시스템 ↗</a>
              </p>
            </div>
          </div>
        </section>
        <hr className="wk-rule" />

        <section className="wk-pad">
          <p className="wk-kicker">Special</p>
          <div className="wk-about">
            <h2><Link href="/outcome/atlas">Atlas of AI Practice<img className="wk-shot" src={atlasCover.src} alt="Atlas of AI Practice 지도" style={{ marginTop: 16 }} /></Link></h2>
            <div>
              <p style={{ marginTop: 0 }}>2026년의 AI 작업을 폴더, 프로젝트, 시간의 흐름으로 그린 A1 지도입니다. 생각이 가지가 되는 과정을 한 장에 담았습니다.</p>
              <p className="wk-links"><Link href="/outcome/atlas">지도 펼치기 →</Link></p>
            </div>
          </div>
          <div className="wk-about" style={{ marginTop: 48 }}>
            <h2><a href="/image-case-studies/visual-grammar-spatial/index.html">이미지를 만드는 선택<img className="wk-shot" src="/outcome-covers/special-visual-grammar.jpg" alt="시각문법 수업 포스터 첫 화면" style={{ marginTop: 16 }} /></a></h2>
            <div>
              <p style={{ marginTop: 0 }}>앵글, 심도, 색, 렌즈 같은 선택을 AI 이미지로 비교하는 시각문법 수업 포스터입니다. 의도를 정하고, 고르고, 결과를 보며 고칩니다.</p>
              <p className="wk-links"><a href="/image-case-studies/visual-grammar-spatial/index.html">포스터 펼치기 →</a></p>
            </div>
          </div>
        </section>
        <hr className="wk-rule" />

        {top && (
          <section className="wk-pad">
            <p className="wk-kicker">Cover story</p>
            <div className="wk-cover">
              <a href={encodeURI(top.path)} target="_blank" rel="noreferrer"><img className="wk-shot" src={top.image} alt="" /></a>
              <div>
                <h2><a href={encodeURI(top.path)} target="_blank" rel="noreferrer">{top.group}</a></h2>
                <p className="wk-deck">{top.deck}</p>
                <p className="wk-meta">{top.latest} · {top.count} pages</p>
                <ul className="wk-sec">
                  {top.sections.map(s => <li key={s.path}><a href={encodeURI(s.path)} target="_blank" rel="noreferrer">{s.title}</a></li>)}
                </ul>
              </div>
            </div>
          </section>
        )}
        <hr className="wk-rule" />

        <section className="wk-pad">
          <p className="wk-kicker">Features</p>
          <div className="wk-grid">
            {rest.map((c, i) => (
              <article key={c.group}>
                <a href={encodeURI(c.path)} target="_blank" rel="noreferrer">
                  <img className="wk-shot" src={c.image} alt="" loading="lazy" />
                  <h3><span className="wk-no">{no(i + 2)}</span>{c.group}</h3>
                </a>
                <p className="wk-deck">{c.deck}</p>
                <p className="wk-meta">{c.latest} · {c.count} pages</p>
                {c.sections.length > 0 && (
                  <ul className="wk-sec">
                    {c.sections.slice(0, 3).map(s => <li key={s.path}><a href={encodeURI(s.path)} target="_blank" rel="noreferrer">{s.title}</a></li>)}
                  </ul>
                )}
              </article>
            ))}
          </div>
        </section>
        <hr className="wk-rule" />

        <section className="wk-pad">
          <p className="wk-kicker">Index · 전체 페이지</p>
          {covers.map(c => (
            <details key={c.group}>
              <summary><span>{c.group}</span><span className="wk-meta">{c.count}</span></summary>
              <ul>
                {outcomes.filter(o => o.group === c.group).map(o => (
                  <li key={o.path}><a href={encodeURI(o.path)} target="_blank" rel="noreferrer">{o.title}</a></li>
                ))}
              </ul>
            </details>
          ))}
        </section>
      </main>
    </PageShell>
  );
}
