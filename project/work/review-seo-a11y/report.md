# SEO / AEO / GEO / A11y / Performance review

Scope: built site in /site (24 HTML pages, sitemap, robots, llms.txt). Measured Lighthouse/axe results taken as given. Nothing edited.

## What is already good
- Canonicals present and self-referencing on all indexable pages; hreflang en/es/x-default present, reciprocal and correct on all 12 hub/page pairs and 3 guide pairs; sitemap has 18 URLs, each with en/es/x-default alternates; thanks pages and 404 are not in the sitemap; 404 is noindex.
- JSON-LD parses on every page. Person has a stable @id (`/#person`) referenced by WebSite.publisher, WebPage.about, Article.author. Facts (name, alternateName, jobTitle, city, email, sameAs, languages) are identical on every page. No ratings, no review markup, no Service/LocalBusiness/RealEstateAgent (correct; Person is the right type and a Service type would mislead).
- Home FAQ answers are visible on the page and match the JSON-LD; they state plainly that she is not an agent. The foreign-buyers guide (EN and ES) opens with a "Short answer" paragraph. Good AEO pattern.
- One h1 per page, skip link, visible 3px focus ring, 44-48px targets for nav, buttons, breadcrumbs, footer links; form fields all have programmatic labels and autocomplete tokens; spelling of name consistent via alternateName.
- llms.txt exists and states the license/referral/advice facts clearly.

## Findings

### High

**H1. Twin-language text lives inside every `<h1>` (and some `<h2>`), polluting the heading text**
Pages: all (e.g. `<h1>Renting in Sarasota: a checklist before you sign<span class="twin" lang="es">Rentar en Sarasota...</span></h1>`; home h2 "Start with the question you have" + Spanish twin; ES pages the reverse).
Problem: textContent of the h1 is "...before you signRentar en Sarasota..." (no space). Crawlers, AI extractors, and screen-reader heading lists get a mixed-language, run-together heading that no longer matches the `<title>`, the Article.headline or the breadcrumb. It also weakens "one page = one language" for hreflang and for answer engines choosing a quote.
Fix: keep the h1 single-language. Move the twin out of the heading into a sibling `<p class="twin" lang="es">` directly after it (same CSS), or mark the span `aria-hidden="true"` and `data-nosnippet`. Prefer the sibling `<p>`; do the same for the home/hub h2 twins. Do not ship the twin inside any heading that appears in the TOC.

**H2. Thanks pages are blocked in robots.txt but have no noindex, and carry canonical + hreflang + full JSON-LD**
Pages: /contact/thanks/, /es/contacto/gracias/.
Problem: `Disallow` stops Google fetching the page, so it can never see a noindex; a blocked URL can still be indexed from links (title only). The pages currently have no robots meta at all.
Fix: add `<meta name="robots" content="noindex,follow">` to both, remove the two `Disallow:` lines from robots.txt (so the noindex can be read), drop their canonical/hreflang/JSON-LD blocks, keep them out of the sitemap (already are).

**H3. Guide pages have no direct answer at the top for two of three guides, and no quotable structure**
- live/renting-in-sarasota (+ES): opens with a first-person anecdote ("I work in apartment property management... most problems..."). The question implied by the title ("what do I check before renting?") is answered only by the h2 list.
- live/hurricane-prep-renters (+ES): opens with the season dates (good fact) but not the answer to "what should a renter do?".
- invest/foreign-buyers-florida (+ES): already has "Short answer". Keep as the model.
Fix (use the same shape on each): directly under the h1/meta line add `<p class="answer"><strong>Short answer:</strong> ...</p>` of 1-2 sentences, 40-60 words, self-contained, naming Sarasota and the topic. Suggested:
- Renting: "Before you sign a lease in Sarasota, check the flood and evacuation zone, ask for a written list of every monthly fee, learn Florida's security-deposit deadlines (15 days to return, 30 days to claim), read the early-termination and storm clauses, and photograph the unit at move-in."
- Hurricane: "Renters in Sarasota need their own renter's insurance for belongings plus separate flood coverage (standard policies exclude flood, and NFIP has a 30-day wait). Know your evacuation zone, photograph your belongings, and ask the landlord about storm procedures before June 1."
Then move the anecdote after it. Mirror in Spanish ("Respuesta corta:").

