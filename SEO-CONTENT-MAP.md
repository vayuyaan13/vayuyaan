# Search-intent and content ownership map

Last reviewed: 28 December 2026

## Scope and data limitation

This plan is for the **GitHub Pages repository** `vayuyaan13/vayuyaan` only.

The performance figures below came from the connected Google Search Console property for `https://vayuyaan.com/`, covering the available 30-day reporting window through 10 November 2026. They describe the main Vayuyaan website, **not** the GitHub Pages hostname. Do not present them as GitHub rankings or traffic.

No files, settings, content, redirects, metadata, sitemap or Search Console configuration on the main `vayuyaan.com` website are part of this plan.

## Search signals that guide the GitHub content

| Main-site page | Clicks | Impressions | CTR | GitHub content role |
|---|---:|---:|---:|---|
| Arduino Uno R3 complete guide | 53 | 67,353 | 0.08% | Practical supporting tutorials; do not reproduce the broad board introduction |
| What is LDR sensor | 34 | 31,059 | 0.11% | Link to it for fundamentals; keep circuit, calibration and project instructions here |
| IR sensor working | 5 | 13,812 | 0.04% | Main site owns broad definition and working intent; GitHub owns projects and calibration |
| IR sensor working principle and applications | 5 | 5,111 | 0.10% | Use as the broad IR reference; avoid another generic IR explainer here |
| IR sensor complete guide | 5 | 4,169 | 0.12% | GitHub content should focus on module testing and specific builds |
| Ultrasonic sensor quick-start guide | 9 | 7,272 | 0.12% | Link to it for broad range/overview; GitHub owns HC-SR04 pinout, wiring, code and diagnostics |
| Ultrasonic sensor in robotics | 14 | 3,680 | 0.38% | Use for broader robotics context; GitHub owns implementation details |
| Smart dustbin project | 27 | 5,621 | 0.48% | Link as a next project; do not create a duplicate smart-dustbin article in this repository |
| ESP32 development board guide | 22 | 7,518 | 0.29% | Link to main-site introduction; keep GitHub examples task-specific |
| Line follower robot | 4 | 2,030 | 0.20% | Link to the main project; GitHub owns IR calibration and subsystem guidance |

CTR is clicks divided by impressions. These rounded figures are a planning signal, not a guarantee of ranking opportunity.

## Content ownership rules

### LDR

- Main Vayuyaan article: broad meaning, full form, applications and working principle.
- GitHub `ldr-sensor-working-principle/`: voltage-divider circuit, resistor selection, Arduino analog readings and calibration.
- GitHub `arduino-ldr-automatic-street-light/`: complete practical project.
- GitHub `ldr-vs-photodiode/`: component-selection comparison.

Do not create another generic “What is LDR?” page in this repository.

### Infrared (IR)

- Main Vayuyaan articles: broad IR definition, working principle, types, range and applications.
- GitHub `ir-sensor-projects-arduino/`: practical beginner projects.
- GitHub `arduino-line-follower-ir-sensor-calibration/`: sensor readings, thresholds and line-tracking calibration.
- GitHub `ir-sensor-vs-ultrasonic-sensor/`: selection comparison between reflective IR modules and ultrasonic distance sensors.

Do not create another general IR working-principle page. Keep the difference between reflective obstacle/line modules and other IR sensor types explicit.

### Ultrasonic / HC-SR04

- Main Vayuyaan articles: broad ultrasonic sensor overview, range and robotics applications.
- GitHub `hc-sr04-ultrasonic-sensor-guide/`: pinout, Arduino wiring, distance formula, code and troubleshooting.
- GitHub `ir-sensor-vs-ultrasonic-sensor/`: compare sensing methods and project suitability.
- Link to the main-site smart-dustbin project as a practical next step; do not duplicate it here.

### Arduino and ESP32

- Main Vayuyaan articles remain the broad beginner entry points.
- GitHub pages should add implementation detail, focused code, wiring checks, calibration or a distinct project.
- Avoid publishing near-identical introductions that target the same broad queries.

## Internal-linking rules for this repository

1. Every practical guide should link back to its relevant GitHub hub.
2. Comparison pages should link to the detailed implementation guides for both sensor types.
3. Project pages should link to the calibration or wiring guide needed to complete the project.
4. Link to main-site articles when they provide a genuinely broader introduction or a distinct project.
5. Use descriptive anchor text that explains the destination; do not repeat exact-match keywords unnaturally.
6. Keep canonical URLs on the GitHub Pages hostname for GitHub-hosted pages. Do not canonicalise GitHub pages to the main website.
7. Do not add GitHub URLs to the main website sitemap or modify the main website to link back.

## Measurement and review

Before making claims about GitHub organic performance, add and verify the exact GitHub Pages URL-prefix property in Google Search Console. The existing Windsor.ai connection used for this audit reports the main `vayuyaan.com` property and is not evidence of GitHub Pages performance.

Review this map when new GitHub pages are proposed or when query ownership materially changes. Do not create a new article solely to target a keyword already served by a relevant page.


## GitHub Pages Search Console baseline (13 November 2026)

Source: Google Search Console exports for the exact property `https://vayuyaan13.github.io/vayuyaan/`, Search type Web, Last 28 days (19 October–10 November 2026). These figures are GitHub Pages data, not the main `vayuyaan.com` property.

### Property-level snapshot

- Clicks: 6
- Impressions: 311
- CTR: 1.93%
- Indexed pages shown in the coverage chart: 11
- Not-indexed pages shown in the coverage chart: 1
- Reported issue: Crawled – currently not indexed (1 URL; the export summary does not identify the URL).

### Page-level performance

| GitHub Pages URL | Clicks | Impressions | CTR | Average position |
|---|---:|---:|---:|---:|
| `arduino-line-follower-ir-sensor-calibration/` | 3 | 76 | 3.95% | 8.20 |
| `arduino-ldr-automatic-street-light/` | 1 | 43 | 2.33% | 12.35 |
| `esp32/` | 1 | 13 | 7.69% | 14.08 |
| Homepage | 1 | 5 | 20.00% | 10.00 |
| `ir-sensor-vs-ultrasonic-sensor/` | 0 | 69 | 0.00% | 7.90 |
| `what-is-esp32/` | 0 | 41 | 0.00% | 32.85 |
| `arduino/` | 0 | 26 | 0.00% | 11.35 |
| `hc-sr04-ultrasonic-sensor-guide/` | 0 | 26 | 0.00% | 13.62 |
| `robotics/` | 0 | 11 | 0.00% | 15.55 |
| `write-for-us/` | 0 | 10 | 0.00% | 26.40 |
| `sensors/` | 0 | 8 | 0.00% | 36.25 |

### Query observations

The exported query table contains only 19 rows and should not be treated as a complete list of queries. Visible queries include `what is esp32` (9 impressions; average position 40.22), `esp32 explained` (8; 79.12), and `ir sensor calibration` (1 click from 1 impression; position 11). Small query counts are directional signals only.

### Actions and interpretation

1. Preserve the IR calibration article's practical content; it currently contributes half of the property's reported clicks.
2. Refine the IR-vs-ultrasonic search snippet because it has 69 impressions at average position 7.90 but no clicks. The title and description were adjusted on the working branch for review; do not assume the change improves CTR until new data is available.
3. Keep the LDR project focused on the working circuit, threshold calibration and troubleshooting. Its current title and description already describe that intent; avoid unnecessary rewriting.
4. Keep the HC-SR04 guide focused on pinout, wiring, distance calculation and troubleshooting. Its metadata already matches the page's practical intent; wait for more impressions before changing its title.
5. The `/esp32/` path received 13 impressions and 1 click. It is an intentional legacy redirect to `/what-is-esp32/`; do not create a second article or optimize the redirect as a standalone landing page.
6. The coverage export reports one crawled-but-not-indexed URL but does not expose its address. Identify it in the detailed Search Console issue report before changing or removing anything.
7. These totals are based on a short, low-volume baseline. Compare future 28-day periods using the same property and date range, and assess page/query changes over enough impressions to avoid reacting to noise.

## GitHub Pages indexing coverage update (14 November 2026)

Source: Google Search Console Coverage drilldown for the exact GitHub Pages property `https://vayuyaan13.github.io/vayuyaan/`, issue `Crawled - currently not indexed`.

- The single remaining URL in this issue is `https://vayuyaan13.github.io/vayuyaan/sitemap.xml`.
- Google last crawled that sitemap URL on 25 October 2026.
- This is a sitemap discovery file, not an article or search landing page. Its absence from Google's search index is not, by itself, an indexing defect.
- Keep the sitemap available at the URL declared in `robots.txt`; do not request indexing for the sitemap or remove it to clear the report.
- The repository sitemap contains 14 indexable page URLs. The two intentional legacy redirect pages remain `noindex,follow` and are excluded.
- No article URL was identified as the remaining affected page in this drilldown. Recheck individual article URLs through Search Console URL Inspection if a page-specific indexing concern appears.

