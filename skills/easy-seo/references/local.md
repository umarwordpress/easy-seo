# Local SEO

Google describes local ranking through relevance, distance and prominence. Distance cannot be optimised, so work on the other two. Results change by street, so check rankings from several points or with a grid tool, never from one search in one office.

## 1. Google Business Profile

- **Eligibility:** it must meet customers in person, at its address or theirs. Online-only businesses do not qualify.
- **Name:** the real-world name exactly as on the signage. Adding keywords or a city risks suspension.
- **Primary category:** the most specific one for the main service. This is among the strongest levers; compare with the profiles already in the local pack. Add only secondary categories that are true.
- **Address or service area:** hide the address if customers do not visit. No virtual offices or PO boxes. Show a location only if it is staffed.
- **Hours:** correct, including Ramadan, Eid and public holidays. Many people filter by "open now".
- **Services, products and attributes:** complete, in customers' words. Google Maps uses profile data to answer detailed questions.
- **Photos:** real exterior, interior, team and work. No stock images.
- **Website link:** to the matching location page, with UTM tags so visits can be measured.

Profile Q&A has been withdrawn in favour of AI answers in Maps, so put common questions and their answers on the website and in the profile's services and description.

Major edits can trigger re-verification. Change one core field at a time and keep a record.

## 2. Reviews

- Ask every customer, soon after the job, with a direct link or QR code.
- Do not offer rewards, ask only happy customers, buy reviews or write them yourself. These break Google's policy and can break consumer law.
- Aim for a steady flow rather than one burst.
- Reply to all of them within a few days, in the reviewer's language. For a complaint: thank, acknowledge, move it offline, and never reveal private details. Be extra careful for clinics, where confirming that someone is a patient is already a disclosure.
- Read the reviews for repeated words about services and problems. They belong on the page, and they show the owner what to fix.

## 3. Website

**Location pages.** One page per real branch: name, address, phone, hours, map, parking or landmark directions, staff, services offered there, local photos and reviews.

**Service-area pages.** Build one only where there is something true to say: local projects, travel times, regulations, prices, clients. The same text with the city name swapped is doorway abuse. Test: if you remove the city name, is the page still clearly about that place?

**On every relevant page:** service plus city in the title and H1 where natural, click-to-call phone, visible address, and WhatsApp in markets that use it.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "name": "BUSINESS NAME",
  "url": "https://example.com/branch",
  "image": "https://example.com/branch.jpg",
  "telephone": "+00-000-0000000",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "STREET",
    "addressLocality": "CITY",
    "addressRegion": "REGION",
    "postalCode": "CODE",
    "addressCountry": "PK"
  },
  "geo": {"@type": "GeoCoordinates", "latitude": 0.0, "longitude": 0.0},
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"],
    "opens": "09:00",
    "closes": "18:00"
  }],
  "sameAs": ["https://www.facebook.com/PAGE"]
}
</script>
```

Swap the type for the most specific one (Dentist, HairSalon, ProfessionalService) and replace every placeholder with real details.

## 4. Citations

Keep name, address and phone matching everywhere. "St." against "Street" does not matter; an old phone number or address does. Fix the big ones first: Google, Bing Places, Apple Business Connect, Facebook, then leading national and industry directories. After about 20-30 good listings, more add little.

## 5. Local links and prominence

Chambers of commerce, trade associations, suppliers, sponsorships, local news, universities and event pages. One relevant local link is worth more than many generic directories.

## 6. Competitors and spam

For each main keyword, compare the top three local results: primary category, review count and recency, landing page, links, distance. State the gap in numbers. Report fake listings or keyword-stuffed names through "Suggest an edit" or the Business Redressal form, with evidence only.

## 7. Multi-language markets

In Saudi Arabia, Qatar and the UAE people search in both Arabic and English. Add the Arabic business name where Google offers the field, build a proper Arabic page for each location, and check both languages separately, because the results differ. See the international section in `technical.md`.

## 8. Measure

Calls, direction requests, website clicks and bookings from the profile; grid rankings for 5-10 terms; organic clicks to location pages; leads by source. Views alone are not a result.

## Suspended profile

Stop editing. Find the likely violation (name, address, category, duplicate), fix it, collect proof (licence, utility bill, signage photos), then appeal once with everything attached. Do not create a second profile.
