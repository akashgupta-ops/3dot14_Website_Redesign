// Case studies. `page: true` means a full story page exists.
// Every metric needs written client approval before launch (docs/claims-register.md).
export type Case = { slug: string; client: string; market: string; vertical: 'Gaming' | 'Fintech' | 'E-commerce' | 'Mobility and delivery'; metric: string; headline: string; page?: boolean };

export const cases: Case[] = [
  { slug: 'gojek', client: 'Gojek', market: 'Indonesia', vertical: 'Mobility and delivery', metric: '1,500+', headline: 'first rides a day from newly acquired users, by optimising for rides instead of installs.', page: true },
  { slug: 'mpl', client: 'MPL', market: 'India', vertical: 'Gaming', metric: '−25.8%', headline: 'cost per daily active user on a user-acquisition campaign.' },
  { slug: 'coindcx', client: 'CoinDCX', market: 'India', vertical: 'Fintech', metric: '120+', headline: 'first deposits a day from new users.' },
  { slug: 'gameloft', client: 'Gameloft', market: 'Global', vertical: 'Gaming', metric: '3,000+', headline: 'new players a day while scaling installs and in-app engagement.' },
  { slug: 'amazon', client: 'Amazon', market: 'India', vertical: 'E-commerce', metric: '350+', headline: 'post-install events a day from a user-acquisition campaign.' },
];