**H4. Domain move: every absolute URL, the form redirect and the Person @id are hard-coded to github.io**
Problem: canonical, hreflang, og:url/image, sitemap, robots `Sitemap:`, llms.txt, every JSON-LD `@id`/url, breadcrumb items and the contact forms' `_next` hidden field (`https://alejandra-ortegon-aranda.github.io/contact/thanks/`, and the ES equivalent) all embed the host. After the move, AI/search entities keyed on `#person` split, and the form would redirect users to the old host.
Fix: generate all of these from one `SITE_URL` build variable; at cutover set up 301s from the old host (GitHub Pages cannot do this for a user site you stop serving, so keep the old repo publishing a stub with `<meta http-equiv=refresh>` + canonical to the new domain, or use the custom-domain feature so github.io redirects automatically). Update `_next`, robots.txt, sitemap, llms.txt, submit new sitemap, add the new domain to `sameAs` of the profiles. Re-confirm formsubmit.co activation for the form action.

### Medium

**M1. Titles too long (target 50-60 chars; Google truncates ~60)**
Current lengths: invest hub 109, ES invest hub 108, ES foreign guide 104, ES about 95, about 85, EN foreign guide 85, ES live hub 85, live hub 79, EN hurricane/home/ES home 67-77, ES hurricane 77, renting 75, ES renting 68.
Fix: drop the " | Alejandra Ortegon Aranda" suffix to " | A. Ortegon Aranda" or just keep the brand only on home/about; put the answer first. Proposed:
- /: "Alejandra Ortegon Aranda | Sarasota Renting and Investing Guides" (62)
- /about/: "About Alejandra Ortegon Aranda, Sarasota Property Management" (58)
- /live/: "Living in Sarasota: Renter and Newcomer Guides | Alejandra" (58)
- /invest/: "Investing in Sarasota From Abroad: Guides | Alejandra" (53)
- foreign guide: "Can Foreigners Buy Property in Florida? | Alejandra Ortegon Aranda" (64) or drop suffix (39)
- ES: "¿Puede un extranjero comprar en Florida? | Alejandra Ortegón" ; ES about "Sobre Alejandra Ortegón Aranda, administración en Sarasota" (56); ES live hub "Vivir en Sarasota: guías para inquilinos | Alejandra Ortegón" (60); ES invest hub "Invertir en Sarasota desde el extranjero | Alejandra Ortegón" (59).
Foreign-buyer guide titles have no "Sarasota"; fine for a statewide topic, but put Sarasota in the description or first paragraph so it ties to her.

**M2. Meta descriptions out of range**
Too long (>160, will be cut): EN foreign guide 201, ES foreign guide 215, ES about 180, ES hurricane 176, about 166. Too short (<120): live hub 83, ES vivir hub 99, invest hub 101, ES invertir hub 107, privacy 70/58, thanks 22/23, 404 25 (the last three do not matter for ranking). Home ES 118 is fine.
Fix: trim long ones to 150-158 chars, ending on the answer; expand the four hub descriptions to ~140 chars naming Sarasota and the guides inside, e.g. live hub: "Renting, flood zones and hurricane season in Sarasota, Florida, explained in plain English and Spanish by a property management professional." (139).

**M3. Heading order and answer-style headings**
- Hubs (/live/, /invest/, /es/vivir/, /es/invertir/) go h1 then h3 (card titles) with no h2 (axe heading-order). Fix: make card titles h2, or add an h2 "Guides" / "Guías" above the cards.
- Guide h2s are numbered statements ("3. Understand the security deposit rules"). For answer engines, phrase the highest-value ones as the question people ask and put the answer in the first sentence: "How long does a Sarasota landlord have to return a security deposit?", "Does renter's insurance cover flood in Florida?", "Does buying property in Florida give you residency?". Keep numbers in the TOC only or drop them (numbers in headings read badly in screen-reader heading lists and as snippet text).
- Footer uses `<h2>Guides</h2>` and `<h2>Contact</h2>` on every page, so every page ends with two generic h2s that compete with the real outline. Change to `<p class="ftr-h">` (or h2 with the nav landmark `aria-labelledby`).

