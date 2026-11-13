# Seven Ninths Travel Brochure — Master Markdown Skeleton

> All fixed topical headings here are compulsory and immutable in the generated manuscript. The display title for a named place or venue is always English first, then Chinese where available. The only approved historical spelling correction is `Around Area`. The appendix is compulsory as a private research/QA record and MUST NOT be inserted into the reader-facing guide. This source file is English-only; generated narration defaults to Simplified Chinese.


> **Internal structural reference only: never copy this template into a finished brochure or publish a blank guide.** The DOCX/PDF exporter generates the cover and the three-level, page-numbered table of contents; omit `# COVER` and `# Content` from the final body manuscript. Generated brochures default to Simplified Chinese and accept Chinese, English, or mixed-language inputs. Place names in generated titles use English first, Chinese second where available; Japanese destinations additionally require original Japanese writing, verified kana pronunciation, and Hepburn romanization. The skill and all template instructions, labels, and examples remain English.

> Require at least one corresponding photograph for every attraction, nested facility, shopping venue, restaurant, cafe, bar, and hotel. A map does not substitute for a photograph. Tours emphasize experiences and themes; Tickets & Prices covers passes, combined tickets, and combination discounts, never an estimated trip budget. Keep internal rules, eligibility labels, and reasoning monologues out of the reader-facing brochure. Nearby-area headings contain only place names.

> Mandatory layout: **Start each H1 on a new page. Keep an H2 immediately following its parent H1 on the same page when no visible content intervenes. Start all other H2s on a new page. H3 may flow. Schedule remains Heading 2 under Attractions & Schedule in its original position after Attractions and the area maps.** Embed actual source-traceable images and geographic maps for each mapped area and important attraction; URL placeholders are insufficient. Arrival and departure may use any actual mode or combination of modes. Use the user-specified hotel directly.

> This unified skeleton derives from the existing **Nagoya 2024 / Kobe 2025 / Tokyo 2026** brochures.\
> Preserve every first-level, second-level, and functional module inherited from those brochures, abstracting repeated content into a reusable structure.\
> Preserve inherited category scope and established column names; normalize the historical misspelling `Around Aera` to `Around Area`.

---

# COVER

- Country: `JAPAN`
- Destination / City: `[CITY / REGION]`
- Travel Dates: `[YYYY.MM.DD – YYYY.MM.DD]` for each of any number of separate visit segments
- English Export Filenames: `[YEAR].[COUNTRY].[DESTINATION].[MMDD-MMDD].[MMDD-MMDD]...docx` and the matching `.pdf`
- Filename Example: `2026.Japan.Tokyo.0711-0712.0717-0719.docx`
- Preserve segment order and gaps; do not impose a fixed segment count. Use English country and destination names.
- Series / Footer Identity: `Seven Ninths Travel Brochure`
- Cover Image / Flag / Destination Visual: `[IMAGE]`

---

# Content

> Generate the actual table of contents during export, displaying at least three heading levels.

---

# Arrival & Departure

## Arrival - `[YYYYMMDD]`

### Flight (only when the actual journey uses air travel)

> If no flight number is supplied, research and recommend suitable concrete services for the travel date, with practical alternatives and connection buffers. Distinguish verified schedules from schedules not yet published; never invent a service or imply a booking.

- Airline & Flight Number:
- Aircraft:
- Departure Airport:
- Departure Terminal:
- Arrival Airport:
- Arrival Terminal:
- Departure Time:
- Arrival Time:
- Flight Duration:
- Time Difference:
- Notes: `All times are local`

### Primary Journey — Rail / Bus / Ferry / Drive / Mixed (use the actual modes)

- Travel Mode & Service (recommend a verified concrete service when unspecified):
- Origin (Chinese / English / Local Names in Generated Guide):
- Destination (Chinese / English / Local Names in Generated Guide):
- Departure and Arrival Local Times:
- Stations, Platforms, Terminals, Bus Stops, Parking Points:
- Operator, Transfers, Booking Status, Luggage Information:
- Actual Source-Traceable Platform / Geographic Map (Local JPG/PNG with Caption and Source):

