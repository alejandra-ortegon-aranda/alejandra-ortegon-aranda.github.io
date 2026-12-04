# HANDOFF.md (read this first in a new chat)
Project: rebuild Alejandra's site per the brief in the uploaded website-build-prompt.md (5 phases, stop after each for her usage check and "go").
Branch: claude/relaxed-darwin-w9a7he. Nothing is live until Phase 5 and her yes. The live course blog on main stays untouched until then.
Planning files: project/FACTS.md (only source of facts), project/work/<role>/ reports. Before Phase 5, project/ and HANDOFF.md must not be published (move out or exclude).

## Decisions
- 2026-12-04: The site to rebuild is her Sarasota guides site (separate repo alejandra-ortegon-aranda/sarasota, cloned at /home/user/sarasota). It is NOT an agent site: license inactive, she works in property management. Bilingual EN + ES. The new site replaces the course blog at the root address at Phase 5 (git history keeps the old blog).
- Plan (to confirm at Phase 3): build in this repo so it serves at the root and later at her name domain; /sarasota/ URLs redirect.

## Status
- Phase 0: asked for basics; facts in FACTS.md, many still missing.
- Phase 1: IN PROGRESS. Market analyst + strategist (one Sonnet agent), SEO + AEO/GEO (one Sonnet agent) running.
- Environment note: Bash has no general internet. WebSearch works; WebFetch cannot resolve most hosts, so research is from search snippets only. Push to GitHub refused (403) until she reconnects GitHub; work exists only in this container.
- First research pass used the wrong premise (active agent). Both agents re-briefed; reports in project/work/ being overwritten.
