import { auth } from '@/auth';
import { NextResponse } from 'next/server';

/** Routes that require authentication. The home page (/) stays public. */
const PROTECTED_PREFIXES = ['/daily', '/weekly', '/monthly', '/yearly', '/projects', '/outcome', '/v/'];

export default auth((req) => {
  const { pathname, searchParams } = req.nextUrl;

  const isProtected = PROTECTED_PREFIXES.some(p => pathname.startsWith(p));
  if (!isProtected) return;          // public
  // 로그인 비밀값이 없으면 로그인 확인이 실패하므로, 열지 않고 로그인 화면으로 보낸다.
  if (!process.env.AUTH_SECRET || !req.auth) {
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
  // 로그인이 필요한 대시보드 주소에서만 실행한다.
  // public 폴더의 포트폴리오 페이지·홈·봇 요청에서는 서버 함수가 돌지 않게 한다 (CPU 절약).
  matcher: [
    '/daily/:path*', '/weekly/:path*', '/monthly/:path*',
    '/yearly/:path*', '/projects/:path*', '/outcome/:path*', '/v/:path*',
  ],
};