### Airport / Station Transfer

> Compare all practical modes, including `Railway / Airport Bus / Bus / Metro / Ferry / Taxi / Auto`; use one or several as appropriate. When services are unspecified, recommend verified concrete departures and alternatives. Allow realistic time for preceding activities, immigration, baggage reclaim, walking distances, terminal changes, and transfers before selecting a departure.

#### Railway

- Service:
- Routes:
- Departure:
- Arrival:
- Departure Time:
- Arrival Time:
- Fare:
- Journey Duration:
- Platform:
- Ticket Purchase Method:
- Transfers:
- Notes:
- `[AIRPORT / STATION MAP IMAGE]`

#### Airport Bus

- Operator:
- Route:
- Boarding Point:
- Alighting Point:
- Departure Time:
- Arrival Time:
- Fare:
- Return Ticket / Validity:
- Journey Duration:
- Bus Stop:
- Notes:
- `[BUS STOP / TIMETABLE IMAGE]`

#### Other Transfer

- Type:
- Operator:
- Departure:
- Arrival:
- Fare:
- Journey Duration:
- Notes:

---

## Departure - `[YYYYMMDD]`

> Support Rail / Bus / Ferry / Drive / Mixed, just as for Arrival; never force an air-travel format. Identify the outbound origin and the final departure destination separately, since they may differ.

### Primary Journey — Rail / Bus / Ferry / Drive / Mixed (use the actual modes)

- Travel Mode & Service (recommend a verified concrete service when unspecified):
- Origin (Chinese / English / Local Names in Generated Guide):
- Destination (Chinese / English / Local Names in Generated Guide):
- Departure and Arrival Local Times:
- Stations, Platforms, Terminals, Bus Stops, Parking Points:
- Operator, Transfers, Booking Status, Luggage Information:
- Actual Source-Traceable Platform / Geographic Map (Local JPG/PNG with Caption and Source):

### Airport / Station Transfer

> Use the Arrival transfer structure, adapted to the actual modes and realistic preceding-activity buffers.

#### Railway

- Service:
- Departure:
- Arrival:
- Departure Time:
- Arrival Time:
- Fare:
- Journey Duration:
- Platform:
- Notes:
- `[STATION / PLATFORM MAP IMAGE]`

#### Airport Bus

- Operator:
- Boarding Point:
- Alighting Point:
- Departure Time:
- Arrival Time:
- Fare:
- Journey Duration:
- Notes:

#### Other Transfer

- Type:
- Departure:
- Arrival:
- Fare:
- Journey Duration:
- Notes:

### Flight (only when the actual journey uses air travel)

> If no flight number is supplied, research and recommend suitable concrete services for the travel date, with practical alternatives and connection buffers. Distinguish verified schedules from schedules not yet published; never invent a service or imply a booking.

- Airline & Flight Number:
- Aircraft:
- Departure Airport:
- Departure Terminal:
- Arrival Airport:
- Arrival Terminal:
- Departure Time:
- Arrival Time:
- Flight Duration:
- Time Difference:
- Notes: `All times are local`

---

# Accommodation

> If `request.hotel` is provided, use that hotel as the accommodation and route base. Otherwise research suitable recommendations without implying a booking. Accommodation is optional input; every listed hotel still requires at least one actual photograph and its own access/location map.

- Hotel Name:
- Chinese Name (generated guide):
- Local / Japanese Name (generated guide):
- Kana Pronunciation / Hepburn Romanization (Japanese destinations):
- English Name:
- Address:
- Postal Code:
- TEL:
- FAX:
- E-Mail:
- Website:
- Check-in:
- Check-out:
- Front Reception:
- Access:
  - JR:
  - Metro:
  - Airport Bus:
  - Airport Railway:
  - Other:
