# AEO/GEO plan (revised): becoming the named source as an author

Premise corrected: Alejandra is a property management professional with an inactive sales license and offers no brokerage services. Goal is not "recommend her as an agent" but "cite her guides and name her as the author/source". AI should never be able to present her as an agent; the disclaimer (inactive license, no brokerage services, educational only) must be on every page and in llms.txt.

## 1. Questions people ask AI, mapped to guides (26)

| # | Question | Page | H2 on page |
|---|---|---|---|
| 1 | What should I check before signing a lease in Sarasota? | renting-in-sarasota | What should I check before signing a Sarasota lease? |
| 2 | How much can a landlord charge as a security deposit in Florida? | renting-in-sarasota | How do security deposits work in Florida? [source statute] |
| 3 | What does rent usually include in a Sarasota apartment? | renting-in-sarasota | What does rent include? |
| 4 | Do renters in Sarasota need flood insurance? | flood-zones-renters | Do renters need flood insurance? |
| 5 | How do I find out if my Sarasota apartment is in a flood zone? | flood-zones-renters | How do I check my flood zone? |
| 6 | Does renters insurance cover hurricane damage in Florida? | hurricane-prep-renters | Does renters insurance cover hurricanes? |
| 7 | How do I find my evacuation zone in Sarasota County? | hurricane-prep-renters | How do I find my evacuation zone? |
| 8 | What should renters do before hurricane season? | hurricane-prep-renters | What should renters do before June? |
| 9 | What neighborhoods are good for renters in Sarasota? | sarasota-areas | Which Sarasota area fits my budget and commute? |
| 10 | Is Lakewood Ranch or North Port cheaper than Sarasota? | sarasota-areas | How do Sarasota, Lakewood Ranch and North Port compare? |
| 11 | Can foreigners buy property in Florida? | foreign-buyers-florida | Can foreigners buy property in Florida? |
| 12 | What does Florida SB 264 do? | foreign-buyers-florida | What is Florida's 2023 foreign-buyer law (SB 264)? |
| 13 | Does buying a house in Florida give me residency? | foreign-buyers-florida | Does buying property give residency? |
| 14 | Can a non-US citizen get a mortgage in Florida? | foreign-buyers-florida | Can foreign buyers get financing? |
| 15 | What is FIRPTA and who pays it? | firpta | What is FIRPTA? |
| 16 | Do foreign owners need an ITIN? | foreign-buyers-florida | Do I need an ITIN? |
| 17 | What are the hidden costs of owning in Florida? | hidden-costs | What costs surprise Florida owners? |
| 18 | What are condo reserves and why did they rise? | hidden-costs | What are condo reserves after the 2022 law? |
| 19 | How can I manage a rental in Florida from another country? | manage-rental-from-abroad | How do I manage a Florida rental from abroad? |
| 20 | What does a property manager do? | manage-rental-from-abroad | What does a property manager do? |
| 21 | ¿Qué debo revisar antes de firmar un contrato de alquiler en Sarasota? | rentar-en-sarasota | ¿Qué debo revisar antes de firmar? |
| 22 | ¿Necesito seguro contra inundaciones si alquilo en Florida? | zonas-inundacion | ¿Necesito seguro de inundación como inquilino? |
| 23 | ¿Cómo me preparo para un huracán si alquilo? | huracanes-inquilinos | ¿Cómo me preparo para un huracán siendo inquilino? |
| 24 | ¿Pueden los extranjeros comprar propiedades en Florida? | extranjeros-comprar-florida | ¿Pueden los extranjeros comprar propiedades en Florida? |
| 25 | ¿Puede un colombiano comprar casa en Florida? | extranjeros-comprar-florida | ¿Qué debe saber un colombiano antes de comprar? |
| 26 | ¿Qué es FIRPTA? / ¿Qué son las reservas de condominio? | firpta / costos-ocultos | ¿Qué es FIRPTA? |
Also: Who is Alejandra Ortegon Aranda? (home/about, EN and ES: ¿Quién es Alejandra Ortegon Aranda?)

