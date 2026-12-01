// /llms.txt: a plain-text summary of the studio for AI assistants and crawlers.
// Built from the same data as the site, so it stays current automatically.
import type { APIRoute } from 'astro';
import { SITE } from '../config';
import data from '../data/projects.json';
import { PRICING } from '../data/pricing';
import { LANDINGS } from '../data/expertise';

export const GET: APIRoute = ({ site }) => {
  const base = site!.toString().replace(/\/$/, '');
  const projects = data.projects.filter((p) => !p.summary.startsWith('['));
  const clients = [...new Set(data.projects.map((p) => p.client))].join(', ');
  const lines = [
    `# ${SITE.name}`,
    '',
    `> ${SITE.name} creates product visuals for outdoor and performance brands: photoreal product renders, launch films, technical animations and interactive 3D, built from the client's CAD files. Most clients are in watersports (kiteboarding, wing foiling, windsurfing, surf, wetsuits) and action sports. Clients include ${clients}.`,
    '',
    'Every project starts with a digital double: an exact 3D version of the product that is reused for stills, animation and every new season or colourway. Visuals can be ready before samples or production exist. AI is used for extra realism and variations, running on the studio’s own machines and driven by the exact 3D model.',
    '',
    '## Product visuals by market',
    ...LANDINGS.map((l) => `- [${l.h1}](${base}/${l.slug}): ${l.description}`),
    '',
    '## Services and starting prices (excl. VAT)',
    ...PRICING.flatMap((g) => g.rows).map((r) => `- ${r.t}, from ${r.p} ${r.u}: ${r.d}`),
    `- Full price guide: ${base}/pricing`,
    '',
    '## Case studies',
    ...projects.map((p) => `- [${p.title.startsWith(p.client) ? p.title : `${p.client} ${p.title}`}](${base}/${p.slug}): ${p.summary}`),
    '',
    '## Contact',
    `- Email: ${SITE.email}`,
    `- Phone and WhatsApp: ${SITE.phone}`,
    `- Book an intro call: ${base}/book`,
    `- Showreel: ${base}/reel`,
    ...SITE.socials.map((s) => `- ${s.label}: ${s.href}`),
    '',
  ];
  return new Response(lines.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