- Nearest Station:
- Recommended Exit:
- Walking Time:
- Entrance / Elevator / Reception Notes:
- Luggage / Storage Notes:
- `[CORRESPONDING HOTEL PHOTO]`
- Photograph Subject / Source / License:
- `[HOTEL LOCATION MAP]`
- `[STATION-TO-HOTEL ACCESS MAP]`

---

# Brief Sketch

> Main background chapter for the destination city or region.

## History

### `[Historical Period / Era 1]`

### `[Historical Period / Era 2]`

### `[Historical Period / Era 3]`

> If period subdivisions are unnecessary, write continuous prose under `History`. The Tokyo reference used period headings such as Edo Era, Tokyo Prefecture Era, and Tokyo Metropolis Era.

---

## Geography

### Administrative Region

- Administrative Divisions:
- Core Areas:
- Nearby Areas:
- Geographic Divisions:
- `[ADMINISTRATIVE MAP]`

### Climate

- Climate Type:
- Spring:
- Summer:
- Autumn:
- Winter:
- Precipitation:
- Wind:
- Typhoons / Snowfall / Extreme Weather:
- Seasonal Travel Notes:

---

## Population

- Total Population:
- Population Change:
- Population Distribution:
- Population Aging / Low Birth Rates:
- Foreign Residents:
- Other Demographic Features:

---

## Religion

> A standalone module inherited from the Tokyo reference. Retain it when religion is significant to the destination background.

- Major Religions:
- Shrine / Temple Traditions:
- Religious History:
- Religion and Urban Culture:
- Visiting Etiquette:

---

## Politics

### Local / Prefectural / Municipal Politics

- Administrative System:
- Local Government:
- Municipal / Metropolitan / Prefectural Levels:
- Local Assembly:
- Main Political Issues:

### National Politics

- National Electoral Districts:
- Relationship with Central Government:
- Other Relevant Background:

> Use an undivided `Politics` section when separate levels are unnecessary.

---

## Economy

### Primary Industry

- Agriculture:
- Fisheries:
- Distinctive Local Agricultural Products:
- Other:

### Secondary Industry

- Manufacturing:
- Traditional Industries:
- Heavy Industry:
- High Technology:
- Representative Companies:

### Tertiary Industry

- Commerce:
- Finance:
- IT:
- Healthcare:
- Tourism:
- Services:
- Representative Companies / Commercial Districts:

---

## Education

- Major Universities:
- National / Public / Private Institutions:
- Research Institutions:
- Education and Urban History:
- Representative Research Achievements:

---

## Culture

### Language & Dialect

- Dialect:
- Language Features:
- Common Local Expressions:

### Travel

- Main Tourism Resources:
- Urban Tourism Characteristics:
- Nature / History / Urban Life / Waterfront / Mountains:
- Representative Attractions:

### Literature

- Representative Writers:
- Literary Works Associated with the City:
- Place in Literary History:

### Literature & Art

> A combined category inherited from the Tokyo reference. Avoid duplication if `Literature` and `Art` are already covered separately.

### Localism

- Local Identity:
- Local Customs:
- Dialect:
- Regional Culture:
- City Character:

### Art

- Visual Arts:
- Contemporary Art:
- Public Art:
- Representative Artists / Art Activities:

### Art & Craft

- Traditional Crafts:
- Making Techniques:
- History:
- Representative Workshops:
- Purchase Locations:
- Participatory Experiences:

### Architecture

- Urban Architectural Styles:
- Historic Architecture:
- Modern Architecture:
- Representative Architects:
- Architecture Routes:

### Museum

#### `[Museum / Gallery / Cultural Facility 1]`

- Summary:
- Collection / Theme:
- Address:
- Opening Hours:
- Closed Days:
- Admission:
- Access:
- Website:
- Notes:
- `[CORRESPONDING VENUE PHOTO]`
- Photograph Source / License:

#### `[Museum / Gallery / Cultural Facility 2]`