## Performance export reviewed (14 November 2026)

The uploaded Search Console workbook is for the exact GitHub Pages property `https://vayuyaan13.github.io/vayuyaan/`, Search type Web, Last 28 days. Its daily chart runs from 19 October through 11 November 2026.

- Property totals remain 6 clicks, 311 impressions and 1.93% CTR.
- The highest-impression page with no clicks is `ir-sensor-vs-ultrasonic-sensor/`: 69 impressions, average position 7.90.
- The comparison page's title and description were changed in PR #5, merged on 13 November. The workbook's latest chart date is 11 November, so this export predates that change and cannot measure its effect. Do not rewrite the snippet again based on this report; collect a fresh post-change period first.
- `arduino-line-follower-ir-sensor-calibration/` remains the strongest page: 3 clicks, 76 impressions, 3.95% CTR and average position 8.20. Preserve its practical content.
- `arduino-ldr-automatic-street-light/`: 1 click, 43 impressions, average position 12.35. Keep its existing circuit, threshold-calibration and troubleshooting focus.
- `what-is-esp32/`: 0 clicks, 41 impressions, average position 32.85. Visible queries include `what is esp32` (9 impressions, average position 40.22) and `esp32 explained` (8 impressions, average position 79.12). These low counts and weak positions do not justify a broad rewrite yet.
- `hc-sr04-ultrasonic-sensor-guide/`: 0 clicks, 26 impressions, average position 13.62. Keep its focused pinout, wiring, distance formula, code and troubleshooting coverage; gather more data before changing its snippet.
- The query export contains only 19 visible rows. Treat query observations as incomplete and directional, not as a full query inventory.

### Changes made from this review

- Added a direct contextual path from the Arduino hub to the GitHub-hosted HC-SR04 implementation guide, instead of relying only on the broad main-site overview.
- Added relevant links from the Arduino and robotics learning paths to the IR-vs-ultrasonic comparison.
- Added the sensor comparison as a related resource on the IR calibration guide.
- No new article was created because the existing pages already cover the identified intents. No page was rewritten merely to increase word count.


## HC-SR04 diagnostic guide addition (17 November 2026)

New proposed GitHub Pages URL: `hc-sr04-wrong-readings-arduino/`.

- Search intent: troubleshoot inaccurate, unstable, zero or missing HC-SR04 distance readings in an Arduino setup.
- Ownership boundary: the existing `hc-sr04-ultrasonic-sensor-guide/` remains the primary guide for module pinout, wiring, operating range, distance formula and first example sketch. The new page is a diagnostic companion focused on a repeatable test workflow, raw echo timing, timeout interpretation, target/reflection conditions, measurement logs and handling invalid readings in projects.
- Main-site context link: one early contextual link to the main Vayuyaan ultrasonic sensor quick-start guide, because it covers broader distance-sensing background. It is not presented as a ranking guarantee or forced exact-match link.
- Internal links: to the Arduino hub, the HC-SR04 implementation guide, the IR-vs-ultrasonic comparison and the Robotics hub. The Arduino hub links to the new diagnostic page from the existing HC-SR04 learning path.
- Technical references: Arduino `pulseIn()` reference, HC-SR04 datasheet and SunFounder ultrasonic guide.
- Canonical remains the GitHub Pages URL. The page is included in the GitHub Pages sitemap.
- This is a focused companion, not another generic ultrasonic sensor explainer. Review query overlap and post-publication Search Console data before proposing additional HC-SR04 articles.


### Visual assets added (17 November 2026)

The HC-SR04 diagnostics article includes three original, repository-hosted SVG diagrams:
- Controlled diagnostic bench setup showing the Arduino, HC-SR04, signal lines and flat target.
- Trigger/ECHO timing diagram explaining pulse width and timeout behaviour.
- Target-angle comparison showing why a flat, perpendicular target is a better first test.

Each image has descriptive alt text and a caption explaining its instructional purpose. These are explanatory diagrams, not photographs or claims of measured test results.


## IR vs ultrasonic comparison split (18 November 2026)

The repository now has two separate comparison pages. Keep their search intent distinct:

- `ir-sensor-vs-ultrasonic-sensor/` is the broad sensor-selection guide. It owns the general explanation of reflective IR versus ultrasonic sensing, feature comparison, common Arduino setup and general project suitability.
- `ir-vs-ultrasonic-obstacle-detection/` is specifically for obstacle detection on a mobile robot. It focuses on target material and geometry, ambient light, false triggers, missed echoes, field testing, repeatability and stopping distance. It should link to the broad comparison for general sensor fundamentals rather than repeat that guide's full treatment.
- Arduino and Robotics hubs should link to both pages with distinct anchors that describe the different tasks. The Sensors hub already lists both as separate resources.
- Keep the two canonical URLs. Do not merge, redirect or canonicalise one to the other solely because they share sensor terminology.
- Social preview metadata is maintained per page. Dedicated 1200 × 630 SVG artwork is now assigned to the homepage, Robotics hub and obstacle-detection article. SVG support varies across social crawlers; use PNG or JPEG for channels that do not render SVG previews.
- This content plan and its changes apply only to this GitHub Pages repository. The main `vayuyaan.com` site and its WordPress content are outside scope.


## Social preview assets

Dedicated 1200 × 630 social preview artwork is maintained for the homepage (`assets/homepage-social.svg`), Robotics hub (`assets/robotics-social.svg`) and IR-vs-ultrasonic obstacle-detection article (`assets/obstacle-detection-social.svg`). The corresponding Open Graph and X/Twitter metadata uses these page-specific assets. The homepage uses `summary_large_image` so the preview is not reduced to a small logo card.


## Ten-article content quality and overlap audit (19 November 2026)

Scope: the ten existing article pages in this repository only. The review checked each page's stated search intent, headings, practical depth, examples, safety notes, internal links and overlap with its closest companion page. This is an editorial review of the repository content, not a claim that every component specification or live search result has been independently laboratory-tested.

| Page | Intended role retained | Audit decision |
|---|---|---|
| `arduino-line-follower-ir-sensor-calibration/` | Sensor readings, thresholds and line-tracking calibration | Keep focused on calibration; the IR projects page should link here rather than repeat the full calibration workflow. |
| `arduino-ldr-automatic-street-light/` | Complete low-voltage LDR street-light model, wiring, code and threshold test | Keep as the project build; the LDR circuit guide remains the deeper component and voltage-divider reference. |
| `hc-sr04-ultrasonic-sensor-guide/` | HC-SR04 pinout, wiring, formula, starter code and quick troubleshooting | Keep the concise troubleshooting table and link to the diagnostic companion for the full test sequence. |
| `hc-sr04-wrong-readings-arduino/` | Diagnose zero, unstable and inaccurate readings using controlled tests and logs | Keep as a separate troubleshooting intent; do not merge with the setup guide. |
| `ir-sensor-projects-arduino/` | Five practical reflective-IR project ideas and build approaches | Keep line-following coverage introductory and direct readers to the dedicated calibration guide. |
| `ir-sensor-vs-ultrasonic-sensor/` | Broad sensor-selection comparison and Arduino setup | Reduced duplicated robot-specific obstacle-testing advice and linked to the dedicated obstacle-detection article. |
| `ir-vs-ultrasonic-obstacle-detection/` | Robot-specific obstacle detection, target behaviour, repeatable tests and stopping distance | Retain as the detailed mobile-robot decision and testing guide. |
| `ldr-sensor-working-principle/` | LDR resistance, voltage-divider design, Arduino readings and calibration | Keep as the technical circuit guide; the street-light article remains the applied project. |
| `ldr-vs-photodiode/` | Component-selection comparison | Keep the comparison focused on response, circuit requirements and use cases; link to the LDR circuit guide for implementation. |
| `what-is-esp32/` | General ESP32 family and development-board introduction | Corrected a misleading setup-link anchor, removed a repeated CTA sentence and changed the social card to large-image format. |

The `/esp32/` URL is an intentional legacy redirect to `/what-is-esp32/`, marked `noindex,follow`; it is not a second article and was not changed.

No broad rewrites, new articles, canonical changes, redirects or Search Console actions were made. Keep the ten pages' existing ownership boundaries and review new performance data before making further title or content changes.

## NodeMCU ESP8266 CP2102 troubleshooting guide (27 December 2026)

New GitHub Pages URL: `nodemcu-esp8266-cp2102-upload-troubleshooting/`.

