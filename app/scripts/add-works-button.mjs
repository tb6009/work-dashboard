// public 아래 모든 HTML 페이지에 「← jiniius Works」 버튼 스크립트를 붙인다.
// 배포 서버에서만 실행한다(원본 파일을 바꾸지 않기 위해). 시험: node scripts/add-works-button.mjs <폴더>
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const dir = process.argv[2] ?? (process.env.VERCEL ? 'public' : null);
if (!dir) process.exit(0);

const tag = '<script src="/works-button.js" defer></script>';
let count = 0;
for (const name of readdirSync(dir, { recursive: true })) {
  if (!name.endsWith('.html') || /(^|\/)google[0-9a-f]+\.html$/.test(name)) continue;
  const file = join(dir, name);
  const html = readFileSync(file, 'utf8');
  if (html.includes(tag)) continue;
  const i = html.toLowerCase().lastIndexOf('</body>');
  writeFileSync(file, i < 0 ? html + tag : html.slice(0, i) + tag + html.slice(i));
  count++;
}
console.log(`works button: ${count} pages`);
