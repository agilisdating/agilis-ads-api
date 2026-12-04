import { Agilis } from '@agilisdating/ads';

const client = new Agilis(); // reads AGILIS_API_KEY

const result = await client.events.preview({
  title: 'Beginners Cuban Salsa: Friday Social',
  description: 'Drop-in class for absolute beginners, followed by a social until late. No partner needed.',
  venue_name: 'Casa Candela',
  address: '14 Marlowe Yard',
  city: 'London',
  country_code: 'GB',
  location: [51.5133, -0.1300],
  starts_at: '2027-10-16T18:30:00Z',
  ends_at: '2027-10-16T23:00:00Z',
  url: 'https://www.example.com/casa-candela/classes/friday',
  price_min: 12,
  price_max: 12,
  currency: 'GBP',
  image: '/path/to/salsa.jpg',
});
console.log(result.balance_after);