- Search intent: diagnose USB detection, missing COM ports and Arduino IDE upload failures on NodeMCU ESP8266 boards.
- Content boundary: this is a diagnostic guide, not a second general NodeMCU setup tutorial. The WordPress.com article covers initial CP2102 driver installation, Arduino IDE setup and a first test. This GitHub page covers fault isolation after setup: data cable, CP210x versus CH340 bridge identification, Windows Device Manager, COM port selection, upload errors, serial output and power safety.
- Main-site boundary: the Vayuyaan product page remains the commercial destination for the NodeMCU ESP8266 CP2102 board. The GitHub guide links to it only where relevant. No file, setting, content, metadata, link, sitemap, redirect or Search Console configuration on `vayuyaan.com` was changed.
- Canonical: `https://vayuyaan13.github.io/vayuyaan/nodemcu-esp8266-cp2102-upload-troubleshooting/`.
- The page is linked from the GitHub Pages homepage and included in the GitHub Pages sitemap.
- One original SVG diagnostic flow diagram was added to explain the order of checks.
- The guide does not claim that the code or board was physically tested. It advises readers to identify the actual USB bridge chip because some NodeMCU-style boards use CH340/CH341 rather than CP2102.
- Technical references include Silicon Labs CP210x drivers, WCH CH341SER drivers and the ESP8266 Arduino Core documentation.

### Canonical and sitemap validation (27 December 2026)

- Confirmed the new page's canonical points to its own GitHub Pages URL.
- Confirmed the new canonical URL is present in the sitemap.
- Checked all 17 sitemap URLs against repository paths: no missing target files and no duplicate sitemap entries were found.
- Confirmed `robots.txt` still allows crawling and declares the GitHub Pages sitemap.
- The legacy `/esp32/` URL remains a `noindex,follow` redirect to `/what-is-esp32/`; it is intentionally excluded from the sitemap and was not changed.
- These checks apply only to the GitHub Pages repository. The main `vayuyaan.com` website was not accessed for editing and remains outside this change.



## Arduino Uno R3 power supply guide (28 December 2026)

New GitHub Pages URL: `arduino-uno-r3-power-supply-guide/`.

- Search intent: choose a safe power source for Arduino Uno R3 and understand USB, VIN, barrel jack, 5V input and current requirements.
- Content boundary: a practical power-management guide. It does not repeat the broad Arduino Uno introduction or the separate sensor-interfacing guide.
- Main-site contextual link: one early link to the existing Arduino Uno R3 beginner guide, which owns the broad board overview and pin fundamentals. The GitHub page adds practical power-source selection and safety detail.
- Cross-platform references: the existing WordPress and Webflow Uno pinout articles, the Weebly beginner guide, and related GitHub sensor-interfacing and breadboard guides.
- Original visuals: one featured power-source illustration and four in-article diagrams covering input paths, VIN range, external-load wiring and a pre-power checklist. Each SVG includes a title and description; each HTML image has descriptive alt text, a title, dimensions and a caption.
- Canonical remains the GitHub Pages URL. The page is included in the GitHub Pages sitemap and linked from the Arduino learning hub.
- Publication date is 28 December 2026. The requested 2 October 2026 backdate was not used because the article did not exist then.
- Technical voltage and current specifications are linked to Arduino's official Uno Rev3 documentation. No changes were made to the main `vayuyaan.com` website.

- Raster social preview: generated a dedicated 1200 × 630 JPEG from the original featured SVG; Open Graph and Twitter metadata point to this JPEG. The file stores Vayuyaan authorship and a descriptive image note.


## A4988 stepper driver and bipolar motor control (28 December 2026)

- GitHub owns the focused implementation guide at `a4988-stepper-motor-driver-arduino-guide/`: Arduino STEP/DIR wiring, bipolar coil identification, current-limit calculation, microstepping, AccelStepper example code and troubleshooting.
- This topic is distinct from `28byj48-stepper-motor-tuning/`. The A4988 is used with bipolar two-phase stepper motors; the 28BYJ-48 and ULN2003 arrangement is a different motor and driver setup.
- Contextual destination links were selected from the supplied cleaned workbook: the A4988 driver product page and the Arduino Uno R3 beginner guide. The main website was not opened or edited.
- Supporting cross-platform references: Webflow Arduino Uno pinout guide, DEV Community L298N driver overview, and WordPress H-bridge and 28BYJ-48 guides. These offer adjacent context rather than duplicate A4988 instructions.
- Five original SVG visuals: one 1200×630 featured illustration and four 1200×675 in-article diagrams. A dedicated workflow generates a 1200×630 JPEG social preview with embedded description and creator metadata.
- The page is included in the Arduino and motor-driver learning hubs and sitemap. Publication date is 28 December 2026; no backdating was applied.


## 16×2 I2C LCD with Arduino Uno (28 December 2026)

- New GitHub Pages URL: `arduino-16x2-i2c-lcd-wiring-code/`.
- Search intent: connect a 16×2 character LCD through a PCF8574 I2C backpack, identify the module address, install a compatible library, print text and troubleshoot common display symptoms.
- Content boundary: focused I2C character-display implementation. It does not repeat the MAX7219 LED matrix guide or the broad Arduino Uno board introduction.
- Main-site contextual links selected from the supplied cleaned workbook: the 16×2 LCD display with I2C serial adapter product page and the I2C adapter module product page. A contextual Arduino Uno R3 beginner guide link supports the pin-reference section. The main website was not opened or edited.
- Supporting cross-platform references: WordPress Uno R3 pinout guide, Webflow Arduino digital/analog pinout article and Weebly Arduino Uno beginner guide. These explain the Uno pin labels and board basics rather than duplicating the I2C LCD implementation.
- Five original SVG visuals: one 1200×630 featured illustration and four 1200×675 in-article diagrams for wiring, I2C address scan output, code workflow and troubleshooting. Each SVG has a title and description; each HTML image has descriptive alt text, title, dimensions and caption.
- SEO metadata: canonical, meta description, excerpt, Open Graph, Twitter Card, BlogPosting/TechArticle and BreadcrumbList structured data. The social preview workflow generates a 1200×630 JPEG and embeds creator/description metadata.
- The page is linked from the Arduino learning hub and included in the GitHub Pages sitemap. Publication date is 28 December 2026; no backdating was applied.
- Technical references include Arduino's LCD documentation and the LiquidCrystal_PCF8574 library documentation and example. The article distinguishes parallel LCD wiring from PCF8574 I2C backpack support and tells readers to scan the actual address rather than assume a default.


## Breadboard wiring mistakes and testing guide (28 December 2026)

- New GitHub Pages URL: `breadboard-wiring-mistakes-and-testing/`.
- Search intent: diagnose breadboard wiring errors, split power rails, misplaced component leads, short circuits and continuity problems in beginner Arduino circuits.
- Content boundary: troubleshooting companion to `how-breadboard-works-internal-connections-explained/`. The existing page explains the internal contact layout; this new page focuses on finding and fixing faults using a repeatable, power-off inspection and multimeter workflow.
- Main-site contextual link: early link to the existing Vayuyaan article `https://vayuyaan.com/blog/what-is-bread-board/` for the broad breadboard introduction. This URL came from the user's cleaned link workbook. The main website was not opened or edited.
- Cross-platform links selected from the cleaned workbook: WordPress Uno R3 pinout guide, Webflow Arduino pin guide, Wix Arduino Uno project examples, Weebly Arduino beginner guide and Medium LDR circuit guide. Each supports a distinct part of the circuit-learning path; links are contextual rather than placed as a bulk directory.
- Internal links: existing breadboard fundamentals page, Arduino Uno sensor interfacing guide, Arduino power-supply guide and Arduino learning hub. The Arduino hub now links to this troubleshooting companion.
- Five original repository-hosted SVG illustrations: one 1200×630 featured image and four 1200×675 diagrams covering terminal groups, power rails, a simple LED circuit and multimeter continuity testing. SVG title/description metadata and HTML alt/title/dimensions/captions are included.
- SEO metadata: canonical, meta description, excerpt, keywords, Open Graph, Twitter Card and TechArticle structured data. Publication date is 28 December 2026; the requested 8 September 2026 backdate was not applied because the page was created on 28 December.
- The new canonical URL is included in the GitHub Pages sitemap. No edits were made to the main website.


## DHT11 and humidity sensing

Planning signal from the connected Windsor.ai Search Console property for `https://vayuyaan.com/`, last 28 days retrieved 28 December 2026:

| Query | Clicks | Impressions | CTR | Average position |
|---|---:|---:|---:|---:|
| humidity sensor | 1 | 423 | 0.24% | 19.64 |
| temp and humidity sensor | 0 | 112 | 0% | 25.67 |
| temperature and humidity sensor | 0 | 269 | 0% | 47.74 |

These figures belong to the main-site Search Console property, not GitHub Pages. The matching main-site landing page in the report was the DHT11 temperature and humidity sensor product URL. The GitHub page `dht11-humidity-sensor-arduino-wiring-code/` adds a distinct implementation tutorial: module and bare-package wiring, pull-up resistor guidance, library setup, a tested reading pattern, sampling interval and troubleshooting. Do not publish another generic DHT11 introduction in this repository; link to this practical guide from the sensor hub and keep future additions focused on a distinct application.

The workbook also lists a Medium DHT11 overview and a WordPress Arduino weather-station troubleshooting article. They are used as optional supporting references, not as duplicate content. GA4 was not available as a connected Windsor.ai account during this planning pass, so no GA4 engagement figures are claimed.


