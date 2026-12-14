# QA and Release Gates

Release output only after it passes all relevant gates. When any required venue photo or map is missing, keep incomplete documents private and report the blocker. Provide a text-only edition only when the traveler explicitly requests one. The scripts enforce structural/procedural checks only; editorial and factual accuracy still require human/agent review and source validation.

## Date/naming gate

- [ ] Actual final DOCX/PDF basenames follow YYYY.Country.City and every date period, using ASCII English names. Same basename for both; cross-year endpoints remain unambiguous.
- [ ] Any number of date_ranges accepted; no merged gaps, no artificial segment-count limit, no gap-day schedules. Cover and day list reflect actual separated periods.
- [ ] English labels researched when input names are non-English; no generic filename fallback.

## Structural gate

- [ ] `SKILL.md` frontmatter valid; all referenced resources exist.
- [ ] Cover identity, dates/place, real TOC, chapter order.
- [ ] Original main categories covered, including Tokyo-only and Kobe/Nagoya-only categories (or explicitly merged/NA in coverage log).
- [ ] `Sightseeing & Adventure` splits: Main Destination / Around Area / Tours.
- [ ] Canonical Around Area means **same-day out-and-back**; not a main-city alias.
- [ ] Regional maps A… correctly reference corresponding destinations and schedules.
- [ ] Arrival + departure, hotel + transport, food and shopping, passes and tourist offices, important numbers and links accounted for.

## Updated reader contract gate

- [ ] Attached reference inspected for uncertain presentation choices; latest explicit comments override older reference details.
- [ ] Every attraction/nested facility, shop, restaurant/café/bar and hotel has a specific real photo in its own card; catalogue, markers and photo IDs reconcile against all venues in tables/prose. Hotel access map is additional.
- [ ] Missing service numbers result in actual researched dated primary and backup services, after predecessor/immigration/baggage/terminal/boarding margins. No broad timetable window substitutes for a published actual service.
- [ ] All sensible transport modes considered; show three or more useful alternatives where available, no invented mode padding. TRANSPORT_PLAN arithmetic and source applicability checked.
- [ ] No internal reasoning/compliance monologues; Around Area titles are only destinations/themes.
- [ ] Tours explain distinctive activities/experience/participation. Tickets & Prices lists transport/attraction passes, combinations and discounts, no budgets.
- [ ] Accommodation is a factual, illustrated hotel card with contact/access, no default daily-routine filler.
- [ ] Each photo/caption/heading placement checked after rendering; no orphan captions, distorted images, split rows or unreadable maps.

## Whole-brochure visual review

- [ ] Review all substantive body chapters and topics, including those outside Attractions and Sightseeing & Adventure. Confirm the visual coverage table in `research/QUALITY_REPORT.md` records embedded asset IDs or an evidence-based exception for each topic.
- [ ] Verify that relevant photos, maps and illustrations are physically present beside the right content in both rendered versions; check captions, legibility, licensing and repetition. Review the distribution by chapter, not just the aggregate image count.
- [ ] Return to research or composition before release if a substantive chapter is text-only and suitable visuals can reasonably be sourced. A best-effort thematic exception never waives a mandatory venue photo or map.

## Operational gate

- [ ] Incoming/return transit modes, terminals, station exits, real travel duration, realistic interchange and luggage allowances.
- [ ] `journey.outbound.origin` identifies the journey starting point and `journey.return.destination` identifies the final return endpoint; these may differ and must not automatically be set to the same value.
- [ ] Each Around Area entry independently has outbound and return route and enough visiting time, with same-day return verified if claimed.
- [ ] Venue hours/closure days and ticket prices are relevant to chosen dates and cited.
- [ ] Weather, disruption and alternative plans.
- [ ] No invented departure times, local maps, reservation links or live availability.

## Evidence gate

- [ ] User plans differentiated from real bookings.
- [ ] Historical sources not treated as up-to-date logistics.
- [ ] Provenance / checked dates stored in evidence ledger.
- [ ] Photographs/maps licensed or user-provided with appropriate attribution.
- [ ] Nothing sensitive copied from ticket/booking paperwork to publicly distributable example.

## Editorial gate

