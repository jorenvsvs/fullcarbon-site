// Site-wide settings — edit here.
export const SITE = {
  name: 'Full Carbon Studio',
  title: 'Full Carbon Studio | Product visuals for outdoor and performance brands',
  description: 'Full Carbon creates high-end product visuals, animations and interactive content for outdoor and performance brands.',
  email: 'info@fullcarbon.studio',
  phone: '+31 (0) 6 222 688 92',
  phoneHref: 'tel:+31622268892',
  whatsappHref: 'https://wa.me/31622268892',
  // Booking page for a 20-min intro call (Google Calendar appointment schedule or Cal.com link).
  // The 'Book a 20-min intro call' button appears once this is filled in.
  // Show the About section on the homepage (and the About menu item).
  showAbout: false,
  bookingUrl: 'https://calendar.notion.so/meet/jorenvansuijlekom/ld5t54ysd',
  // Cal.com event link for the /book page, e.g. 'fullcarbon/intro' (from cal.com/fullcarbon/intro).
  // While empty, /book shows a button to the Notion booking page above.
  calLink: 'full-carbon-studio/30min',
  // Vimeo ID of the showreel (the "Watch our reel" button). Fill in to enable the lightbox.
  reelVimeoId: '1247780805',  // Full Carbon Studio - SuperShortReel 2026
  socials: [
    { label: 'Instagram', icon: 'instagram', href: 'https://www.instagram.com/fullcarbon.studio/' },
    { label: 'Vimeo', icon: 'vimeo', href: 'https://vimeo.com/fullcarbonstudio' },
  ],
  // Adobe Fonts web project ID for FatFrank (from fonts.adobe.com > Web Projects, e.g. 'abc1def').
  adobeFontsKit: '',  // was 'rcj2csi' (FatFrank) — switched back to Barlow Condensed
  kvk: '94165688', // KvK number for the footer
  // Analytics: set ONE of these (both are cookieless, so no cookie banner needed).
  umamiWebsiteId: 'a24bc16b-9b31-4179-97fa-21b677ee1d15',            // Umami Cloud website ID (free, cookieless)
  plausibleDomain: '',            // e.g. 'fullcarbon.studio'
  cloudflareAnalyticsToken: '',   // from Cloudflare Web Analytics
};

export const BOOT = {
  show: true,
  title: 'Getting ready for Boot Düsseldorf 2027?',
  text: 'The show runs 23 to 31 January. Brief us before mid-December for delivery before the show.',
  cta: 'Plan your Boot Düsseldorf 2027 content',
  ctaShort: 'Boot Düsseldorf 2027',
  short: 'Brief us before mid-December, to have your content ready in time.',
  barText: '23 to 31 January. Brief us before mid-December for delivery before the show.',
};