## 0.96-inch I2C OLED with Arduino (21 August 2026)

- New GitHub Pages URL: `arduino-096-inch-oled-i2c-wiring-code/`.
- Search intent: connect a four-pin 0.96-inch I2C OLED to Arduino Uno, identify the I2C address, install an SSD1306-compatible library, display text and troubleshoot a blank or unstable screen.
- Topic boundary: practical monochrome OLED implementation. It is distinct from the existing 16×2 character LCD guide, which covers a PCF8574 character display rather than a pixel-addressable OLED panel.
- Search Console signal from the connected main-site property, last 28 days retrieved 28 December 2026: query `0.96 inch oled display` had 233 impressions, 0 clicks and average position 1.45; `oled display size` had 57 impressions, 1 click, 1.75% CTR and average position 1.72; `oled display dimensions` had 22 impressions, 1 click, 4.55% CTR and average position 1.64. The matching main-site OLED product landing page had 1,588 impressions, 3 clicks, 0.19% CTR and average position 3.39. These figures belong to the main-site Search Console property, not GitHub Pages.
- Main-site contextual destination selected from the cleaned workbook: the 0.96-inch OLED I2C display module product URL. The main website was not opened or modified.
- Supporting Web 2.0 reference: WordPress Arduino Uno R3 pinout guide for the A4/SDA and A5/SCL pin reference. No other cross-platform article was added because the workbook did not identify another sufficiently relevant OLED-specific resource.
- Original repository-hosted SVG visuals: one featured illustration, one I2C wiring diagram, and one resolution/address reference. Each SVG has title and description metadata; each HTML image has descriptive alt text, title, dimensions and a caption. A dedicated workflow generates a 1200 × 630 JPEG social preview.
- SEO metadata: canonical, meta description, excerpt, keywords, Open Graph, Twitter Card, BlogPosting and BreadcrumbList structured data. Visible and structured publication time set to 21 August 2026, 11:15 AM IST; actual Git commit and deployment occur on 28 December 2026.
- Technical references include the Adafruit monochrome OLED guide, Adafruit SSD1306 library, Arduino Wire reference, Arduino Uno R3 pinout and SSD1306 controller datasheet.
- The article is linked from the Arduino learning hub and included in the GitHub Pages sitemap. GA4 is not available as a connected Windsor.ai account, so no engagement figures are claimed.


## RC522 RFID reader troubleshooting with Arduino (19 August 2026)

- New GitHub Pages URL: `rc522-rfid-reader-troubleshooting-arduino/`.
- Search intent: troubleshoot an MFRC522/RC522 reader that powers up but does not detect compatible cards, returns an unexpected reader version, or reads tags intermittently. The guide focuses on diagnosis rather than repeating a broad RFID product overview.
- Topic distinction: the existing Wix RC522 article is a broader module and Arduino introduction; this GitHub page is a fault-finding workflow covering safe 3.3V interfacing, Uno SPI signal mapping, library communication checks, tag compatibility, UID-read diagnostics and security limitations. No copy or reuse of the Wix article was performed.
- Search Console planning signal from the connected main-site property `https://vayuyaan.com/`, last 28 days retrieved 28 December 2026: query `rfid sensor` had 393 impressions, 0 clicks and average position 18.78; `rfid sensor price` had 32 impressions, 0 clicks and average position 1.69; `rfid receiver and transmitter` had 22 impressions, 0 clicks and average position 4.23. The matching RC522 product page was the landing page. These are main-site metrics, not GitHub Pages performance.
- Main-site backlink destination selected from the cleaned URL workbook: `https://vayuyaan.com/shop/electronic-modules/rfid-sensor-module-rc522-for-secure-and-efficient-card-reading/`. The contextual anchor is `RC522 RFID reader module`, used once in the introduction. The main website was not opened or modified; destination status and link behavior were not independently verified.
- No other Web 2.0 link was added because the available RC522-related Wix material is a broader same-topic article and adding it would not materially improve this troubleshooting guide. An internal link points to the GitHub Arduino hub.
- Original repository-hosted visuals: one featured SVG source rendered into a 1200 × 630 JPEG for the article hero and social preview, one Uno-to-RC522 SPI wiring diagram SVG, and one troubleshooting flowchart SVG. Each SVG includes a title and description; each article image includes descriptive alt text, title, dimensions and a caption. Open Graph and Twitter metadata reference the generated JPEG.
- SEO implementation: unique title, meta description, excerpt, keywords, canonical, index/follow robots directive, Open Graph, Twitter Card, TechArticle and BreadcrumbList JSON-LD, H1/H2/H3 structure and responsive layout. Visible and structured publication time is set to 19 August 2026, 11:15 AM IST; actual Git commit and GitHub Pages deployment occur on 28 December 2026.
- Technical references: NXP MFRC522 datasheet, MFRC522 library pin-layout documentation and Miguel Balboa RFID library repository. The guide explicitly warns that the MFRC522 uses 3.3V-class signalling, that 5V Uno outputs need suitable level conversion unless the exact breakout provides it, and that UID-only/legacy Crypto1 use is not appropriate for secure access control.
- The article is linked from the GitHub Arduino hub and included in the GitHub Pages sitemap. Windsor.ai had only the Search Console account connected in this planning pass; GA4 engagement metrics were unavailable.


## LM2596 buck converter setup guide (28 December 2026)

- New GitHub URL: `lm2596-buck-converter-wiring-voltage-adjustment/`. This is a distinct power-electronics guide; no LM2596 tutorial existed in the repository or the cleaned workbook's Web2.0 article sheets.
- Search intent: identify input/output terminals, wire an adjustable LM2596 step-down module, set its output with a multimeter, perform a cautious load test and diagnose common faults.
- Main-site Search Console signal (last 28 days): the LM2596 product landing page recorded 258 impressions, 1 click, 0.39% CTR and average position 4.56. Query rows were sparse and included spelling variants, so this is only a supporting relevance signal. These are main-site metrics, not GitHub Pages performance.
- Workbook destination: `https://vayuyaan.com/shop/electronic-modules/lm2596-dc-dc-buck-converter-step-down-power-supply-module/`; one contextual product link appears in the introduction. A second main-site link to the Arduino Uno R3 beginner guide appears in the power-supply context section.
- Internal links: Arduino learning hub and the repository's Arduino Uno R3 power-supply guide. Homepage, Arduino hub, README and GitHub Pages sitemap list the article.
- No other Web2.0 backlink was added. The Wix XL6009 article is about a boost converter, not an LM2596 buck converter, and would be an inaccurate supporting destination.
- Technical source: Texas Instruments LM2596 datasheet. The IC's 3A rating is clearly distinguished from the practical continuous-current limit of an arbitrary breakout board.
- Two original SVG diagrams are included in the article. A page-specific 1200 × 630 JPEG social preview is generated by the repository's existing social-preview workflow.


## HC-SR501 PIR motion sensor guide (29 December 2026)

- Added GitHub guide: `pir-hc-sr501-arduino-wiring-code/`.
- Search intent: practical HC-SR501 PIR sensor pin identification, Arduino Uno wiring, digital output example, sensitivity/delay settings, warm-up behaviour and false-trigger troubleshooting.
- Main-site destination used contextually: the HC-SR501 PIR motion detector product page (`https://vayuyaan.com/shop/sensor/pir-sensor-hc-sr501-motion-detector-pyroelectric-infrared-module/`). The destination was taken from the user's cleaned link workbook; it was not opened or tested.
- Topic check: no matching PIR/HC-SR501 article was found in the current GitHub article tree or in the workbook's existing article listings. The workbook did list the PIR module product, providing a directly relevant destination.
- Internal discovery: added the guide to the GitHub Sensors collection and sitemap.
- No featured image was added because image generation was unavailable during this run. The article is published without an image rather than reusing an unrelated graphic.
- Publication-date handling: the requested 25 July 2026 date is shown as the article's editorial publication date in the byline and structured data. GitHub Pages does not provide a native scheduled/backdated publication timestamp; the actual repository commit is dated 29 December 2026.


## DS18B20 waterproof temperature probe guide (20 July 2026)

