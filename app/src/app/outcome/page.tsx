import PageShell from '@/components/layout/PageShell';
import outcomes from '@/data/outcomes.json';

type Item = (typeof outcomes)[number];

export const metadata = { title: 'Work Outcome' };

function Row({ item, showGroup }: { item: Item; showGroup?: boolean }) {
  return (
    <li style={{ display: 'flex', gap: 'var(--sp-4)', padding: '6px 0', borderBottom: 'var(--border-1)', fontSize: 'var(--text-sm)' }}>
      <span style={{ color: 'var(--gray-400)', flexShrink: 0, width: 88 }}>{item.date}</span>
      <a href={encodeURI(item.path)} target="_blank" rel="noreferrer" style={{ color: 'var(--black)', flex: 1 }}>{item.title}</a>
      <span style={{ color: 'var(--gray-400)', fontSize: 'var(--text-xs)' }}>{showGroup ? item.group : item.sub}</span>
    </li>
  );
}

export default function OutcomePage() {
  // outcomes.json은 최신순으로 저장돼 있어, 묶음도 최근 갱신 순서가 된다.
  const groups = new Map<string, Item[]>();
  for (const item of outcomes) {
    if (!groups.has(item.group)) groups.set(item.group, []);
    groups.get(item.group)!.push(item);
  }
  const h2 = { fontSize: 'var(--text-lg)', fontWeight: 700, margin: 'var(--sp-10) 0 var(--sp-4)' } as const;

  return (
    <PageShell active="outcome">
      <h1 style={{ fontSize: 'var(--text-2xl)', fontWeight: 700 }}>Work Outcome</h1>
      <p style={{ color: 'var(--gray-500)', fontSize: 'var(--text-sm)' }}>
        사이트에 올린 결과 페이지 {outcomes.length}개 · 묶음 {groups.size}개. 날짜는 사이트에 처음 올린 날입니다.
      </p>

      <h2 style={h2}>최근 30개</h2>
      <ul style={{ listStyle: 'none', padding: 0 }}>
        {outcomes.slice(0, 30).map(i => <Row key={i.path} item={i} showGroup />)}
      </ul>

      <h2 style={h2}>프로젝트별 전체</h2>
      {[...groups].map(([name, items]) => (
        <details key={name} style={{ border: 'var(--border-1)', background: 'var(--white)', padding: 'var(--sp-4)', marginBottom: 'var(--sp-3)' }}>
          <summary style={{ cursor: 'pointer', fontWeight: 600 }}>
            {name} <span style={{ color: 'var(--gray-400)', fontWeight: 400 }}>{items.length}개 · 최근 {items[0].date}</span>
          </summary>
          <ul style={{ listStyle: 'none', padding: 0, marginTop: 'var(--sp-3)' }}>
            {items.map(i => <Row key={i.path} item={i} />)}
          </ul>
        </details>
      ))}
    </PageShell>
  );
}
