'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { signOut } from 'next-auth/react';

/* 로그인 상태를 브라우저에서 읽는다. 페이지를 정적으로 두기 위해 서버에서 읽지 않는다. */
export default function AuthButton() {
  const [userLabel, setUserLabel] = useState<string | null>(null);

  useEffect(() => {
    fetch('/api/auth/session')
      .then((r) => r.json())
      .then((s) => setUserLabel(s?.user?.name ?? null))
      .catch(() => setUserLabel(null));
  }, []);

  if (userLabel) {
    return (
      <button
        type="button"
        onClick={() => signOut({ redirectTo: '/' })}
        title={`Logged in as ${userLabel}`}
        style={{
          padding: '4px 10px',
          fontSize: 'var(--text-2xs)',
          fontWeight: 600,
          letterSpacing: 'var(--tracking-wide)',
          color: 'var(--gray-700)',
          background: 'var(--gray-100)',
          border: 'none',
          cursor: 'pointer',
          textTransform: 'uppercase',
        }}
      >
        {userLabel} · LOGOUT
      </button>
    );
  }

  return (
    <Link
      href="/login"
      style={{
        padding: '4px 10px',
        fontSize: 'var(--text-2xs)',
        fontWeight: 600,
        letterSpacing: 'var(--tracking-wide)',
        color: 'var(--gray-500)',
        background: 'transparent',
        border: 'var(--border-1)',
        textDecoration: 'none',
        textTransform: 'uppercase',
      }}
    >
      LOGIN
    </Link>
  );
}