- New GitHub Pages URL: `ds18b20-arduino-waterproof-temperature-sensor/`.
- Search intent: connect a DS18B20 waterproof temperature probe to Arduino Uno, understand the 1-Wire bus and 4.7 kΩ pull-up resistor, install OneWire and DallasTemperature libraries, read temperatures and troubleshoot common errors.
- Topic selection: the current GitHub article tree and the cleaned workbook's existing Web2.0 article listings did not show a DS18B20 tutorial. The workbook does contain a directly relevant DS18B20 waterproof probe product URL.
- Main-site Search Console signal (last 30 days, connected Windsor.ai Search Console property): the DS18B20 product landing page recorded 13 impressions, 0 clicks, 0% CTR and average position 64.15. No matching DS18B20 query rows were returned. This is a small relevance signal, not evidence of meaningful query volume or established demand.
- Contextual main-site link: `DS18B20 waterproof temperature sensor probe` → `https://vayuyaan.com/shop/wires-cables/ds18b20-temperature-sensor-waterproof-temperature-probe-1m/`. The URL came from the cleaned workbook; the main website was not opened, checked or modified.
- Internal GitHub link: the article links to the existing BMP280 Arduino guide as a distinct pressure-and-temperature sensor comparison. No other Web2.0 article was linked because the workbook did not identify a genuinely relevant DS18B20 supporting article.
- Original visuals: one featured SVG illustration and one DS18B20-to-Arduino wiring diagram SVG. The repository social-preview workflow was extended to render a unique 1200 × 630 JPEG preview from the featured SVG. Images include descriptive alt text, title and captions.
- SEO implementation: unique SEO title, meta description, excerpt, keywords, canonical URL, index/follow robots directive, Open Graph and Twitter Card metadata, TechArticle JSON-LD, H1/H2/H3 structure, responsive styling, sensor-hub card and sitemap entry.
- Visible byline and structured `datePublished` are set to 20 July 2026, 11:15 AM IST as requested. GitHub does not provide a native backdated publication timestamp through the normal Pages workflow; repository commits and deployment are dated 29 December 2026.
- Technical references: Analog Devices/Maxim DS18B20 datasheet, Arduino 1-Wire documentation, Paul Stoffregen OneWire library and Miles Burton DallasTemperature library. The article distinguishes chip specifications from the performance and sealing rating of a particular probe assembly. No physical testing is claimed.
- Windsor.ai: Search Console was available; GA4 engagement data was not retrieved for this run.


## Full internal-link and site-integrity review (29 December 2026)

Scope: all 46 HTML files in this GitHub Pages repository. The main `vayuyaan.com` website was not opened, crawled, audited or changed.

### Contextual internal links added or improved

- Arduino learning hub → DC water-pump wiring and control guide.
- Automatic plant-watering project ↔ DC water-pump wiring and control guide; pump guide also links to the 5V relay safety guide.
- Arduino Uno analog/digital sensor guide → MQ-3 analog gas-sensor implementation.
- Arduino Uno sensor-interfacing guide → MQ-3 implementation, alongside its existing DHT11, HC-SR04 and DS18B20 paths.
- MQ-3 guide → analog/digital sensor explanation and sensor learning hub.
- Existing DS18B20 paths retained across the Arduino hub, sensor hub, sensor-interfacing guide, DHT11 guide and BMP280 guide.

Anchors describe the destination and its practical purpose. Links were added only where the destination supports the reader's next task; no generic exact-match link blocks were added.

### Site-integrity repairs

- Replaced the MQ-3 page's broken `../script.js` reference with an inline responsive navigation controller; Escape closes the menu and returns focus to its button.
- Added the same Escape/focus behaviour to the Raspberry Pi 4 GPIO guide's mobile navigation.
- Corrected the MQ-3 page's social preview metadata to use its own JPEG and matching Open Graph/X image values.
- Added complete 1200×630 JPEG social metadata to the HC-SR501 PIR guide.
- Replaced the Raspberry Pi guide's SVG social preview metadata with a JPEG.
- Replaced the A2212 guide's accidentally shared homepage social image with its own unique preview.
- Extended the social-preview workflow to generate the missing unique previews.
- Extended the site checker to validate same-page fragment links as well as cross-page anchors.
- Refreshed sitemap `lastmod` values for pages changed during this review.

### Validation result

GitHub Actions site check passed on 29 December 2026: **46 HTML files, 43 indexable pages and 43 sitemap URLs**. Metadata, canonical URLs, JSON-LD and local links/fragments passed. The GitHub Pages deployment and social-preview workflow also completed successfully.

This automated validation checks repository-local links and fragment targets. It does not claim that every third-party or main-site external URL was live-tested. Main-site URLs were left untouched under the existing access restriction.


## 58mm Bluetooth thermal printer setup and troubleshooting (14 July 2026)

- New GitHub Pages URL: `58mm-bluetooth-thermal-printer-setup-troubleshooting/`.
- Search intent: pair a compact Bluetooth receipt printer with Android or Windows, choose a compatible app or driver, run a controlled test receipt and diagnose common blank, faint, garbled or incomplete output.
- Topic selection: no thermal-printer article existed in the current GitHub Pages tree. The cleaned workbook lists several thermal-printer articles on other platforms, so this article deliberately takes a distinct troubleshooting angle instead of repeating a general product overview, mobile-pairing walkthrough or Windows driver installation article.
- Search Console signal from the connected Windsor.ai property `https://vayuyaan.com/`, last 30 days: the main-site Bluetooth thermal printer product page recorded 641 impressions for the query `bluetooth thermal printer` (2 clicks; 0.31% CTR; average position 3.32). The main-site 58mm Bluetooth thermal printer guide had 151 impressions overall; the main-site driver installation guide had 625 impressions overall. These are main-site metrics, not GitHub Pages performance. GA4 was not available as a connected Windsor.ai account in this research pass.
- Main-site contextual links selected from the cleaned workbook: the 58mm Bluetooth thermal printer product page; the existing mobile connection guide; and the 58mm thermal printer driver installation guide. The main website was not opened, crawled or modified.
- Supporting Web 2.0 references: Wix mobile-pairing walkthrough and Medium 58mm thermal printer installation guide. They are used as supporting references only; no content was copied or republished.
- Original visuals: one 1200×630 featured SVG illustration and one 1200×675 troubleshooting flow SVG. The social-preview workflow now renders a unique 1200×630 JPEG for Open Graph and Twitter cards. Article images include descriptive alt text, title, dimensions and captions.
- SEO implementation: unique title, meta description, excerpt, keywords, canonical URL, index/follow robots directive, Open Graph, Twitter Card, article publication/modified timestamps, TechArticle and BreadcrumbList JSON-LD, H1/H2/H3 hierarchy, responsive layout and sitemap entry. The homepage's practical-guides collection links to the new article.
- Date handling: visible byline, Open Graph article timestamps and structured `datePublished` use 14 July 2026, 11:15 AM IST as requested. GitHub Pages does not provide a native backdated publication timestamp through the standard repository publishing workflow; the actual commit and deployment are dated 29 December 2026.
- Technical references: Microsoft Bluetooth pairing support and Epson's TM-T20II ESC/POS technical reference. Epson documentation is identified as model-specific rather than treated as a universal specification for all generic 58mm printers. No physical printer test is claimed.
- Main website restriction observed: only the connected Windsor.ai Search Console report and the user's cleaned workbook were used for research. The main website itself was not accessed or modified.


## NEO-6M GPS module with Arduino guide (29 December 2026)

- New GitHub Pages URL: `neo-6m-gps-module-arduino-wiring-code/`.
- Search intent: connect a NEO-6M GPS receiver to Arduino Uno, understand UART TX/RX wiring and safe power/logic levels, parse NMEA data with TinyGPSPlus, obtain a first satellite fix and troubleshoot missing or unreadable data.
- Topic selection: the current GitHub sitemap and the cleaned workbook's existing article listings did not show a dedicated NEO-6M GPS Arduino tutorial. The workbook contains the directly relevant NEO-6M GPS module product URL, making it a relevant supporting destination rather than a duplicate product overview.
- Main-site Search Console signal (last 28 days, Windsor.ai read-only): the NEO-6M product page received 26 impressions for `neo 6 gps module` (average position 3.73), 5 for `gps neo 6` (2.60) and 4 for `gps neo6m` (6.25). The broader `gps position sensor` query had 68 impressions but mapped to a product-tag page, not the NEO-6M product URL. These are main-site metrics, not GitHub Pages performance; no search volume or traffic forecast is inferred.
- Contextual main-site links: `NEO-6M GPS module` → `https://vayuyaan.com/shop/electronic-modules/neo-6m-gps-module-geographic-positioning-system-with-eprom/`; and `Arduino Uno R3 beginner guide` → `https://vayuyaan.com/blog/arduino-uno-r3-complete-guide-for-beginners/`. Destinations were selected from the cleaned workbook and Search Console URL/query data. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: Arduino Uno sensor interfacing, USB-to-UART converter pinout and loopback test, Arduino Guides hub and Sensor Guides hub. The new article was added to the homepage guide collection and Sensors collection.
- Original visual: one custom SVG wiring diagram showing NEO-6M VCC/GND, GPS TX to Arduino D4 and the optional Arduino D3-to-GPS RX path with logic-level protection. No third-party images were used. No physical hardware test is claimed.
- SEO implementation: unique SEO title, meta description, excerpt, keywords, canonical URL, index/follow robots directive, Open Graph and Twitter metadata, TechArticle and BreadcrumbList JSON-LD, responsive article layout, FAQ, internal links, homepage/Sensors cards and sitemap entry. The homepage and Sensors collection were given matching sitemap `lastmod` dates.
- Publication date: visible byline and structured `datePublished` use 29 December 2026. The article was published immediately; no future schedule or artificial backdating was applied.
- Technical references: u-blox NEO-6 Product Summary, Waveshare UART GPS NEO-6M documentation and the TinyGPSPlus library documentation. The article distinguishes bare receiver voltage limits from breakout-board input ratings and warns against applying 5V logic to a 3.3V-only GPS RX pin.
- Validation: GitHub Actions site check passed with **59 HTML files, 56 indexable pages and 56 sitemap URLs**. Metadata, canonical URLs, JSON-LD and repository-local links passed. GitHub Pages deployment is tracked separately; external destinations were not live-tested.
- Scope: GitHub repository only. Windsor.ai was used read-only for Search Console keyword/URL research, and the cleaned workbook was used for destination selection. Quora was excluded; no other Web2.0 platform or the main website was accessed or modified.


