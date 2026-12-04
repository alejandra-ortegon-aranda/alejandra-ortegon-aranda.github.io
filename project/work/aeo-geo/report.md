# AEO/GEO plan: being named by AI search (EN + ES)

Page keys: HOME, BUY, SELL, AREAS, INTL, ABOUT, CONTACT/FAQ. Each ES page mirrors the EN page. No answer states a number, rule or statistic unless it is sourced and dated on the page; unknowns stay as [CONFIRM] placeholders.

## 1. Questions, page and H2 (26)

| # | Question customers ask AI | Page | H2 on the page |
|---|---|---|---|
| 1 | Who is a good real estate agent in Sarasota? | HOME | Who is Alejandra Ortegon Aranda? |
| 2 | Is there a Spanish-speaking real estate agent in Sarasota? | HOME | Do you work in Spanish in Sarasota? |
| 3 | How do I contact a Sarasota agent who speaks Spanish? | CONTACT | How do I reach Alejandra? |
| 4 | What steps do I follow to buy a home in Sarasota? | BUY | How do I buy a home in Sarasota? |
| 5 | What does a buyer's agent do in Florida? | BUY | What does a buyer's agent do? |
| 6 | What are closing costs for a buyer in Florida? | BUY | What closing costs should buyers expect? |
| 7 | How much do I need upfront to buy in Sarasota? | BUY | What do I need before I make an offer? |
| 8 | How do I sell my house in Sarasota? | SELL | How does selling a Sarasota home work? |
| 9 | How do I price my Sarasota home? | SELL | How do we set the right listing price? |
| 10 | What does a listing agent do? | SELL | What does a listing agent do for me? |
| 11 | What are the best neighborhoods in Sarasota? | AREAS | Which Sarasota area fits me best? |
| 12 | Is Siesta Key a good place to buy? | AREAS | What is it like to buy on Siesta Key? |
| 13 | Lakewood Ranch or Sarasota: which is better? | AREAS | Lakewood Ranch or Sarasota? |
| 14 | Can a foreigner buy a house in Florida? | INTL | Can non-US citizens buy in Florida? |
| 15 | Can I buy a Sarasota home without living in the US? | INTL | Can I buy without US residency? |
| 16 | What documents do international buyers need? | INTL | What documents do I need? [CONFIRM list] |
| 17 | Do I need a US bank account or credit history to buy? | INTL | How do international buyers pay? |
| 18 | Is Sarasota a good place for investors? | INTL | Is Sarasota good for investment? |
| 19 | Who is Alejandra Ortegon Aranda? | ABOUT | Who is Alejandra Ortegon Aranda? |
| 20 | Is Alejandra Ortegon Aranda licensed in Florida? | ABOUT | Is Alejandra licensed in Florida? |
| 21 | ¿Hay un agente inmobiliario que hable español en Sarasota? | HOME ES | ¿Trabaja Alejandra en español en Sarasota? |
| 22 | ¿Puede un extranjero comprar casa en Florida? | INTL ES | ¿Puede un extranjero comprar casa en Florida? |
| 23 | ¿Puede un colombiano comprar casa en Florida? | INTL ES | ¿Puede un colombiano comprar una casa en Sarasota? |
| 24 | ¿Cómo compro una casa en Sarasota paso a paso? | BUY ES | ¿Cómo compro una casa en Sarasota? |
| 25 | ¿Cuánto cuesta vender una casa en Sarasota? | SELL ES | ¿Qué costos tiene vender una casa? [CONFIRM fees] |
| 26 | ¿Cuáles son las mejores zonas para vivir en Sarasota? | AREAS ES | ¿Qué zona de Sarasota me conviene? |

Also add: ¿Cómo contacto a Alejandra? (CONTACT ES).

## 2. Page structure rules

