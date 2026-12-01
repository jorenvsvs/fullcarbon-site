// Landing pages per market. Each one targets the way a buyer searches
// ("product renders for outdoor brands") and links into the matching case studies.
// Copy rules: studio voice ("we"), no dashes, no studio location.

export type Landing = {
  slug: string;
  nav: string;            // short label for footer / service links
  title: string;          // <title>
  description: string;    // meta description
  kicker: string;
  h1: string;
  lead: string;
  sections: { h: string; p: string[] }[];
  makes: { t: string; d: string }[];
  work: string[];         // project slugs (4 or 6 fill the grid evenly)
  faq: { q: string; a: string }[];
};

const common = {
  howWeWork: {
    h: 'How a project runs',
    p: [
      'You send us CAD files, technical drawings or a sample, plus your launch date. We build the digital double first and share clay renders so you can check shape and proportions before anything else happens. Then come materials, colourways and lighting, and finally the stills, loops or film you need.',
      'Because everything comes from the same 3D scenes, a new colourway or next season’s update is a change to the scene, not a new production. Most brands come back every season and the model they paid for once keeps working for them.',
    ],
  },
};

const faqPrice = {
  q: 'What does it cost?',
  a: 'Every product gets its own quote, but as a guide: a digital double starts at €375, a set of around five studio stills at €375, a feature loop at €750 and a launch film at €2,950. Our launch package, with the digital double, stills, three loops and a launch film, starts at €4,950. All prices excl. VAT. See the pricing page for the full list.',
};
const faqFiles = {
  q: 'What do you need from us to start?',
  a: 'CAD files are ideal, because the model is then exact from the start. Technical drawings, reference photos or a physical sample also work: we can build the product from scratch. Add your brand guidelines, colourways and the launch date, and we take it from there.',
};
const faqAI = {
  q: 'Do you use AI?',
  a: 'Yes, where it makes the work better: extra realism, more variations and quicker turnarounds. It runs on our own machines and is driven by your exact 3D model, so the product stays accurate and results are repeatable. Your files never go to a public AI service.',
};

