import { redirect } from 'next/navigation';

// 지도를 만든 과정은 수정 기록 페이지가 정본이다.
export default function AtlasProcessPage() {
  redirect('/dataviz-history/index.html');
}
