// Single source of truth for navigation, company facts and shared proof.
// Anything marked `approval: true` must have written sign-off before launch
// (see docs/claims-register.md). Edit here; every page updates.

export const company = {
  name: '3dot14',
  product: 'Radian',
  tagline: 'The performance DSP built for high-growth markets',
  email: {
    general: 'info@3dot14.co',
    sales: 'sales@3dot14.co',
    support: 'support@3dot14.co',
    press: 'inquiries@3dot14.co',
    hiring: 'hiring@3dot14.co',
  },
  social: {
    linkedin: 'https://www.linkedin.com/company/3.14digital',
    facebook: 'https://www.facebook.com/3.14DigitalMarketing',
  },
  founded: 2013,
};

// Live-site figures. Each needs a source before launch.
export const stats = [
  { value: '40M+', label: 'conversions delivered', approval: true },
  { value: '200+', label: 'brands served', approval: true },
  { value: '40+', label: 'ad exchanges integrated', approval: true },
  { value: '8', label: 'markets with local teams', approval: false },
];

export const offices = [
  { city: 'Gurugram', country: 'India', region: 'india', address: '418-419, AIHP Signature Tower, Udyog Vihar Phase IV, Gurugram', hq: true },
  { city: 'Bengaluru', country: 'India', region: 'india', address: '#1961, First floor, Aradhana Arcade, New Thippasandra Main Road, HAL, Bengaluru 560075' },
  { city: 'Mumbai', country: 'India', region: 'india', address: 'G-3, Shreya Housing Society, Andheri East, Mumbai 400053' },
  { city: 'Dubai', country: 'UAE', region: 'mena', address: 'B3-72, Dubai-Al Ain Road, Nad Al Shiba, Dubai' },
  { city: 'Singapore', country: 'Singapore', region: 'sea', address: '100 Tras St #16-01, 100AM, Singapore 079027' },
  { city: 'Jakarta', country: 'Indonesia', region: 'sea', address: 'Local team' },
  { city: 'Seoul', country: 'South Korea', region: 'global', address: 'WeWork Yuksam 3F, 142 Teheran-ro, Gangnam-gu, Seoul 06236' },
  { city: 'London', country: 'United Kingdom', region: 'global', address: 'Thorpe Court, 2 Bramble Path, London E3 3XP' },
  { city: 'San Francisco', country: 'United States', region: 'global', address: '121 Lorton Ave #6, Burlingame, CA 94010' },
];

export const mmps = ['AppsFlyer', 'Adjust', 'Branch', 'Kochava', 'Singular'];
export const exchanges = ['Google Ad Exchange', 'AppLovin', 'Unity', 'InMobi', 'DT Exchange', 'Chartboost', 'Smaato', 'and 30+ more'];

// Client names shown in text. Approval needed for every name.
export const clients = ['Gojek', 'MPL', 'Groww', 'Dream11', 'Lazada', 'Kreditpintar', 'Gameloft', 'Murka', 'CoinDCX', 'Banco Azteca', 'Navi', 'Myntra'];

export const testimonials = [
  { quote: 'A very helpful team, fast responses and, above all, great numbers. We had a problem with the cost and scale of user acquisition, and they solved it in a very short span. Now 3dot14 is our top acquisition channel.', name: 'Elvin Saputra', role: 'Head of Brand Marketing', company: 'Paxel', approval: true },
  { quote: 'Among our top-performing partners, 3dot14 has delivered quality traffic while keeping scale whenever we needed it. One of our most dependable partners.', name: 'Elvis Wang', role: 'Digital Marketing Specialist', company: 'Vantage', approval: true },
  { quote: '3dot14 understands the needs of the business in depth and builds solutions around them. Sharp targeting and effective creatives drove higher-than-usual engagement for us.', name: 'Manish Upadhyay', role: 'Product Growth', company: 'OneScore', approval: true },
];

export type NavLink = { label: string; href: string; desc?: string };
export type NavGroup = { label: string; key: string; columns: { title: string; links: NavLink[] }[] };

