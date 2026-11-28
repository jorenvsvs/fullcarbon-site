# Full Carbon Studio — website

Static site built with [Astro](https://astro.build).

## Work on it
```
npm install
npm run dev      # local preview at http://localhost:4321
npm run build    # production files in dist/
```

## Where things live
- `src/config.ts` — email, phone, socials, KvK, reel video, analytics, boot banner.
- `src/data/projects.json` — every project: title, texts, keywords, images, videos, Vimeo film.
  Add a project = add an entry here + its media in `public/media/<slug>/`.
- `src/pages/index.astro` — which projects are featured on the homepage (`featured` list).
- `public/media/` — web-sized media (originals stay in `../fullcarbon-media`).
- `astro.config.mjs` → `redirects` — old Wix URLs that forward to new pages.
- `tools/prepare_media.py` — regenerates web media from the originals.

## Publishing
Hosted on GitHub Pages (repo `jorenvsvs/fullcarbon-site`). Every push to `main` builds and
publishes automatically via `.github/workflows/deploy.yml`.
