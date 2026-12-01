// Indicative "from" prices, excl. VAT. Used by the pricing page, the structured data
// in the site header and /llms.txt, so a price changed here changes everywhere.
export const PRICING = [
  { h: '', rows: [
    { t: 'Digital Double', d: 'An accurate 3D version of your product, built from CAD or drawings. Everything below is made from it, so it’s the first step for almost every project. We build it once and reuse it for every next image, animation or season.', p: '€375', u: 'per product', tag: 'Start here' },
    { t: 'Product stills', d: 'A set of around five studio renders for webshop and catalogue, in the angles and colourways you need.', p: '€375', u: 'per set of ±5 images' },
    { t: 'Feature animation', d: 'A short loop (5 to 10 s) that explains one technology or detail, for product pages and socials.', p: '€750', u: 'per loop' },
    { t: 'Exploded view', d: 'The product taking itself apart to show what’s inside. As a still, a loop or both.', p: '€1,125', u: 'per product' },
    { t: '360° and web 3D', d: 'Turntables, 360° viewers, configurators and AR/VR experiences that let buyers explore the product themselves.', p: '€375', u: 'per product' },
    { t: 'Launch film', d: 'A 20 to 40 second hero film for a new product, with sound design. Cut-downs for social included.', p: '€2,950', u: 'per film' },
  ] },
  { h: 'Package deals', rows: [
    { t: 'Launch package', d: 'Digital double included: stills, three feature loops and a launch film, all from the same 3D scenes.', p: '€4,950', u: 'per product', hl: true },
  ] },
] as { h: string; rows: { t: string; d: string; p: string; u: string; tag?: string; hl?: boolean }[] }[];

export const priceNumber = (p: string) => Number(p.replace(/[^\d]/g, ''));