---

### Events & Festivals

- Festivals:
- Fireworks Festivals:
- Seasonal Events:
- Art Festivals:
- Illumination Events:
- Dates and Times:
- Location:
- Access:
- Tickets / Reservations:

### Events

> A shorter category name inherited from the Tokyo reference; use either this heading or `Events & Festivals`.

### Delicacy

- Signature Local Foods:
- Sweets:
- Beverages:
- Everyday Regional Specialties:
- Local Specialties:
- Recommended Ways to Enjoy:

### Diet & Cuisine

> A category name inherited from the Tokyo reference; it must each retain their own heading with `Delicacy`.

### Media

- Television:
- Radio:
- Newspapers:
- Publishing:
- Films / Television Associated with the City:

### Sports

- Representative Teams:
- Main Venues:
- Local Sports Culture:
- Major Sporting Events:

### Subculture

- Anime / Manga:
- Games:
- Music:
- Anime / Manga Districts:
- Local Subcultures:
- Independent Bookshops / Live Music Venues / Small Theaters:

---

## Transportation

### Public Transportation

- Transport System Overview:
- Fare System:
- IC Cards:
- Main Interchanges:
- Operators:

### Highway

- Expressways:
- Urban Express Roads:
- Driving Notes:

### Roads

> The Tokyo reference used `Roads`; combine it with `Highway` or retain both as appropriate.

### Railways

- JR:
- Private Railways:
- Shinkansen:
- Main Hubs:
- Regional Railways:

### Railways & Metro

- JR:
- Metro / Subway:
- Private Railway:
- Main Stations:
- Transfer Notes:

### Metro

- Routes:
- Operators:
- Ticketing:
- Main Visitor Routes:

### Bus

- Municipal Buses:
- Private Buses:
- Sightseeing Buses:
- Airport Bus:

### Bus & Auto

> A category inherited from the Nagoya reference; combine `Bus` and automobile transport according to destination conditions.

### Ports

- Ports:
- Passenger Terminals:
- Sightseeing Boats:
- Cruise:
- International Routes:

#### Ferry

- Ferry Company:
- Terminal:
- Route:
- Fare:
- Schedule:
- Reservation:

### Airports

#### `[Airport 1]`

- IATA:
- Terminal:
- City Access:
- Railway:
- Bus:
- Taxi:
- Airport Facilities:

#### `[Airport 2]`

### International Exchange

> A standalone module inherited from the Kobe reference.

- Sister Cities:
- Sister Ports:
- International Organizations:
- Foreign Consular Offices:
- International Exchange History:
- International Communities:

---

# Attractions & Schedule

## Attractions

> Organize maps by geographic area, with each map covering a closely related group of attractions.

### Map A – `[AREA / DISTRICT]`

> Embed an actual geographic map as a local JPEG/PNG. Its caption identifies the map source, usage license, and geographic data source.

- Coverage Area:
- Map:
- Attraction Numbers:
- Transport Nodes:
- Hotel:
- Food:
- Photo Spot:
- `[MAP IMAGE]`

### Map B – `[AREA / DISTRICT]`

### Map C – `[AREA / DISTRICT]`

### Map D – `[AREA / DISTRICT]`

### Map E – `[AREA / DISTRICT]`

### Map F – `[AREA / DISTRICT]`

### Map G – `[AREA / DISTRICT]`

### Map H – `[AREA / DISTRICT]`

### Map I – `[AREA / DISTRICT]`

### Map J – `[AREA / DISTRICT]`

> Extend larger destinations with `Map K / L / M / N / O / P ...` as needed.\
> The Tokyo reference extended through Map P.

---

## Schedule

> Use a day-by-day overview table, as in all three reference brochures. Extend the table for any number of days and date segments; preserve gaps between separate visit segments.