## XH-W3001 temperature controller manual and settings guide (31 December 2026)

- New GitHub Pages URL: `https://vayuyaan13.github.io/vayuyaan/xh-w3001-temperature-controller-manual-settings/`.
- Search intent: identify XH-W3001 supply variants, set start and stop temperatures, understand heating/cooling logic, interpret common P0–P3 settings and troubleshoot probe/output faults.
- Main-site Search Console signal (last 30 days, Windsor.ai read-only): `xh-w3001 temperature controller manual` recorded 111 impressions, 13 clicks and average position 2.86; `xh-w3001 manual pdf` 43 impressions, 5 clicks and position 2.00; `xh-w3001` 227 impressions, 4 clicks and position 6.36; `xh-w3001 temperature controller` 120 impressions and position 7.03; `xh-w3001 temperature controller 220v` 27 impressions and position 5.93. These are main-site query metrics, not GitHub Pages performance.
- Contextual main-site destination selected from the saved link workbook: `https://vayuyaan.com/shop/sensor/w3001-temperature-controller-digital-display-ac-220v-1500w/`. The URL was taken from the saved workbook; the main website was not opened, crawled, audited or modified.
- Internal links: Sensors hub, homepage sensor-guide collection and the existing W1209 thermostat guide. The W1209 page now links back to this distinct XH-W3001 variant/settings guide.
- Original assets: custom featured illustration and heating/cooling threshold diagram. A unique 1200 × 630 JPEG social preview is generated by the repository workflow.
- Technical references: Mantech XH-3001 operating instructions, Micro Robotics XH-W3001 220V documentation and Robojax's AC thermostat walkthrough. The article distinguishes common model-family settings from firmware-specific menus and does not publish a universal terminal pinout.
- Scope: one new GitHub article only. Windsor.ai was used read-only for Search Console query research; the main website was not directly accessed or modified. No other publishing platform was used.


## 1045 drone propeller guide (31 December 2026)

- New GitHub Pages URL: `https://vayuyaan13.github.io/vayuyaan/1045-propeller-cw-ccw-drone-guide/`.
- Search intent: understand 1045 / 10×4.5 propeller dimensions, identify clockwise and counter-clockwise blades, calculate the number of matched blades needed for a quadcopter, and check hub fit, motor compatibility, balancing and safety.
- Topic selection: the current GitHub sitemap contained the A2212 motor selection guide and ESC wiring guide but no dedicated propeller identification and fitment guide. The new page supports those existing articles without duplicating their motor-selection or wiring intent.
- Main-site Search Console signal (last 30 days, Windsor.ai read-only): the query `1045 propeller` recorded 212 impressions, zero clicks and average position 1.5 in the query-level report. A separate landing-page breakdown showed 206 impressions on the 10×4.5-inch CW/CCW pair page. The related query `1045 propeller dimensions` had one impression. These are main-site query metrics, not GitHub Pages performance; they are directional evidence of search interest, not GitHub ranking data.
- Contextual main-site destination selected from the saved Vayuyaan link workbook and confirmed by the main-site Search Console landing-page data: `https://vayuyaan.com/shop/quadcopter/10x4-5-inch-1045-1045r-propeller-pair-cwccw/`. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: Robotics Projects hub, A2212 1400KV motor selection guide, A2212 BLDC motor and 30A ESC wiring guide, and 3S LiPo battery guide. The new guide was added to the homepage guide collection and Robotics hub; the A2212 motor article links back to the focused propeller guide.
- Original visuals: custom Vayuyaan SVG featured illustration and 10-inch diameter / CW-CCW quadcopter layout diagram. The social-preview workflow renders a unique 1200×630 JPEG and WebP hero from the featured SVG.
- SEO implementation: unique title, meta description, excerpt, keywords, canonical URL, index/follow robots directive, Open Graph and Twitter metadata, TechArticle and BreadcrumbList JSON-LD, responsive article layout, FAQ, relevant internal links and four sitemap variants. Category: Robotics Projects.
- Technical references: APC Propellers nomenclature and FAQ for size and rotation conventions; Servo Magazine's multirotor propeller balancing article for direction and vibration guidance; EMAX motor specifications as an example of model-specific propeller compatibility. No physical propeller or aircraft test is claimed.
- Scope: one new GitHub article only. Windsor.ai was used read-only for main-site Search Console keyword and landing-page research. The main website was not directly accessed or modified; no other publishing platform was used.


## MQ-2 gas sensor with Arduino guide (31 December 2026)

- New GitHub Pages URL: `https://vayuyaan13.github.io/vayuyaan/mq2-gas-sensor-arduino-wiring-code-calibration/`.
- Category: Sensor Guides.
- Search intent: identify a common four-pin MQ-2 breakout, connect it to Arduino Uno, read analogue and comparator outputs, understand sensor warm-up and calibration, and troubleshoot unstable or fixed readings.
- Topic selection: no dedicated MQ-2 Arduino tutorial appeared in the current GitHub sitemap. Existing GitHub MQ-3 content concerns alcohol sensing and does not cover MQ-2's broader combustible-gas response, so this is a separate component guide.
- Main-site Search Console signal (last 30 days, Windsor.ai read-only): query rows containing `mq2` included `mq2 gas sensor arduino` (3 impressions), `mq2 gas sensor price` (3), `mq2` (2), `mq2 flying fish` (1) and `mq2 smoke sensor` (1). The recent direct-query signal is small. A historical keyword workbook snapshot from 23 September 2026 recorded 604 impressions for `flying fish mq2 sensor` on the main-site product-tag URL; that older figure is not current 30-day performance and is not GitHub Pages data.
- Contextual main-site destination selected from the saved Vayuyaan product-link reference: `https://vayuyaan.com/shop/sensor/mq2-gas-sensor-module-for-smoke-and-methane-detection/`. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: homepage and Sensors hub; related MQ-3 sensor guide and Arduino analog-vs-digital sensor guide. Only links relevant to the reader's next step are included.
- Original visuals: custom Vayuyaan MQ-2 module illustration and a four-wire Arduino Uno connection diagram. Social-preview workflow renders a unique 1200×630 JPEG and WebP hero.
- SEO implementation: unique title, meta description, excerpt, keywords, canonical, index/follow robots directive, Open Graph and Twitter metadata, TechArticle and BreadcrumbList JSON-LD, responsive layout, code example, troubleshooting table, FAQ and four sitemap variants.
- Safety/editorial notes: distinguishes analog signal from the comparator threshold output; warns that a hobby MQ-2 board is not a certified LPG/smoke/CO alarm; does not instruct readers to release flammable gas or create smoke for testing. Manufacturer preheat and calibration notes are cited, and raw ADC values are not presented as ppm.
- Technical references: Winsen MQ-2 manual, Hanwei MQ-2 technical datasheet, Arduino Uno R3 analog input documentation and Waveshare's board-specific MQ-2 guide. No physical sensor test is claimed.
- Scope: one new GitHub article only. Windsor.ai used read-only for Search Console keyword research; saved link material used for the contextual product URL. The main website was not directly accessed or modified, and no other publishing platform was used.


## NodeMCU vs ESP32 board comparison (31 December 2026)

