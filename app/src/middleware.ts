import { auth } from '@/auth';
import { NextResponse } from 'next/server';

/** Routes that require authentication. The home page (/) stays public. */
const PROTECTED_PREFIXES = ['/daily', '/weekly', '/monthly', '/yearly', '/projects', '/v/'];

export default auth((req) => {
  const { pathname, searchParams } = req.nextUrl;

  const isProtected = PROTECTED_PREFIXES.some(p => pathname.startsWith(p));
  if (!isProtected) return;          // public
  if (!req.auth) {
    const url = new URL('/login', req.nextUrl.origin);
    url.searchParams.set('next', pathname + req.nextUrl.search);
    return NextResponse.redirect(url);
  }

  // 쿼리 주소(?w=, ?status=)를 미리 만들어 둔 정적 페이지(/v/...)로 넘긴다.
  // 페이지를 요청마다 서버에서 다시 그리지 않게 해서 CPU 사용을 줄인다.
  const seg = (v: string | null, d: string) => encodeURIComponent(v || d);
  let target: string | null = null;
  if (pathname === '/weekly') target = `/v/weekly/${seg(searchParams.get('w'), 'latest')}`;
  else if (pathname === '/daily') target = `/v/daily/${seg(searchParams.get('w'), 'latest')}`;
  else if (pathname === '/projects')
    target = `/v/projects/${seg(searchParams.get('status'), 'all')}/${seg(searchParams.get('type'), 'all')}`;
  if (target) return NextResponse.rewrite(new URL(target, req.nextUrl.origin));
});

export const config = {
  // exclude Next internals + auth API + static assets
  matcher: ['/((?!_next|api/auth|favicon.ico|.*\\..*).*)'],
};