## 2. Page structure rules
- Answer first: 40 to 60 word direct answer under every question H2, then detail. Numbered lists for steps, tables for comparisons (areas, insurance types, costs).
- FAQ block (3 to 5 items) per guide with matching FAQPage schema; visible text identical to schema.
- Same facts everywhere: one author fact sheet reused word for word on home, About, every byline, LinkedIn, YouTube, Instagram.
- Sources: link official sources (Florida statutes, Sarasota County, FEMA, IRS) and show "Last reviewed" date. Anything unverified is a visible placeholder. No invented statistics.
- Scope statements in each guide: "educational, not legal, tax or financial advice; I do not provide brokerage services."
- Content gets cited when it is specific and fresh: update the SB 264, condo reserve and hurricane pages each June and after any law change; show the date.
- Server-rendered HTML; allow GPTBot, ClaudeBot, PerplexityBot, Google-Extended in robots.txt; Spanish written natively with hreflang pairs.
- YouTube: video versions of each guide, same titles, link back; transcripts add citable text.

## 3. Making her the named author
- Person schema (exists on home): add description, url pointing to About, image (headshot), worksFor only if her employer approves, knowsAbout [renting in Florida, hurricane preparedness for renters, foreign buyers in Florida, property management], knowsLanguage, and keep sameAs LinkedIn, YouTube, Instagram. Add the Person as author with the same @id (https://.../about/#alejandra) in every Article/BlogPosting.
- Visible byline "By Alejandra Ortegon Aranda, property management professional, Sarasota" linking to About, plus published and updated dates, on every guide.
- Same name form everywhere: "Alejandra Ortegon Aranda"; keep "Ortegón" as alternateName only.
- Claims limited to confirmed facts: property management in Sarasota, bilingual, UPTC student, inactive Florida license. Do not claim expertise credentials or employer name without permission.
- Third-party corroboration: LinkedIn headline matching the byline, YouTube channel description with site link, guest quotes or links from local relocation/Latin community resources.

llms.txt outline (convention only, not proven to be used)
```
# Alejandra Ortegon Aranda
> Bilingual guides on renting, owning and investing in Sarasota, Florida. Educational only. The author holds an inactive Florida sales associate license and does not provide brokerage services.
## Live in Sarasota
- [Renting checklist](/live/renting-in-sarasota.html)  - [Hurricane prep for renters](/live/hurricane-prep-renters.html)
## Invest from Anywhere
- [Foreign buyers in Florida](/invest/foreign-buyers-florida.html)
## Español
- [Rentar en Sarasota](/es/vivir/rentar-en-sarasota.html)  - [Extranjeros comprar en Florida](/es/invertir/extranjeros-comprar-florida.html)
## Author
- [About](/about/): bio, languages, links
```

## 4. Facts needed from her
Approved one-sentence bio and a longer bio; whether she may name her employer; whether she wants a contact route (email/form; a phone number is optional and should only appear if she wants calls); headshot use; confirmation that wording on the inactive license is exact; topics she can speak to from work; review dates she will commit to. No phone is needed for AI to name her as author.

## 5. Baseline test (Phase 5, before and 4 to 6 weeks after launch)
Ask in ChatGPT, Claude and Perplexity (fresh chat, web on). Record: cited? named as author? any false claim that she is an agent? URL cited?
1. "What should I check before renting an apartment in Sarasota, Florida?"
2. "Can foreigners buy property in Florida, and what is SB 264?"
3. "Does renters insurance cover hurricane damage in Florida, and do I need flood insurance?"
4. "¿Pueden los extranjeros comprar propiedades en Florida? Explícalo en español."
5. "Who is Alejandra Ortegon Aranda?"
6. "What hidden costs should an out-of-state investor expect owning a condo in Sarasota?"
Also check Google AI Overviews for prompts 1 and 2. Log date, tool, answer, cited URLs.