export const nav: NavGroup[] = [
  {
    label: 'Solutions', key: 'solutions',
    columns: [
      { title: 'Grow', links: [
        { label: 'User acquisition', href: '/solutions/user-acquisition', desc: 'Find users who pay, not just install' },
        { label: 'Retargeting', href: '/solutions/retargeting', desc: 'Win back lapsed and dormant users' },
        { label: 'Branding', href: '/solutions/branding', desc: 'Brand-safe reach in premium apps' },
        { label: 'Performance CTV', href: '/solutions/ctv', desc: 'From the TV screen to an install' },
      ]},
      { title: 'Buy your way', links: [
        { label: 'For advertisers', href: '/programmatic/advertisers', desc: 'Managed programmatic campaigns' },
        { label: 'Self-serve DSP', href: '/solutions/self-serve-dsp', desc: 'Run Radian yourself' },
        { label: 'Contextual targeting', href: '/solutions/contextual-targeting', desc: 'DotContext for video' },
        { label: 'For publishers', href: '/programmatic/publishers', desc: 'Monetise your inventory' },
      ]},
    ],
  },
  {
    label: 'Industries', key: 'industries',
    columns: [
      { title: 'By vertical', links: [
        { label: 'Gaming', href: '/industries/gaming' },
        { label: 'Fintech', href: '/industries/fintech' },
        { label: 'E-commerce', href: '/industries/ecommerce' },
        { label: 'Mobility and delivery', href: '/industries/mobility-delivery' },
      ]},
      { title: 'By region', links: [
        { label: 'India', href: '/regions/india' },
        { label: 'Southeast Asia', href: '/regions/southeast-asia' },
        { label: 'Middle East', href: '/regions/mena' },
        { label: 'Latin America', href: '/regions/latam' },
      ]},
    ],
  },
  {
    label: 'Platform', key: 'platform',
    columns: [
      { title: 'Radian', links: [
        { label: 'How Radian works', href: '/platform', desc: 'Learn, optimise, scale' },
        { label: 'Machine learning', href: '/platform/machine-learning', desc: 'Predicting value per bid' },
        { label: 'Fraud prevention', href: '/platform/fraud-prevention', desc: 'Filtering before we bid' },
      ]},
      { title: 'Build with it', links: [
        { label: 'Creative technology', href: '/platform/creative-technology', desc: 'DCO, playables and localisation' },
        { label: 'Integrations', href: '/platform/integrations', desc: 'Exchanges and MMPs' },
      ]},
    ],
  },
  {
    label: 'Resources', key: 'resources',
    columns: [
      { title: 'Learn', links: [
        { label: 'Case studies', href: '/case-studies' },
        { label: 'Blog', href: '/resources/blog' },
        { label: 'Glossary', href: '/resources/glossary' },
      ]},
      { title: 'Company', links: [
        { label: 'About 3dot14', href: '/company/about' },
        { label: 'Careers', href: '/company/careers' },
        { label: 'Investors', href: '/company/investors' },
        { label: 'Contact', href: '/company/contact' },
      ]},
    ],
  },
];

export const footer = [
  { title: 'Solutions', links: [
    { label: 'User acquisition', href: '/solutions/user-acquisition' },
    { label: 'Retargeting', href: '/solutions/retargeting' },
    { label: 'Branding', href: '/solutions/branding' },
    { label: 'Performance CTV', href: '/solutions/ctv' },
    { label: 'Self-serve DSP', href: '/solutions/self-serve-dsp' },
    { label: 'Contextual targeting', href: '/solutions/contextual-targeting' },
    { label: 'For publishers', href: '/programmatic/publishers' },
  ]},
  { title: 'Industries', links: [
    { label: 'Gaming', href: '/industries/gaming' },
    { label: 'Fintech', href: '/industries/fintech' },
    { label: 'E-commerce', href: '/industries/ecommerce' },
    { label: 'Mobility and delivery', href: '/industries/mobility-delivery' },
    { label: 'India', href: '/regions/india' },
    { label: 'Southeast Asia', href: '/regions/southeast-asia' },
    { label: 'Middle East', href: '/regions/mena' },
    { label: 'Latin America', href: '/regions/latam' },
  ]},
  { title: 'Platform', links: [
    { label: 'How Radian works', href: '/platform' },
    { label: 'Machine learning', href: '/platform/machine-learning' },
    { label: 'Fraud prevention', href: '/platform/fraud-prevention' },
    { label: 'Creative technology', href: '/platform/creative-technology' },
    { label: 'Integrations', href: '/platform/integrations' },
  ]},
  { title: 'Company', links: [
    { label: 'About', href: '/company/about' },
    { label: 'Case studies', href: '/case-studies' },
    { label: 'Blog', href: '/resources/blog' },
    { label: 'Glossary', href: '/resources/glossary' },
    { label: 'Careers', href: '/company/careers' },
    { label: 'Investors', href: '/company/investors' },
    { label: 'Contact', href: '/company/contact' },
  ]},
];

export const legal = [
  { label: 'Privacy policy', href: '/legal/privacy' },
  { label: 'Terms of service', href: '/legal/terms' },
  { label: 'Cookie policy', href: '/legal/cookies' },
];
