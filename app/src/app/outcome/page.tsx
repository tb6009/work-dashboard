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
          <p className="wk-kicker">About · jiniius system</p>
          <figure className="wk-fig">
            <img src="/jiniius-system/intro/sankey.svg" alt="검색 문구 131개가 구매 여정, 검색 의도, 브랜드명 포함 여부로 나뉘는 생키 다이어그램" />
            <figcaption>대표 이미지 · 꽁래쉬 조사의 검색 자동완성 문구 131개. 브랜드명 없이 제품을 찾는 문구가 102개입니다.</figcaption>
          </figure>
          <div className="wk-about">
            <h2>웹 데이터에서 찾는<br />기업의 다음 행동</h2>
            <div>
              <p style={{ marginTop: 0 }}>지니어스는 디자인대학 교수이자 연구자가 시작한 프로젝트입니다. 웹에서 관찰한 고객의 관심과 불편이 지역 중소기업의 결정에 어떤 도움을 주는지 연구합니다. 검색어와 후기에서 고객의 질문을 찾고, 기업의 설명과 비교해 무엇을 먼저 바꿀지 제안합니다.</p>
              <div className="wk-steps">
                <div><b>관찰</b>조사 범위를 정하고, 검색 추천과 공개 후기를 같은 조건으로 반복 수집합니다.</div>
                <div><b>해석</b>검색 관계망과 군집을 살펴 고객의 질문을 정리하고 기업의 답과 대조합니다.</div>
                <div><b>검증</b>바꿀 일의 순서를 정하고, 변경 전후를 같은 기준으로 비교합니다.</div>
              </div>
              <p className="wk-meta">검색 추천은 화면에 노출된 관계이며 실제 구매 경로나 매출을 뜻하지 않습니다.</p>
              <p className="wk-links">
                <a href="/jiniius-system/index.html" target="_blank" rel="noreferrer">jiniius 시스템 ↗</a>
                <a href="/jiniius-system/about.html" target="_blank" rel="noreferrer">연구 소개 ↗</a>
              </p>
            </div>
          </div>
          <div className="wk-shots">
            {([['report', '에버티/index.html', '기업별 종합 보고서'], ['network', '꽁래쉬/04_UI/02_꽁래쉬_5대군집_공백_심화보드.html', '검색 군집과 공백'],
              ['eda', '에버티/03_분석/03_에버티_EDA_foundation2.html', '탐색적 데이터 분석'], ['dashboard', '디자인터칭데이_9개사/dashboard.html', '의왕 참가 기업 대시보드']] as const).map(([img, path, label]) => (
              <a key={img} href={encodeURI('/jiniius-system/' + path)} target="_blank" rel="noreferrer">
                <img className="wk-shot" src={`/jiniius-system/intro/${img}.jpg`} alt={label} loading="lazy" />
                <span>{label}</span>
              </a>
            ))}
          </div>
          <div className="wk-about" style={{ marginTop: 40 }}>
            <h2>연구 내용과<br />기대 효과</h2>
            <div>
              <p style={{ marginTop: 0 }}>검색 자동완성, 공개 후기, 기업의 상품 화면을 함께 읽습니다. 검색 관계망, 탐색적 데이터 분석, 디자인 진단을 기업별 보고서 한 권으로 묶습니다.</p>
              <ul>
                <li>상세 페이지와 포장에서 먼저 바꿀 것을 근거를 가지고 정합니다.</li>
                <li>한정된 광고비를 쓸 검색어와 문구의 후보를 좁힙니다.</li>
                <li>바꾼 뒤 같은 기준으로 비교해 다음 결정을 내립니다.</li>
              </ul>
              <p className="wk-meta">기대 효과입니다. 매출이나 전환 효과는 아직 검증 전입니다.</p>
            </div>
          </div>
          <div className="wk-about" style={{ marginTop: 40 }}>
            <h2>의왕시·경기도<br />기업과의 협업</h2>
            <p style={{ margin: 0 }}>지니어스는 지역 기업의 발전을 위해 지원을 받아 협업합니다. 2026년 의왕시 디자인터칭데이는 의왕시와 AIPLUS 문화예술기술융합앵커사업단이 주관하고, AGU벤처기업협회와 의왕시여성기업인협의회가 협력합니다. 재원은 RISE Value-up 지원과 의왕시 앵커 예산입니다.</p>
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
