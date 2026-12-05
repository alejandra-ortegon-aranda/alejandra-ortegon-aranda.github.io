# HANDOFF.md (read this first in a new chat)
Project: rebuild Alejandra's site per the brief in the uploaded website-build-prompt.md (5 phases, stop after each for her usage check and "go").
Branch: claude/relaxed-darwin-w9a7he. Nothing is live until Phase 5 and her yes. The live course blog on main stays untouched until then.
Planning files: project/FACTS.md (only source of facts), project/work/<role>/ reports. Before Phase 5, project/ and HANDOFF.md must not be published (move out or exclude).

## Decisions
- 2026-12-04: The site to rebuild is her Sarasota guides site (separate repo alejandra-ortegon-aranda/sarasota, cloned at /home/user/sarasota). It is NOT an agent site: license inactive, she works in property management. Bilingual EN + ES. The new site replaces the course blog at the root address at Phase 5 (git history keeps the old blog).
- Plan (to confirm at Phase 3): build in this repo so it serves at the root and later at her name domain; /sarasota/ URLs redirect.

## Status
- Phase 0: done; facts in project/FACTS.md.
- Phase 1: DONE 2026-12-04 (reports in project/work/). Gap: no verified competitor list for the guides-site angle (search budget spent on wrong premise, page fetches blocked). Redo a small pass when web access allows.
- Phase 1 outcomes: positioning = plain EN/ES answers on renting, owning, investing in Sarasota from inside apartment management, pointing to licensed pros. Keep existing 12 URLs, add areas, flood zones, hidden costs, manage from abroad, FIRPTA, /about/. Person schema with stable @id on every page.
- Note: GitHub Pages cannot do server 301s; use redirect stub pages (meta refresh + canonical) when moving /sarasota/ to the root.
- Waiting on her: Phase 1 usage numbers and "go"; main visitor action; email; can employer be named; license reactivation plans; GitHub reconnect so pushes work.
- Phase 2: picker built and published (private artifact https://claude.ai/artifact/G2jtktsQXCbfqrbknkp4yZ, source project/design-picker/). WAITING for her pasted picks. Then: final tokens, logo direction, favicon, 1200x630 share card. Inspiration links still unopened (network blocked).
- Environment note: Bash has no general internet. WebSearch works; WebFetch cannot resolve most hosts, so research is from search snippets only. Push to GitHub refused (403) until she reconnects GitHub; work exists only in this container.
- First research pass used the wrong premise (active agent). Both agents re-briefed; reports in project/work/ being overwritten.

## 2026-12-05 requests from her (in Spanish)
- Wants: lead collection, millions in revenue, reputation as a successful entrepreneur, languages EN/ES/PT/FR auto-picked by visitor language, contact = form + WhatsApp. Did not pick a design; proposed default: direction C + Sarasota Modern palette.
- Declined parts (explained to her): building a database of wealthy people's private assets without consent; being paid to connect lenders and buyers without a license; inventing success claims.
- Offered instead: opt-in investor lead magnet (bilingual guides -> form with budget, country, timeline, financing), reputation plan (owned site + profiles, Google "Results about you", people-search opt-outs, attorney for false content), license reactivation as the legal path to referral income.
- Asked her: permission to search her name for a reputation audit; what she wants cleaned; license reactivation plans; recommended EN+ES first, PT+FR after launch.

## Phase 3 build (2026-12-05)
- Her answers: clean design + information; license reactivation planned next year (not on site); email a.aranda.realestate@gmail.com; phone/WhatsApp +1 513 415 4029. Name search found nothing negative.
- Design chosen by me (she let me): direction C Bilingual Desk, Sarasota Modern palette, Instrument Serif + Instrument Sans (self-hosted, OFL).
- Generator: `python3 project/build/build.py` (settings in project/build/settings.json, guides in project/build/content/guides) writes `site/` (21 pages EN+ES, sitemap, robots, llms.txt). Scan: `python3 project/build/scan.py` (banned words, em dashes). Share images: project/build/make_images.js.
- Checks passed: no horizontal overflow at 320/390/1440/1920/2560; JSON-LD parses; no broken internal links; scan 0 problems; text >= 17px; buttons >= 48px.
- Forms use FormSubmit (free, no account, third party). NEEDS HER OK before going live; first real submission sends her an activation email she must click.
- Next: Phase 4 review panel (fact-check guide legal content: SB 264, FIRPTA, Ch. 83; privacy page attorney check), then PT/FR, then Phase 5 (domain she buys, move site to root replacing course blog only after her yes, /sarasota/ redirect stubs, Search Console/Bing).
- Preview locally: `cd site && python3 -m http.server 8765`.

## Phase 4 review and fix (2026-12-05) DONE, waiting for her "go"
- Panel (3 combined reviewers): reports in project/work/review-brand-ux, review-seo-a11y, review-facts.
- Brand scores: first run whole site 6.9; re-check after fixes 8.0 (Home 8.3, ES home 8.1, Live 7.8, Invest 7.5, About 8.0, Contact 7.9, Guide 8.2). No Critical or High open except two that need her: new professional headshot (old file only 520x650) and more invest guides.
- After re-check also fixed: DBPR license-search link in footer and contact, stacked select fields, phone avatar near kicker.
- Lighthouse mobile 95 to 100 all categories, LCP 0.9 to 1.5 s, CLS 0. axe: 0 issues on 21 pages x 2 widths. No overflow at 320/390/640/1440.
- Fact fixes done (deposit notice by email, SB 264 China rule and court status, 30% rent withholding, about page wording, privacy names FormSubmit and WhatsApp). Legal points still "verify with attorney".
- Photos from her: watermarked studio photo (needs photographer permission + unwatermarked file) and a Miami street photo (not Sarasota, sunglasses). Neither used. Not committed (repo is public). Waiting for professional headshot and Sarasota photos.
- Open for her: OK to use FormSubmit; real reply time for contact page; neutral email optional; can she reply in PT/FR; next guide (hidden costs of ownership).
- To reach 9+: real headshot + Sarasota photos, 2 to 3 more guides, reply-time line.