| Day | Date | Morning | Afternoon | Evening | Main Area | Backup / Flexible Plan |
|---|---|---|---|---|---|---|
| Day 1 | `[YYYYMMDD]` |  |  |  |  |  |
| Day 2 | `[YYYYMMDD]` |  |  |  |  |  |
| Day 3 | `[YYYYMMDD]` |  |  |  |  |  |
| Day 4 | `[YYYYMMDD]` |  |  |  |  |  |
| Day 5 | `[YYYYMMDD]` |  |  |  |  |  |
| Day 6 | `[YYYYMMDD]` |  |  |  |  |  |

---

# Sightseeing & Adventure

## `[Primary City / Destination]`

### `[Attraction 1]`

- Chinese Name (generated guide):
- Local / Japanese Name (generated guide):
- Kana Pronunciation / Hepburn Romanization (Japanese destinations):
- English Name:
- Category:
- Summary:
- Historical / Cultural Background:
- Highlights:
- Photography Notes:
- Recommended Time:
- Best Time of Day:
- Address:
- Opening Hours:
- Last Entry:
- Closed:
- Admission / Ticket:
- Reservation:
- Phone:
- Website:
- Access:
- Nearest Station:
- Walking Time:
- Seasonal Notes:
- Weather Dependency:
- Special Rules / Etiquette:
- `[PHOTO]`
- `[LOCAL MAP / FLOOR PLAN]`

#### `[Sub-attraction / Building / Viewpoint / Facility]`

- Corresponding Photograph (required, even when nested):
- Summary:
- Hours:
- Ticket:
- Address:
- Phone:
- Website:
- Notes:

### `[Attraction 2]`

### `[Attraction 3]`

---

## Around Area

> **Internal eligibility rule:** Around Area contains nearby cities, towns, or separate scenic areas reachable from the main base, usually the hotel, with a feasible return on the same day. It is not another name for the primary destination. Normalize the inherited spelling `Around Aera` to `Around Area`. Verify outbound travel, return travel, realistic visiting time, last practical connections, and contingencies for every candidate. Move candidates without a feasible same-day return to a separately labeled overnight-extension section. Store qualification evidence in working research, never as eligibility labels or reasoning commentary in the finished brochure. Reader-facing nearby-area headings contain only the place name; do not append repeated round-trip qualifiers.

### `[Nearby City / Region 1]`

- Main Base / Hotel:
- Internal Excursion Type (research only): **Same-day return**
- Why Visit:
- Estimated Difficulty: Easy / Moderate / Demanding / Unverified
- Outbound: operator, service, departure / arrival station, fare, transfers, visit date, source
- Outbound station-to-attraction / local transit:
- Arrival + realistic time on site:
- Return: operator, route, departure and arrival at main base, last-practical departure
- Return contingency / backup:
- Internal Qualification (research only): VERIFIED / UNVERIFIED / EXCLUDED
- Sources and last checked date:

#### `[Attraction 1]`

- Summary:
- Address:
- Opening Hours:
- Closed Days:
- Admission:
- Access:
- Website:
- Phone:
- Photo Notes:
- `[CORRESPONDING ATTRACTION PHOTO]`

#### `[Attraction 2]`

### `[Nearby City / Region 2]`

### `[Nearby City / Region 3]`

---

## Tours

### `[Tour / Themed Route / Seasonal Event 1]`

> Describe a coherent theme and concrete visitor experiences: what participants do, see, make, ride, taste, or learn. Avoid presenting a simple list of attractions as a tour. Every separately listed venue requires its corresponding photograph.

- Experience / What to do, see or learn:
- Provider / Self-guided:
- Participation / Accessibility:
- Weather Alternative:
- Tour Theme:
- Recommended Season:
- Duration:
- Start:
- End:
- Transportation:
- Ticket / Pass:
- Reservation:
- Route:
  1. `[Stop 1]`
  2. `[Stop 2]`
  3. `[Stop 3]`
- Notes:

#### `[Stop / Sub-section 1]`

#### `[Stop / Sub-section 2]`