export const LANDINGS: Landing[] = [
  {
    slug: 'watersports-product-visuals',
    nav: 'Watersports',
    title: 'Product visuals for watersports brands | Full Carbon Studio',
    description: 'Product renders, launch films and technical animations for kiteboarding, wing foil, windsurf, surf and wetsuit brands. Trusted by North, Mystic, Naish, Vayu and Dakine.',
    kicker: 'Watersports',
    h1: 'Product visuals for watersports brands',
    lead: 'Renders, launch films and technical animations for kites, wings, foils, boards, harnesses and wetsuits. Made by people who ride the gear, for brands like North, Mystic, Naish, Vayu, Dakine, Cabrinha and Reedin.',
    sections: [
      {
        h: 'Built for how watersports brands work',
        p: [
          'Watersports runs on tight seasons. New kites, boards and wetsuits have to be in the catalogue and on dealer webshops before the first sample is ready, and the big launches land around trade shows like boot Düsseldorf. Photo shoots on the water are expensive, weather dependent and impossible without finished product.',
          'We build your product in 3D from your CAD files, so the visuals are ready months before production. Every colourway, every size and every print, lit and framed the same way across the whole range. For Vayu we have rendered every wing and board since the brand launched. For Mystic we build each new wetsuit collection in 3D, down to the print on the sleeve, with no samples, no mannequins and no photo studio.',
        ],
      },
      {
        h: 'Showing what you can’t see on the water',
        p: [
          'The real innovation in watersports gear is often hidden: a carbon layup inside a kite strut, a hollow core in a foilboard, the fibre layer in a bite resistant wetsuit. Technical animation makes that visible. We made the N-u80 airframe loops for North, the hollow construction teaser for Naish, the material film for Mystic’s Stealth Evolve hardshell harness and the launch film for Shark Stop’s bite resistant wetsuits.',
          'Short loops explain one feature each and work on product pages, dealer screens and socials. A launch film ties them together for the big reveal.',
        ],
      },
      common.howWeWork,
    ],
    makes: [
      { t: 'Webshop and catalogue renders', d: 'Clean studio stills of every model, size and colourway, consistent across the range.' },
      { t: 'Launch films', d: 'A 20 to 40 second hero film for a new kite, board, foil or wetsuit, with cut-downs for social.' },
      { t: 'Technical loops', d: 'Short animations that explain one technology: materials, construction, adjustability.' },
      { t: 'Exploded views', d: 'Harnesses, spreader bars, foils and hardware taking themselves apart to show how they work.' },
      { t: 'Lifestyle scenes', d: 'Your product in the water or on the beach, before it exists.' },
      { t: '360° viewers', d: 'Let buyers turn the board or harness themselves on your product page.' },
    ],
    work: ['vayu', 'north-nu80', 'mystic-wetsuits', 'naish-hollow-boards', 'dakine-connect', 'reedin-hypermodel'],
    faq: [
      {
        q: 'Which watersports products do you visualise?',
        a: 'Kites, wings, foils and foilboards, kiteboards, windsurf sails, wetsuits, harnesses, spreader bars, footstraps and helmets. Past work includes North, North Sails, North Foils, Mystic, Naish, Vayu, Dakine, Cabrinha, Reedin and Shark Stop.',
      },
      {
        q: 'Can we have visuals before the samples are ready?',
        a: 'Yes, that is the main reason watersports brands work with us. We build the product from CAD, so catalogue, webshop and launch content can be ready before production starts.',
      },
      {
        q: 'How do you handle all the colourways and sizes?',
        a: 'We build the product once as a digital double. Colourways, prints and sizes are then variations of the same scene, so a full range stays consistent and every extra version costs far less than a new render.',
      },
      {
        q: 'When should we brief you for a trade show like boot Düsseldorf?',
        a: 'Earlier is better. For boot Düsseldorf in late January we ask brands to brief us before mid December, so the content is finished before the show.',
      },
      faqFiles,
      faqPrice,
      faqAI,
    ],
  },
  {
    slug: 'outdoor-product-renders',
    nav: 'Outdoor',
    title: 'Product renders for outdoor brands | Full Carbon Studio',
    description: 'Photoreal product renders and animations for outdoor and action sports brands: helmets, protection, apparel, wetsuits and hardware. Catalogue, webshop and launch content from your CAD files.',
    kicker: 'Outdoor',
    h1: 'Product renders for outdoor brands',
    lead: 'Photoreal renders and animations for outdoor and action sports gear: helmets, protection, technical apparel, wetsuits and hardware. From your CAD files to catalogue, webshop and launch content.',
    sections: [
      {
        h: 'Gear that sells on detail',
        p: [
          'Outdoor products are bought on the details: the stitching on a seam, the texture of a fabric, the way a buckle closes, the vents in a helmet. Those details are hard to photograph well, and harder still to photograph the same way across a whole collection.',
          'We build your product as an exact digital double and render it in a controlled studio setup, so every detail is sharp and every product in the range matches. Fabrics, foams, rubbers, carbon and anodised metal each get their own material, built to look right up close. For Mystic we render each new helmet line and wetsuit collection for the catalogue and webshop. For Dakine we made the launch film for the Connect spreader bar, with its forged hooks and modular build.',
        ],
      },
      {
        h: 'From catalogue to campaign',
        p: [
          'The same 3D model that gives you clean packshots can also be placed in a mountain, forest or coastal scene for campaign images, or animated to show a feature in action. Concepts and prototypes can be shown in their ideal setting for pitches, pre orders and dealer previews, long before the product is finished.',
          'Our background is in action sports, which means we know how this gear is used and what a rider or climber looks for in a product image.',
        ],
      },
      common.howWeWork,
    ],
    makes: [
      { t: 'Packshots', d: 'Webshop and catalogue renders on white or in your brand style, every colourway included.' },
      { t: 'Detail close ups', d: 'Fabric, stitching, closures and materials, shown sharper than a camera can.' },
      { t: 'Lifestyle and campaign scenes', d: 'Your product in its environment, without a location shoot.' },
      { t: 'Feature animations', d: 'Short loops that show how an adjustment, closure or mechanism works.' },
      { t: 'Artist impressions', d: 'Concepts and prototypes visualised for pitches and pre orders.' },
      { t: 'Configurators', d: 'Web 3D and 360° viewers so buyers can explore the product themselves.' },
    ],
    work: ['mystic-helmets', 'dakine-connect', 'mystic-wetsuits', 'sharkstop', 'cabrinha-source', 'mystic-evolve'],
    faq: [
      {
        q: 'What kind of outdoor products do you render?',
        a: 'Anything with real materials and real details: helmets, protection, harnesses, technical apparel, wetsuits, bags, hardware and accessories. Our portfolio is rooted in action sports, with work for Mystic, Dakine, Cabrinha, North and Shark Stop.',
      },
      {
        q: 'Do renders look as good as photography?',
        a: 'For product images, often better: the lighting is fully controlled, every product in a range is shot the same way, and you can show angles, cutaways and colourways that a photographer can’t. Many brands use our renders directly in their catalogue and webshop.',
      },
      {
        q: 'Can you render soft goods like apparel and wetsuits?',
        a: 'Yes. Every season we build Mystic’s new wetsuit collection in 3D, from the panel layout down to the print on the sleeve. Fabrics, seams and prints are modelled so they hold up in close ups.',
      },
      faqFiles,
      faqPrice,
      faqAI,
    ],
  },
  {
    slug: 'performance-product-renders',
    nav: 'Performance gear',
    title: 'Product renders and animation for performance gear | Full Carbon Studio',
    description: 'Technical product renders and animations for performance products: composites, advanced materials and engineered hardware. Work for North, North Sails, Naish, Mystic and Rocket Lab.',
    kicker: 'Performance',
    h1: 'Product renders for performance gear',
    lead: 'Technical renders and animations for products where the engineering is the story: composites, advanced materials, precision hardware. From the weave of a carbon layup to a spacecraft on its way to Mars.',
    sections: [
      {
        h: 'Making the engineering visible',
        p: [
          'Performance products are hard to sell with a photo. The advantage sits inside: in the orientation of a fibre, the shape of a core, the way a structure flexes in one direction and not the other. A customer can’t see it, so it has to be shown.',
          'That is what we do. For North we turned the N-u80 airframe material into a series of technical loops that explain dynamic torsion and stiffness. For North Sails we built 3D materials that capture the fibre structure and sheen of their 3Di laminates. For Naish we showed the hollow composite construction of their foilboards, and for Mystic we started a launch film at material level, with recycled carbon and bio based foam, and built it up to the finished hardshell harness.',
        ],
      },
      {
        h: 'Accuracy first',
        p: [
          'Technical visuals only work if they are right. We build from your CAD and engineering data, check the model with your product team, and keep it exact through every image and animation. The same discipline goes into mission animations we made with Bunker for Rocket Lab, for the proposed Mars Sample Return and NASA’s ESCAPADE mission.',
          'When we use AI to add realism or variations, it runs on our own machines and is driven by your exact 3D model, so the product never drifts from the real thing.',
        ],
      },
      common.howWeWork,
    ],
    makes: [
      { t: 'Technical animations', d: 'Loops that explain one technology each: materials, structure, flex, mechanisms.' },
      { t: 'Material visualisation', d: 'Carbon, composites, laminates and textiles rendered true to the real thing.' },
      { t: 'Exploded views and cutaways', d: 'The inside of the product, layer by layer.' },
      { t: 'Launch films', d: 'A hero film that tells the engineering story in 20 to 40 seconds.' },
      { t: 'Hero stills', d: 'Product images for webshop, catalogue and campaign.' },
      { t: 'Mission and process animation', d: 'Complex systems and sequences explained step by step.' },
    ],
    work: ['north-nu80', 'north-sails', 'mystic-evolve', 'rocketlab-escapade', 'naish-hollow-boards', 'shiftlock'],
    faq: [
      {
        q: 'Can you work from our engineering CAD?',
        a: 'Yes, that is the preferred starting point. We prepare your CAD for rendering, keep it dimensionally exact and check it with your team before we move on to materials and animation.',
      },
      {
        q: 'How do you visualise something like a material or a layup?',
        a: 'We build the material itself in 3D, down to the fibres and weave where needed, then animate it to show what it does: how it flexes, where it is stiff, how layers come together. See our work for North N-u80 and North Sails 3Di.',
      },
      {
        q: 'Do you work outside sports?',
        a: 'Yes. Most of our clients are in watersports and outdoor, but we have also made mission animations for Rocket Lab with Bunker. Any product where engineering is the selling point is a good fit.',
      },
      faqFiles,
      faqPrice,
      faqAI,
    ],
  },
];