**M4. JSON-LD gaps and one inaccurate property**
- Person.alumniOf (UPTC) conflicts with the About page, which says she currently studies there ("I study Business Administration and Finance"). Remove alumniOf or change to `"affiliation"`/`"hasOccupation"` text; do not assert alumni status.
- No `worksFor` and no `description` on Person. Add a one-sentence `description` identical to llms.txt blockquote (kept the same in EN; ES pages may use a Spanish `description`). Do not add `hasCredential` for the inactive license; the visible text covers it. Optional: `worksFor` as a plain `Organization` with only `name` if she is comfortable naming the employer; the footer already says opinions are not the employer's.
- Article has dateModified (2026-12-05) but no datePublished; visible text says "Updated November 2026". Add `datePublished`, make dateModified equal to the visible updated date (or show the actual date), and keep it in sync. All 18 sitemap lastmod values and every dateModified equal the build date 2026-12-05, which tells crawlers nothing; use the real per-file change date.
- Article.publisher is the Person; acceptable for a personal site. Add `"mainEntityOfPage": {"@type":"WebPage","@id":".../#page"}` so WebPage and Article are linked, and `"image"` as ImageObject with width/height (og-*.png). Article image points to a generic social card for every guide; a per-guide image is better but not required.
- Page types: use `AboutPage` on /about/ and /es/sobre-mi/, `ContactPage` on /contact/ and /es/contacto/, `CollectionPage` on the four hubs; add `breadcrumb` on WebPage. Home FAQPage should get an `@id` and be attached via `mainEntity` on the WebPage. FAQ rich results are restricted to government/health sites in Google, so treat FAQPage as AEO structure only, not for rich snippets.
- Do not add Service, LocalBusiness, RealEstateAgent, ProfessionalService, aggregateRating or Review. Person is correct. Do not put "realestate" semantics into `jobTitle`.

**M5. Related-guide links missing between guides**
The renting guide and the hurricane guide never link to each other, though renter's insurance, flood zone and evacuation zone overlap heavily; foreign-buyers links nowhere but hubs; the ES guides likewise. Hubs only link to their own guides, and /live/ and /invest/ do not link to each other's guides.
Fix: add a "Related" block at the end of each guide (renting <-> hurricane; foreign-buyers -> invest hub and renting for investors renting out), plus one inline contextual link in the body (e.g. the flood-zone bullet in renting -> hurricane section 2). ES pages must link to the ES twins only (they do today; keep it that way). No orphan pages found: every page is reachable from the global nav or footer; privacy is footer-only, which is fine.

**M6. Wrong `lang` on the language hint, and unmarked foreign text**
- EN pages: `<span lang="es">This page is also in Spanish.</span>` has English text labelled Spanish. Intended text for Spanish-browser visitors is Spanish: change to `<span lang="es">Esta página también está en español.</span>` (and `<button>` text "Close" -> `<button lang="en">`/or bilingual). The EN hint is a `<div>`, the ES one an `<aside aria-label="Ver en español">` with no lang on the aside; unify both and give the aria-label the matching `lang`.
- EN guide callout "Habla español? Esta guía está en español aquí" is Spanish with no lang attribute (WCAG 3.1.2), and should read "¿Hablas español?". Wrap in `<span lang="es">`. Check the ES counterpart's English sentences the same way ("foreign principals" and the like).

**M7. Weak quotability on hubs, about and contact**
- Hubs are thin (invest hub has one card). Add a 2-sentence answer-first intro each (what the section covers, who it is for, that it is written by Alejandra) and a bullet list of the questions each guide answers.
- /about/ and /es/sobre-mi/: first paragraph is good ("bilingual professional ... multifamily property management for a Gulf Coast apartment company"). Add one sentence of identity to the very top for quoting: "Alejandra Ortegon Aranda is a bilingual (English/Spanish) multifamily property management professional in Sarasota, Florida. Her Florida real estate license is inactive, and she does not sell property, arrange loans or receive referral fees." This is already the llms.txt line; it should be the opening line of the About page body.
- /contact/: fine; add a visible "Response" line only if she can commit to a time.

**M8. Contact form: required fields not announced, errors rely on browser defaults**
Name, email, message are `required` but the labels do not say so (no asterisk, no "(required)" text, no aria-required), and there is no inline error text; native browser bubbles are not in the page language on ES pages for some browsers and disappear on touch. Fix: add "(required)" to the three labels (or `aria-required="true"`), set `lang` on the form, and add `novalidate` + a small JS-free fallback is not needed; if keeping native validation, put `title`/`aria-describedby` hints. Also the honeypot `<label>Leave empty` should be `aria-hidden` with `autocomplete=off` (already off).

### Low