### `[Tour / Theme Park / Seasonal Route 2]`

---

# Delicacy & Shopping

## Restaurant & Café & Bar

### `[Restaurant / Café / Bar 1]`

- Chinese Name (generated guide):
- Local / Japanese Name (generated guide):
- Kana Pronunciation / Hepburn Romanization (Japanese destinations):
- English Name:
- Category:
- Specialty:
- Summary:
- Recommended Dishes:
- Photograph Subject / Source / License:
- Branch:
- Address:
- Phone:
- Opening Hours:
- Last Order:
- Closed:
- Published Menu Prices (if sourced; no estimated budget):
- Reservation:
- Card:
- Cashless:
- Parking:
- Access:
- Nearest Station:
- Walking Time:
- Website:
- Notes:
- `[FOOD / INTERIOR IMAGE]`

### `[Restaurant / Café / Bar 2]`

---

## Supermarket & Store & Market

### `[Store / Mall / Market / Shopping Street 1]`

- Category:
- Summary:
- Address:
- Opening Hours:
- Closed:
- Access:
- Nearest Station:
- Main Brands / Products:
- Food Floor:
- Tax Free:
- Website:
- Notes:
- `[CORRESPONDING VENUE PHOTO]`
- Photograph Source / License:

### `[Store / Mall / Market / Shopping Street 2]`

---

# Recommends & Tips

## Tourist Travel Pass & Ticket

### Tourist Center

#### `[Tourist Information Center 1]`

- Name:
- Address:
- Area:
- Phone:
- FAX:
- Opening Hours:
- Closed:
- Services:
- Luggage Storage / Delivery:
- Tickets Sold:
- Language Support:
- Notes:

#### `[Tourist Information Center 2]`

---

### Tickets & Prices

> Cover destination transport passes, attraction passes, bundled admission, combination offers, and discounts. Give sourced prices, coverage, validity, exclusions, purchase methods, and reservation rules. Do not create a trip budget or an estimated spending total.

#### IC Cards

##### `[IC Card 1]`

- Coverage:
- Price / Deposit:
- Purchase:
- Recharge:
- Mobile Support:
- Refund:
- Notes:

##### `[IC Card 2]`

---

#### Travel Passes

##### `[Pass / Ticket 1]`

- Description:
- Fare / Price:
- Child Fare:
- Validity:
- Eligible Transportation:
- Excluded Transportation:
- Sales Location:
- Purchase Method:
- Activation:
- Discount Facilities:
- Reservation:
- Website:
- Notes:

| Item | Detail |
|---|---|
| Price |  |
| Validity |  |
| Eligible Routes |  |
| Sales Locations |  |
| How to Use |  |
| Excluded Routes |  |
| Discounts |  |

##### `[Pass / Ticket 2]`

##### `[Pass / Ticket 3]`

---

## Practical Information

### Currency

- Currency:
- Symbol:
- Cash Usage:
- Credit Card:
- IC / QR Payment:
- ATM:
- Currency Exchange:
- Tipping:
- Notes:

### Embassy

- Embassy / Consulate:
- Address:
- Phone:
- Emergency Phone:
- Website:
- Office Hours:
- Jurisdiction:

---

## Important Numbers

| Service | Number | Notes |
|---|---:|---|
| Police |  |  |
| Fire / Ambulance |  |  |
| Tourist Hotline |  |  |
| Embassy / Consulate Emergency |  |  |
| Lost & Found |  |  |
| Railway / Airport Support |  |  |
| Hotel |  |  |

---

## Useful links

### Official

- Destination Official Tourism:
- City Government:
- Prefecture / Region:
- Museum / Cultural Portal:
- Event Calendar:
- Weather:
- Disaster Prevention:

### Transportation

- JR:
- Metro:
- Private Railway:
- Bus:
- Airport:
- Ferry:
- IC Card:
- Route Planner:
- Timetable:

---