- [ ] No template markers (`[Attraction 1]`, TODO, TBD etc.) remaining in final publication.
- [ ] Proper local-language place names and unambiguous region/station identity.
- [ ] Assign one home to each explanation and venue card. Compare the topic list, schedule, tours and venue entries for paraphrased repetition. Keep only the brief identifiers, timings, essential warnings, citations and contact details needed at the point of use.
- [ ] Review a contact sheet of all photos, illustrations and maps for crops or slight edits. Preserve distinct photos of a place, mandatory venue coverage, full map resolution and credits. Replace repeated mandatory imagery with a different verified view.
- [ ] Run the final validator and `verify_published_media` after every export. Check repeated or near-identical prose, image paths, pixels and visually similar placements separately within the source, DOCX and PDF. Resolve flagged pairs before release. Matching pictures across the two formats are expected. Record the counts in the private quality report.
- [ ] Source references functional; clear map/ticket/restaurant data.
- [ ] Date, time, currency symbols and units consistent.
- [ ] Default DOCX + PDF deliverables generated and independently checked. PDF actually uses Oswald for English letters, numerals, cover, TOC and header; corresponding DOCX Latin styles declare Oswald. CJK characters are legible and uncorrupted.
- [ ] `PROJECT.md`/`TASKS.md` accurately reflect outstanding tasks and verified status.

## Download gate (after successful document export)

- Record document quality and download delivery separately. A valid PDF/DOCX on disk is an export, not proof of delivery to the traveler.
- In ChatGPT or Codex chat, save the audited files through the available native file/Library mechanism in the correct account and workspace. Prefer native attachments in the requesting chat; use verified saved-file links when attachments are not supported. Confirm successful save, matching filenames and nonzero sizes from receipts or a saved-file lookup. For attachments, confirm the attachment send was accepted or visible if the surface exposes that check. If a readback or download check is available, verify the saved copy; do not claim the traveler opened it.
- If attachment size or format is rejected, try a verified ZIP holding the same audited DOCX and PDF, or attach the two files separately if the bundle is too large. Validate the ZIP by extracting it and checking that the files match the audited exports. Never shrink mandatory maps or change guide content to fit a delivery limit.
- Never present `sandbox:` URLs that refer only to a local Windows/macOS/Linux path, a temporary workspace link, or a failed upload as a chat download. If no supported persistent handoff succeeds, say which files were exported and which were not delivered. Preserve the exports, and give a plain local folder path only if they were verified on the traveler's own accessible computer. On resume, retry delivery from those existing exports before re-exporting. Do not repeat an upload or send with an uncertain outcome until its receipt or destination has been checked.
- For CLI-only runs or an explicit local-only request, verify and report the local output directory instead of promising a chat attachment. Keep receipts and local paths out of the brochure itself.

## Release classification

- `SCAFFOLD`: an initialized file and task structure, NOT a finished guide.
- `DRAFT`: substantive content underway; unverified operational details explicitly labeled.
- `RESEARCH-COMPLETE`: content and ledger populated; must still pass review.
- `FINAL`: editorial and operational gates passed and deliverables verified.

Never turn scaffold/draft validator success into a claim that train times or tickets are factually confirmed.


## Multilingual labels and three-level contents (mandatory)

Requests may use any language, including Chinese; guide narrative defaults to Simplified Chinese. Every important place, attraction, transport station and route needs Chinese + English. Japanese destinations also need original Japanese names, verified kana pronunciation and romanization; never invent unverified readings. See `multilingual_names_and_pronunciation.md`. Final DOCX/PDF contents require Heading 1-3, actual page numbers and clickable links; see `legacy_layout_contract.md`. The English language of skill documentation and examples does not change generated-guide defaults.


## Four permanent operational gates

- [ ] Arrival & Departure reflect ACTUAL outbound + return modes; flight is optional. Rail/coach/ferry/driving/mixed segments must be properly planned.
- [ ] If `hotel` is supplied, brochure contains the exact provided name/address and hotel-to-terminal directions; if missing, recommendations are UNBOOKED.
- [ ] Actual licensed/source-backed photographs and actual geographic map images in both DOCX/PDF, not just hyperlinks. `MEDIA_MANIFEST.json` complete and physical DOCX/PDF image audit passed.
- [ ] Start each H1 on a new page. Keep an H2 immediately following its parent H1 on the same page when no visible content intervenes. Start all other H2s on a new page. H3 may flow. Check both DOCX and PDF. Verify no orphaned headings or isolated heading-only pages.
- [ ] Schedule remains H2 under Attractions & Schedule after Attractions and the maps; it is not a standalone H1 before Accommodation.

## Mandatory map and final-link audit

Verify every map is an authentic Google Maps browser screenshot at native high resolution, with readable final-size labels and unaltered visible attribution. Confirm capture metadata against actual image dimensions; downloaded low-resolution maps and artificial upscaling fail. Check final References/Bibliography links for destination and Around Area travel relevance. Remove image-only sources, direct media, repositories, license pages and production tools from the final link list; retain required image credits nearby and complete media provenance internally.