- New GitHub Pages URL: `https://vayuyaan13.github.io/vayuyaan/nodemcu-vs-esp32-difference-esp8266-esp32-boards/`.
- Search intent: explain the naming confusion between ESP8266-based NodeMCU boards, ESP32-based NodeMCU-32S boards and other ESP32 development boards. The page helps readers identify the fitted chip/module before choosing a pinout, board package or replacement board.
- Topic selection: the current GitHub sitemap had a general ESP32 introduction and an ESP8266 USB/upload troubleshooting article, but no dedicated NodeMCU-vs-ESP32 board comparison. The cleaned workbook already lists a separate WordPress article comparing ESP32 with Arduino Uno; this new page does not repeat that comparison. The main-site Search Console query rows in the last 30 days included `nodemcu vs esp32` (39 impressions), `node mcu vs esp32` (32), `esp32 vs nodemcu` (9), and related wording. These query rows are from the main `https://vayuyaan.com/` property, not GitHub Pages performance; they indicate a small existing query signal, not guaranteed demand.
- Contextual main-site product link: `NodeMCU ESP32 WiFi Development Board` → `https://vayuyaan.com/shop/electronic-modules/nodemcu-esp32-wifi-development-board-with-lwip-protocol/`. The URL came from the user's cleaned workbook. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: the broad `what-is-esp32/` introduction, the `nodemcu-esp8266-cp2102-upload-troubleshooting/` diagnostic guide and the Arduino Uno power-supply guide (with an explicit note that its voltage values are Uno-specific). Added contextual inbound links from the ESP32 introduction and NodeMCU ESP8266 troubleshooting page; added a homepage learning-hub card.
- Original visuals: custom featured SVG comparison illustration plus a board-identification flow diagram. The social-preview workflow was extended to render a dedicated 1200 × 630 JPEG from the featured SVG.
- Content boundary: distinguishes NodeMCU firmware from board naming; compares classic ESP8266 NodeMCU, NodeMCU-32S and Espressif ESP32-DevKitC; covers wireless-feature differences, chip/module/board naming, board identification, Arduino IDE platform selection, USB bridge checks and 3.3V logic safety. ESP32 family variants are not treated as interchangeable; readers are directed to check the exact chip datasheet and board revision.
- SEO implementation: unique title, meta description, excerpt, keywords, canonical, index/follow directive, Open Graph and Twitter metadata, TechArticle, BreadcrumbList and FAQPage JSON-LD, responsive article layout, FAQ, homepage card, contextual internal links and sitemap entries.
- Technical references: NodeMCU project documentation; Espressif Arduino-ESP32 board-selection documentation; Espressif ESP32-DevKitC V4 guide; Waveshare NodeMCU-32S documentation. The page distinguishes vendor-specific board features and does not claim physical testing of every board variant.
- Scope: one new GitHub Pages article. Windsor.ai Search Console access was read-only and used only for keyword research. The cleaned workbook supplied the product URL. No other publishing platform or direct main-site access was used; the main website was not modified.


## MQ-5 gas sensor with Arduino guide (1 January 2027)

- New GitHub Pages URL: https://vayuyaan13.github.io/vayuyaan/mq5-gas-sensor-arduino-lpg-methane-wiring-code/
- Category: Sensor Guides.
- Search intent: identify a common four-pin MQ-5 breakout, connect it to Arduino Uno, inspect analogue and comparator outputs, understand LPG/methane response, heater power, conditioning and calibration limits.
- Topic selection: no dedicated MQ-5 tutorial appeared in the current GitHub sitemap. MQ-2 covers a broader smoke/combustible-gas hobby module, MQ-3 focuses on alcohol vapour, while MQ-5 documentation identifies propane/LPG and methane as target gases.
- Main-site Search Console signal (last 30 days, Windsor.ai read-only): mq5 (10 impressions, average position 5.2), mq5 sensor (5 impressions, position 26.8) and mq5 gas sensor (1 impression, position 69). These are main-site query metrics, not GitHub Pages performance; the direct query signal is modest.
- Contextual main-site destination from the cleaned workbook: MQ5 Sensor Methane LPG Liquid Propane Gas Sensor Module → https://vayuyaan.com/shop/sensor/mq5-sensor-methane-lpg-liquid-propane-gas-sensor-module/. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: Sensors hub, MQ-2 guide, MQ-3 guide, Arduino Uno analogue-vs-digital sensor guide and Arduino Uno power-supply guide. Added a contextual link from the MQ-2 article and cards on the homepage and Sensors hub.
- Web 2.0 links: no MQ-5-specific supporting article URL was present in the cleaned workbook, so no unrelated Web 2.0 link was forced into the article.
- Original visuals: custom Vayuyaan featured SVG and four-pin Arduino Uno wiring SVG. The social-preview workflow creates a unique 1200×630 JPEG and WebP hero with image metadata.
- SEO: unique title, meta description, excerpt, keywords, canonical, index/follow directive, Open Graph and Twitter metadata, TechArticle and BreadcrumbList JSON-LD, responsive layout, code sample, troubleshooting table, FAQ, internal links, homepage/Sensors cards and four sitemap variants.
- Safety: distinguishes the manufacturer's 300–10,000 ppm methane/propane detection range from hobby breakout accuracy; raw Arduino ADC values are not converted to ppm. Explains the 48-hour preheat guidance and heater load up to 950mW under stated conditions; warns that the module is not a certified gas detector. No gas-release test instructions. No physical hardware test is claimed.
- Technical references: Winsen MQ-5 product specifications and manual; Arduino Uno R3 analog input and analogRead() documentation.
- Publication date: visible byline and structured datePublished use 1 January 2027. Published immediately; no artificial backdating.
- Scope: GitHub Pages repository only. Windsor.ai was used read-only for Search Console keyword research. Main website was not directly accessed or modified; Quora was excluded and no other platform was changed.


## Flying Fish MQ Sensor Series: MQ-2 vs MQ-3 vs MQ-5 (1 January 2027)

- GitHub Pages URL: https://vayuyaan13.github.io/vayuyaan/flying-fish-mq-sensor-series-mq2-mq3-mq5/
- Category: Sensor Guides.
- Primary keyword: Flying Fish sensor; supporting terms: MH sensor series Flying Fish, MQ sensor flying fish, MQ-2 vs MQ-3 vs MQ-5.
- Search intent: comparative model selection—identify which MQ element is intended for smoke/flammable gases, alcohol vapour, or LPG/methane, and understand the limitations of common breakout boards.
- Search Console evidence (Windsor.ai, read-only, main-site property, last 30 days): query rows included “mh sensor series flying fish” (200 impressions, average position 1.315 on the Flying Fish sensor tag page), “flying fish sensor” (177 impressions on the MQ-3 product page and 64 on the general Flying Fish tag page), “flying fish arduino” (23 impressions on the MQ-3 tag page), and “mq sensor flying fish” (76 impressions on the MQ-3 product page). These are separate query/page rows and should not be summed as unique search volume. Search Console metrics describe the main website, not this GitHub Pages article.
- Internal overlap check: current GitHub sitemap contains separate MQ-2, MQ-3 and MQ-5 Arduino wiring guides but no combined MQ model-selection article. The new page targets comparison/selection intent and links to those model-specific guides rather than replacing them.
- Other workbook overlap check: no MQ-2/MQ-3/MQ-5 comparison article was listed in the cleaned Wix, Medium, LinkedIn, DEV, WordPress, Weebly, BlogSpot, GitHub or Webflow sheets. The workbook contains the three matching product destinations below.
- Competitor review: the MySensors MQ comparison provides a broad model-to-gas summary, while the Jumperly MQ-3 reference concentrates on one breakout and its pins. The new guide adds the Flying Fish/listing-label clarification, MQ-3 vs MQ-3B version caveat, sensor-element vs breakout distinction, model-specific heater requirements, non-comparable calibration ranges and safety limits.
- Priority score: 88/100 (internal estimate, not a Google metric): search demand/relevance 17/20; ranking opportunity 16/20; product/audience relevance 15/15; original practical value 14/15; topical/internal-link support 9/10; referral relevance 8/10; low cannibalization risk 9/10.
- Contextual product links from the cleaned workbook:
  - “MQ2 smoke and methane sensor module” → https://vayuyaan.com/shop/sensor/mq2-gas-sensor-module-for-smoke-and-methane-detection/ (MQ-2 model section).
  - “MQ3 alcohol gas sensor module” → https://vayuyaan.com/shop/sensor/mq3-sensor-alcohol-detector-gas-sensor-module/ (MQ-3 model section).
  - “MQ5 methane and LPG sensor module” → https://vayuyaan.com/shop/sensor/mq5-sensor-methane-lpg-liquid-propane-gas-sensor-module/ (MQ-5 model section).
- GitHub internal links: MQ-2, MQ-3 and MQ-5 model guides, Sensor Guides hub and the existing analogue/digital sensor explanation. Added contextual inbound links from all three model guides; added cards to homepage and Sensor Guides hub.
- Technical content: distinguishes sensing element from breakout PCB, explains AO/DO and comparator trimmer, heater supply, raw ADC limitations, MQ-3 vs MQ-3B variant uncertainty, and model-specific target gases. Does not compare different target-gas ranges as equivalent accuracy measures. Includes certified-detector safety warning.
- Original visuals: original 1200×630 featured SVG and 1100×680 model-selection diagram. The social-preview workflow generates the dedicated 1200×630 JPEG and WebP hero with image metadata.
- SEO: unique title, description, excerpt, keywords, canonical, index/follow, Open Graph/Twitter metadata, Article and BreadcrumbList JSON-LD, responsive layout, quick answer, comparison table, FAQ, internal links and sitemap variants.
- Technical sources: Winsen MQ-2, MQ-3B and MQ-5 manufacturer documentation; Winsen MQ family overview; Arduino Uno R3 analogue-input reference. No hardware testing is claimed.
- Publication: requested and committed directly to main; deployment status must be verified from Actions and the public URL before reporting it as live.
- Scope: GitHub Pages repository only. Windsor.ai used read-only for Search Console research; the cleaned workbook was used for product URLs. Main website was not opened, crawled, audited or modified. No other publishing platform was changed; Quora excluded.