# Appendix / Working Notes (INTERNAL QA DOCUMENT ONLY; never insert in published body)

## Booking & Reservation Checklist

- [ ] Flight
- [ ] Airport Transfer
- [ ] Hotel
- [ ] Major Attraction Tickets
- [ ] Museums / Timed Entry
- [ ] Restaurants
- [ ] Theme Park / Tour
- [ ] Rail Pass / Transit Pass
- [ ] Luggage Delivery / Storage
- [ ] Travel Insurance

## Visual Asset Checklist

- [ ] Cover
- [ ] Airport terminal map
- [ ] Airport / station platform map
- [ ] At least one photograph for every listed hotel
- [ ] Hotel location map
- [ ] City / administrative map
- [ ] Area maps A–J
- [ ] Additional maps K–P when needed
- [ ] At least one photograph for every attraction and nested facility
- [ ] Museum photos
- [ ] At least one photograph for every restaurant, cafe, and bar
- [ ] At least one photograph for every shopping venue, store, and market
- [ ] Ticket / pass diagrams
- [ ] Timetable screenshots
- [ ] Schedule overview table

## Final QA Checklist

- [ ] Arrival date / time correct
- [ ] Departure date / time correct
- [ ] All times marked as local time where needed
- [ ] Airport terminal correct
- [ ] Transfer timetable verified
- [ ] Hotel address / phone / access verified
- [ ] Every map matches its area
- [ ] Schedule matches opening days / opening hours
- [ ] Attraction ticket prices verified
- [ ] Restaurant closed days verified
- [ ] Transit passes still valid
- [ ] Emergency numbers current
- [ ] Official links current
- [ ] Japanese names included for critical destinations
- [ ] Nearest station / exit included
- [ ] Weather-dependent attractions flagged
- [ ] Reservation-required items flagged
- [ ] Every attraction, nested facility, shopping venue, dining venue, and hotel has a corresponding embedded photograph
- [ ] Photographs, captions, and associated entries have clean pagination
- [ ] No internal reasoning, qualification labels, or blank template fields appear in the finished brochure
- [ ] Tickets & Prices contains passes and combination offers, without an estimated budget
- [ ] Tours describe themes and actual visitor experiences
- [ ] English filenames preserve any number of separate date segments
- [ ] All visual assets inserted
- [ ] TOC updated
- [ ] Page numbers / footer updated

---

# Structural Coverage Audit

The following inherited modules are the union of the three reference brochures and are all retained in this skeleton:

- `Arrival & Departure`
  - Arrival / Departure
  - Flight
  - Railway
  - Airport Bus
- `Accommodation`
- `Brief Sketch`
  - History
  - Geography
  - Administrative Region
  - Climate
  - Population
  - Religion
  - Politics
  - Economy
  - Education
  - Culture
    - Travel
    - Language & Dialect
    - Literature
    - Literature & Art
    - Localism
    - Art
    - Art & Craft
    - Architecture
    - Museum
    - Events
    - Events & Festivals
    - Delicacy
    - Diet & Cuisine
    - Media
    - Sports
    - Subculture
  - Transportation
    - Public Transportation
    - Highway
    - Roads
    - Railways
    - Railways & Metro
    - Metro
    - Bus
    - Bus & Auto
    - Ports
    - Ferry
    - Airports
    - International Exchange
- `Attractions & Schedule`
  - Attractions
  - Map A–P extensible regional maps
  - Schedule
- `Sightseeing & Adventure`
  - Primary City
  - Nested attraction / facility
  - Around Area
  - Tours
- `Delicacy & Shopping`
  - Restaurant & Café & Bar
  - Supermarket & Store & Market
- `Recommends & Tips`
  - Tourist Travel Pass & Ticket
    - Tourist Center
    - Tickets & Prices
    - IC Cards
    - Discount / Unlimited Ride Passes
  - Practical Information
    - Currency
    - Embassy
  - Important Numbers
  - Useful links
    - Official
    - Transportation

