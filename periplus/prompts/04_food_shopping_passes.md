# Phase 4 — Delicacy & Shopping / Recommends & Tips

Read all completed research and original Seven Ninths content specifications. Research and write substantive `research/04_food_shopping_tips.md` with:
- Restaurant & Café & Bar: numerous actual venues across itinerary neighborhoods, local name, cuisine, signature dishes, general price level if supported, nearest station, hours/closures, whether booking is advisable, official link, suitability for coffee/bakery/photography preferences.
- Supermarket & Store & Market: malls, major department stores, specialty shops, local markets, underground malls, independent retail, pertinent opening hours, access, tax-free notes if verified.
- Tourist Travel Pass & Ticket: operator, validity, coverage, conditions, prices dated with sources, comparisons versus pay-as-you-go; list passes only if genuinely useful and verify named pass still exists for the trip dates.
- Tourist Center: named offices, services, hours, luggage storage/forwarding if official info exists.
- Practical Information: currency, payment, consular support for the traveler's nationality when provided (don't assume), emergency calls, useful links to official municipal, rail, bus and tourism sources.

Only recommend geolocatable existing providers; do not claim a restaurant is open or bookable now without live-capable evidence. Append distinct source URLs to the evidence ledger. Avoid generic unsourced top-ten lists.


## Mandatory language-independent input, multilingual names and legacy layout

Accept traveler input in any language, including Chinese; never demand an English prompt. Generate narration in `request.json` customization.language, defaulting to Simplified Chinese (`zh-CN`). Give every important place, attraction, station, line, hotel and restaurant English-first, then Chinese (where available) titles; use Simplified Chinese for main narrative. In Japan, also provide original Japanese script, verified kana and Hepburn romanization, with usable show-to-staff name cards. Apply `references/multilingual_names_and_pronunciation.md`. Use the three historical brochures for cover, header, footer and genuine three-level paginated TOC format only; research all current facts and fares independently. Apply `references/legacy_layout_contract.md`. Include names in the main body and route directions, not only an appendix. Keep this skill and every bundled example in English; this documentation policy does not change input/output language support.


Acquire a specific real photo for EVERY dining and shopping venue, with publication permissions; optional retail floor plans are supplementary, save in `photos/` and register accurate provenance. The printed guide MUST contain real sourced image assets, not just external URLs.

## Current reader and validation contract

Read `references/reader_contract.md`, `references/service_selection.md` and `references/kobe_reference_contract.md`. Apply attached-reference presentation choices and latest explicit instructions. Keep process reasoning in research, use destination-only Around Area titles, make Tours experiential, and put passes/combined discounts rather than budgets in Tickets & Prices. Every venue card (attraction, shopping, dining, hotel, including nested venues) needs its own real photo and catalogue/marker association; never satisfy this with aggregate counts. Hotel photo and access map are separate requirements. Maintain ENTRY_CATALOGUE and TRANSPORT_PLAN; validate all entries, preceding-activity buffers and concrete service recommendations.


## Date periods and final filenames

Read `references/filename_and_date_periods.md`. Preserve all `date_ranges` (any count); arrange only their inclusive active days, never gap days. Enrich verified `country_en`/`destination_en` without extra traveler input. Write actual DOCX/PDF basenames as `YYYY.Country.City.MMDD-MMDD[.MMDD-MMDD…]`, every period retained and ASCII English only; use the documented full-year variant across years. Keep internal manuscript filename stable.

**Immutable publication contract:** Follow `references/immutable_skeleton_contract.md`. Use the current consolidated Master Skeleton once per topic, preserving fixed labels, levels and order. Cross-reference earlier details. Reserve a different image for every placement, including introductions, tours and schedules. Schedule remains H2 under Attractions & Schedule, after Attractions and the area maps. Start each H1 on a new page. Keep an H2 immediately following its parent H1 on the same page when no visible content intervenes. Start all other H2s on a new page. H3 may flow. The pagination requirement overrides historical examples. `Around Area` is the approved correction. Bilingual titles must be English first, Chinese second when present; narrative remains Simplified Chinese by default. Keep ALL internal reasoning, compliance, QA and author commentary out of the traveler-facing manuscript; write them in research notes only. Entry-by-entry genuine embedded photographs are mandatory for each attraction, nested venue, restaurant, cafe, bar, shop, market and hotel. Run `scripts/skeleton_audit.py` and the full media gate before marking FINAL.
