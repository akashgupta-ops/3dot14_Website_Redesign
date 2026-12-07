import fs from 'node:fs';
import path from 'node:path';
// True if any day/night still or loop exists for this name in public/images/people.
export function hasPeopleMedia(name?: string) {
  if (!name) return false;
  const dir = path.join(process.cwd(), 'public', 'images', 'people');
  return ['', '-day', '-night'].some(s => ['webp', 'mp4'].some(ext => fs.existsSync(path.join(dir, `${name}${s}.${ext}`))));
}