## 3-channel servo tester guide (1 January 2027)

- GitHub Pages URL: https://vayuyaan13.github.io/vayuyaan/3-channel-servo-tester-guide-manual-neutral-auto-modes/
- Category: Robotics Projects.
- Search intent: understand and use a common three-channel hobby servo tester, including manual adjustment, neutral/centre, automatic sweep, comparing multiple servos and using a compatible tester as an ESC control-signal source.
- Topic selection: the current GitHub Pages tree had servo PWM calibration and Arduino potentiometer control guides, but no standalone servo-tester operating guide. The cleaned workbook contains no existing servo-tester how-to article across Wix, Medium, LinkedIn, DEV, WordPress, Weebly, BlogSpot, GitHub or Webflow.
- Main-site Search Console evidence (Windsor.ai, read-only, India, web search, last 30 days): the query "servo motor controller" recorded 144 impressions, 1 click and average position 3.07. Its landing page was the servo-tester/SG90 combo product URL in the saved link workbook. This is a product-page query signal, not GitHub Pages traffic or a forecast.
- Contextual main-site destination from the cleaned workbook: "3-channel digital servo tester product listing" → https://vayuyaan.com/shop/wheel-motors/servo-tester-3ch-digital-multi-servo-tester-esc-rc-consistency/. The main website was not opened, crawled, audited or modified.
- Internal GitHub links: SG90 PWM calibration, Arduino potentiometer servo control, A2212 motor/ESC setup, 1045 propeller guide and Robotics hub. Added relevant inbound links from the two servo guides and A2212 ESC setup; added a guide card to homepage and Robotics hub.
- Original visuals: custom SVG featured illustration and a separate conceptual wiring reference. Social preview workflow generates a unique 1200×630 JPEG with image metadata and a 1200×630 WebP hero.
- Technical scope: common MANUAL, NEUTRAL and AUTO modes; typical three-channel output behaviour; connector identification; regulated supply checks; unloaded servo testing; multi-servo comparison; ESC signal-only use; ESC-specific calibration and propeller-off safety. Connector pin order, supply voltage, signal range and current limits are explicitly model-dependent.
- Technical references: HiModel FD Servo Tester V2.1 instructions; RC Trains servo tester setup notes; RC4MAX servo tester notes; Arduino Servo library documentation. The article does not claim a physical hardware test or universal product specification.
- Scope: GitHub Pages repository only. Windsor.ai was used read-only for Search Console research; the cleaned workbook supplied the product destination. The main website was not directly accessed or modified; Quora excluded and no other publishing platform changed.


## 2027-01-01 — 58mm vs 80mm Thermal Printer Paper Size Guide
- URL: https://vayuyaan13.github.io/vayuyaan/58mm-vs-80mm-thermal-printer-paper-size-guide/
- Primary keyword: 58mm vs 80mm thermal printer
- Supporting terms: 58mm thermal printer, 80mm thermal printer, thermal receipt paper size, receipt printer paper width, printable width, POS receipt layout
- Intent: compare receipt paper formats and choose a printer / consumable size
- Search Console evidence (last 30 days): 58mm thermal printer — 267 impressions, avg. position 4.41; bluetooth thermal printer — 573 impressions, avg. position 3.35; 58mm vs 80mm thermal printer-related query — 27 impressions, avg. position 5.07. Individual query rows; not additive totals.
- Differentiation: existing GitHub article covers Bluetooth setup and troubleshooting; this guide covers paper dimensions, printable width, roll fit and selection.
- Main-site product destinations sourced from the cleaned workbook: 58mm Bluetooth thermal printer and 80mm thermal printer.
- Technical references: Epson TM-T20III Technical Reference Guide; Sanei BL2-58 manual; Epson TM-T20III product specification.


## DHT22 / AM2302 Arduino guide (1 January 2027)

- New GitHub Pages URL: `dht22-arduino-wiring-code-humidity-sensor/`.
- Search intent: model-specific DHT22 / AM2302 Arduino setup, pinout, pull-up resistor, library selection, reading interval and troubleshooting. The existing DHT11 guide retains DHT11-specific implementation; this page is not another generic DHT11 introduction.
- Windsor.ai Search Console, main property `https://vayuyaan.com/`, last 30 days: query `humidity sensor` returned 1 click, 424 impressions, 0.24% CTR and average position 19.62. Its landing page was the DHT11 product listing. This is a broad category signal, not DHT22-specific demand or GitHub Pages performance. No DHT22 query rows were returned in the same query check.
- Competitor review: Adafruit's DHTxx guide, Last Minute Engineers' DHT11/DHT22 tutorial and Jumper Electronics' DHT22 lesson were reviewed. The article adds a distinction between bare four-pin sensors and labelled breakouts, 3.3V logic caution, measurement interval, failure handling and placement guidance.
- Technical references: DHT22 / AM2302 datasheet, Adafruit DHT library and Adafruit Arduino guide. Manufacturer data is presented as typical family specifications; the exact module datasheet takes priority.
- Incoming links: homepage troubleshooting list and sensor card, Sensors hub, Arduino hub, DHT11 article and DS18B20 article.
- Outgoing internal links: DHT11 guide, DS18B20 guide, Sensor hub and Arduino hub. No main-site or cross-platform backlink was added because the referenced cleaned backlink workbook was not attached or retrievable in this run; no destination was guessed.
- Original featured WebP artwork includes the Vayuyaan wordmark, brand colours and DHT22-to-Uno illustration. Canonical, Open Graph, X card, TechArticle and BreadcrumbList metadata are included.
- Published immediately on 1 January 2027. A 12 September 2026 backdate was not used because this GitHub Pages workflow has no native scheduled/backdated publication timestamp.
- Scope: GitHub Pages repository only. No access to or modification of `vayuyaan.com`.


## Power Electronics: Boost Converter Module Guide (1 January 2027)

- GitHub article: [Boost Converter Module: How It Works, Wiring and Safe Setup](https://vayuyaan13.github.io/vayuyaan/boost-converter-module-guide/)
- Category hub: [Power Electronics](https://vayuyaan13.github.io/vayuyaan/power-electronics/)
- Primary keyword: boost converter module.
- Secondary keywords: DC-DC boost converter, step-up converter, boost converter wiring, XL6009 boost converter, MT3608 module, boost converter input current, boost converter vs buck converter.
- Windsor.ai / Search Console evidence: India, last 28 days; “boost converter module” generated 368 impressions, 0 clicks and average position 5.05. This is main-site query data, not performance data for this new GitHub article.
- Content gap: existing GitHub coverage includes the LM2596 buck-converter guide but no boost-converter guide. Wix already has a board-specific XL6009 pinout/wiring post, so this article targets broader step-up converter selection, input-current maths, module limits, safe wiring and troubleshooting rather than duplicating it.
- Verified workbook product destinations: XL6009 boost converter module; MT3608 step-up module; 150W-labelled adjustable boost module. Main website was not opened or modified. Quora destinations excluded.
- Cross-platform reference: Wix XL6009 pinout and voltage-adjustment walkthrough. Internal links: LM2596 buck-converter and Arduino Uno power-supply guides; LM2596 links back; homepage and Power Electronics hub link to both converter tutorials.
- Technical sources: Texas Instruments boost power-stage calculation application note; AeroSemi MT3608 datasheet; Pololu step-up regulator specifications and current-rating notes.
- Image: original Vayuyaan-branded WebP featured image (600 × 315) plus JPEG social preview (1200 × 630), descriptive EXIF metadata, filename, ALT text, caption, Open Graph and X card metadata.
- SEO: canonical, title, meta description, keywords, Open Graph, X summary-large-image, TechArticle, BreadcrumbList and FAQPage JSON-LD, semantic headings, tables, worked calculation, troubleshooting and references.
- Publication: immediately on 1 January 2027. The requested 12 September 2026 date was not used because it is in the past and no scheduled publication evidence exists.
- Scope: GitHub Pages repository only. No direct access to, audit of or modification to vayuyaan.com.


## Multiple-servo power distribution guide (1 January 2027)

- URL: `arduino-multiple-servo-power-supply-guide/`.
- Intent: current budgeting and power distribution for two or more hobby servos, including external regulated supply sizing, stall-current calculation, common ground and PCA9685 logic-versus-servo power rails.
- Ownership: the SG90 calibration page remains about pulse width and safe endpoints; the potentiometer page remains a single-servo knob project; the servo tester page remains about tester modes. This guide owns multi-servo power distribution.
- Main-site context: one early link to the existing SG90 overview. No main-site page was accessed or modified.
- Incoming links added from the Arduino hub, homepage, SG90 calibration page, potentiometer project and servo tester guide.
- References: Arduino servo basics and support troubleshooting, Adafruit PCA9685 wiring guide, Arduino Servo library API.
- Canonical: the GitHub Pages URL above.