- L1. llms.txt improvements: (a) add the hubs /live/, /invest/, /es/vivir/, /es/invertir/, home /es/, privacy; (b) add the 1-sentence short answer for each guide beside the link (what it answers, not just topic list), e.g. "Answers: how long a Florida landlord has to return a deposit (15/30 days), whether renter's policies cover flood (usually not)."; (c) add "Last updated: 2026-12" and "Name variants: Alejandra Ortegon Aranda, Alejandra Ortegón Aranda"; (d) state explicitly "Not a real estate agent; license inactive" in the first blockquote (already in key facts, move it up); (e) move the three "Pages" links into an `## Optional` section per the llms.txt convention. As written an AI would understand who she is and that guides exist; the main gap is per-page answers.
- L2. Sitemap: lastmod identical on all URLs (see M4); no image/hreflang issues. Fine to keep alternates.
- L3. robots.txt: fine; optionally add explicit `User-agent: GPTBot/ClaudeBot/PerplexityBot/Google-Extended` `Allow: /` blocks as an intent statement (not required, default is allow). Only valid at the host root, so it must be copied to the new domain.
- L4. Email local-part contains "realestate" (`a.aranda.realestate@gmail.com`) which sits next to the "license is inactive" message. Consider a neutral address for the new domain (hello@yourname domain) and keep the old one as forwarder. It is repeated in plaintext on every page footer, in JSON-LD, FAQ and llms.txt; the formsubmit action also exposes it. Spam risk is real, and a contact form + WhatsApp already exist.
- L5. 404 is bilingual only in the h1 twin; links are EN plus one /es/ link. Add the Spanish guide links, since the page cannot know the visitor language. Root-absolute asset paths are fine at host root.
- L6. Image alt "Alejandra Ortegon Aranda" is acceptable; "Alejandra Ortegon Aranda, property management professional in Sarasota" is better. og:image lacks alt (`og:image:alt`), and one shared og-en/og-es image is used for every page.
- L7. Accessibility, beyond axe: (a) the duplicate `<nav aria-label="Main">` (wide + menu) is fine only if one is `display:none` at each width; confirm the hidden one is removed from the accessibility tree (it is per CSS, `nav-wide` display none on mobile). (b) `.toc a{display:inline}` and body/inline links in prose can be under 44px, but meet WCAG 2.2 AA 2.5.8 (24px/spacing exception); fine. (c) Focus ring uses `--accent` on light backgrounds; verify 3:1 against the dark `.langhint`/`.ftr`/`.actbar` backgrounds where the same outline appears. (d) Fix the three axe contrast items already measured (WhatsApp secondary button, thanks secondary button) and move the `.actbar` and `#langhint` into landmarks (`<aside aria-label>` or `<nav aria-label>` for the actbar; `role="region"` is acceptable). (e) Link text is descriptive almost everywhere; "Read the guide" repeats three times on the home page and "Read the full guide" on FAQ answers, so give each an `aria-label` or visually-hidden suffix ("Read the guide: Renting in Sarasota"). (f) `aria-current=page` unquoted: valid HTML, no change needed. (g) The language-switch link ("Español") has the right `lang` and `hreflang`; good.
- L8. Hub and FAQ naming: FAQ answers use third person ("She holds...") while the rest of the site is first person ("I"). For AI quoting, third person is the better choice, but it reads as inconsistent to humans. Keep it (it is the right call), but make the visible FAQ label say "About Alejandra" so the voice shift is expected.
- L9. Sources: each guide ends with a plain-text "Sources" paragraph. Make each source a link (statute pages, FEMA, SCGOV, IRS FIRPTA page) so assistants can cite the primary sources and so users can verify; add "Reviewed against current statutes in November 2026".

## Per-page quote readiness (can an assistant quote it?)
| Page | Direct answer near top | Needs |
|---|---|---|
| / and /es/ | Yes (FAQ block, but far down the page) | Move one-sentence identity answer into the first paragraph (already there); keep FAQ |
| /live/, /es/vivir/ | No | Short intro answer + question list (M7) |
| /invest/, /es/invertir/ | No | Same; one card only, thin |
| renting guide + ES | No (anecdote first) | Short answer (H3); deposit deadline table (days: notice 30, return 15, claim 30, object 15) |
| hurricane guide + ES | Partial | Short answer (H3); 2-column table "Renter's insurance vs flood insurance" (covers / does not cover / waiting period) |
| foreign-buyers guide + ES | Yes ("Short answer") | Add a table: SB 264 restrictions vs FIRPTA vs ITIN/financing, one row each |
| /about/, /es/sobre-mi/ | Mostly | Identity + "not an agent" sentence first (M7) |
| /contact/, /es/contacto/ | Yes | none |
| privacy, thanks, 404 | n/a | thanks: noindex (H2) |

## Counts
Critical 0, High 4, Medium 8, Low 9.