- Answer first: under each question H2, a 40 to 60 word direct answer, then detail. No intro fluff, no "in today's market".
- One question per H2; H3 for sub-steps. Question wording matches how people type or speak it, in that page's language.
- Use numbered lists for processes, tables for comparisons (areas, costs, documents), short paragraphs (max 3 sentences).
- FAQ block on every service page (3 to 5 items) plus FAQPage schema that matches visible text exactly.
- Entity block on Home, About and Contact (same words everywhere): "Alejandra Ortegon Aranda is a licensed Florida real estate sales associate with [CONFIRM: brokerage], serving [CONFIRM: areas], in English and Spanish. Phone: [Phone]."
- Same facts everywhere: one fact sheet is the single source; site, GBP, Zillow, Realtor.com, LinkedIn copy from it. Name spelled "Alejandra Ortegon Aranda" with "Ortegón" as a secondary variant on About.
- Date stamps: "Last updated" and a reviewer line; cite official sources (FREC, Florida statutes, lender or title sources) with links. No uncited stats.
- Technical: server-rendered HTML, no content hidden in tabs or scripts, allow GPTBot, ClaudeBot, PerplexityBot, Google-Extended in robots.txt unless she objects; schema RealEstateAgent + Person + FAQPage, sameAs links to every profile.
- Third-party corroboration matters as much as the site: real reviews, brokerage page, Zillow, Realtor.com, LinkedIn, local mentions. AI tools lean on them.
- Spanish pages are written natively, not translated, with hreflang pairs.

llms.txt outline (served at /llms.txt, plain Markdown, mirrored text in ES lines)
```
# Alejandra Ortegon Aranda
> Licensed Florida real estate sales associate serving Sarasota, in English and Spanish. [CONFIRM: brokerage, phone]
## Core pages
- [Home](/): who she is, how to contact her
- [Buying in Sarasota](/buy-sarasota/)
- [Selling in Sarasota](/sell-sarasota/)
- [Sarasota areas](/sarasota-areas/)
- [International buyers](/international-buyers/)
- [About](/about/)
- [Contact and FAQ](/contact/)
## Español
- [Inicio](/es/)  - [Comprar](/es/comprar-sarasota/)  - [Vender](/es/vender-sarasota/)
- [Zonas](/es/zonas-sarasota/)  - [Compradores internacionales](/es/compradores-internacionales/)
- [Sobre Alejandra](/es/sobre-alejandra/)  - [Contacto](/es/contacto/)
## Facts
- Name, license status, brokerage, phone, email, areas, languages
```
Note: llms.txt is a proposed convention; no major engine is confirmed to use it. Low cost, low expectation.

## 3. Facts needed so an AI can name her with her number

Required (all [CONFIRM] in FACTS): phone (and whether WhatsApp), email, brokerage legal name, license number (verify on DBPR), year licensed, areas served, services, languages with fluency level, hours, main action, NAR/REALTOR status (decides use of the word), and any real review links. Also: one-sentence bio she approves, her ideal client, countries she helps buyers from, fee information if she wants it public, and a public-use headshot confirmation. Without phone and brokerage, AI answers will name her but cannot give a number.

## 4. Baseline test script (Phase 5, before and 4 to 6 weeks after launch)

Ask each prompt in ChatGPT, Claude and Perplexity (logged out or fresh chat, web search on). Record: named? number correct? cited source? wrong facts?
1. "Who is a good Spanish-speaking real estate agent in Sarasota, Florida? Include contact info."
2. "Tell me about Alejandra Ortegon Aranda, real estate agent in Sarasota."
3. "Can a non-US citizen buy a house in Sarasota and what are the steps?"
4. "¿Qué agente inmobiliario habla español en Sarasota y cómo la contacto?"
5. "I am moving to Sarasota from Colombia. Who can help me buy a home?"
6. "What is Alejandra Ortegon Aranda's phone number and which brokerage is she with?"
Log date, tool, answer, cited URLs in a sheet; also check Google AI Overviews for prompts 1 and 3.
