import Topbar from './Topbar';
import Footer from './Footer';

type NavKey = 'current' | 'daily' | 'weekly' | 'monthly' | 'yearly' | 'projects' | 'outcome';

interface Props {
  active: NavKey;
  children: React.ReactNode;
}

export default function PageShell({ active, children }: Props) {
  return (
    <>
      <Topbar active={active} />
      <main
        className="mx-auto"
        style={{
          maxWidth: 1280,
          padding: 'var(--sp-10) var(--sp-8) var(--sp-16)',
        }}
      >
        {children}
        <Footer />
      </main>
    </>
  );
}
