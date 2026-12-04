# A. Emerging global video formats (2025-2026), screened for a Thai AI studio for 2027

Research date: 2026-12-04. Scope: formats with measurable traction abroad that are still early in Thai, and that fit a small team. The team's stack is AI scripts, ElevenLabs Thai voice, HyperFrames motion graphics, stock and archival footage, and ComfyUI on an RTX 3070.

## How to read the sources

- **[opened]**: I opened the page and read the figure there. Only blog.youtube and support.google.com could be opened from this session.
- **[snippet]**: the figure came from a search-engine summary of the page, and I did not open the page. Sensor Tower, Tubefilter, TechCrunch, TheWrap, Nation Thailand, eMarketer, Kapwing, 404 Media, blog.google and newsroom.tiktok.com were all blocked by this session's network allowlist. Each snippet figure is attributed to its outlet. Check it before quoting it publicly.
- **[sampled]**: a view count I pulled from the YouTube Shorts search page with curl on 2026-12-04. These are single data points, not averages.

---

## 0. A platform change that reshapes every recommendation (read first)

**YouTube Partner Program changes, effective 1 Feb 2027** [opened: blog.youtube, "YouTube Partner Program updates 2027", 10 Aug 2026, https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/]
- Shorts ad and Premium revenue share will only be paid to channels with **10M qualified Shorts views in the last 90 days** (about 111K views a day). Channels below that line stay in YPP and keep earning on long-form.
- The bar for new YPP applicants doubles to **8,000 watch hours in 365 days, or 20M Shorts views in 90 days**. Fan Funding and Shopping thresholds are unchanged.
- Channels under 10M will get "milestone-based earnings" instead: Shopping bonuses, brand-deal incentives and trend boosts. YouTube says details are coming "soon".
- Premium and Premium Lite subscription pools are split **55% to long-form and 45% to Shorts**. YouTube says partners now earn more on average from a Premium signup than from ads.
- **Implication:** a 250-subscriber Thai Shorts channel will not earn Shorts ad revenue in 2027 unless it reaches roughly 3.3M views a month. Every format below is judged on whether it earns through **long-form watch time (especially on TV), memberships, Shopping or brand deals**, not through Shorts ad revenue share.

**"Inauthentic content" enforcement.** On 15 Jul 2025, YouTube renamed "repetitious content" to "inauthentic content". The examples it gave were near-identical narrated stories and slideshows with repeated narration [snippet: Social Media Today, Search Engine Journal, Jul 2025].
- In Jan 2026 YouTube terminated or hid 16-18 AI-slop channels, estimated at about $10M a year in ad revenue [snippet: Tubefilter 29 Jan 2026; Fstoppers; IBTimes].
- A Google system terminated **130K channels in 50K clusters in 6 months**. It works by spotting accounts that share the same AI template [snippet: Fstoppers / Outlook Respawn].
- Neal Mohan's 2026 CEO letter names cutting "AI slop" as a priority [opened: blog.youtube/inside-youtube/the-future-of-youtube-2026, 21 Jan 2026].
- Since May 2026, YouTube auto-labels undisclosed photorealistic AI content. Animated or unrealistic content only needs a disclosure in the description [snippet: blog.youtube "improving AI labels", 27 May 2026; 9to5Google].
- **Rule of thumb:** templated, interchangeable AI output is the enforcement target. A recurring original IP with a human editorial voice is not.

---

## 1. Long list: 15 candidates screened

| # | Format | Traction signal | Early in Thai? | Verdict |
|---|---|---|---|---|
| 1 | Original vertical micro-series (Shorts series) | YouTube microdrama views 6.5B in H1 2026 | Yes for original Thai IP on YouTube; apps are dub-heavy | **Shortlist** |
| 2 | AI-native character universes (fruit or animal soaps) | Fruit Love Island ~300M views | Thai "AI ผลไม้" wave already started in 2026 | **Shortlist (with guardrails)** |
| 3 | Narrated documentary long-form for the TV screen | TV is the #1 YouTube screen; 1B+ hours a day on TV | Thai narrated docs are thin | **Shortlist** |
| 4 | Sleep/ambient long-form narration ("history for sleep") | Sleepless Historian 614K subs | Very early in Thai | **Shortlist** |
| 5 | One channel, many languages (dubbing / multi-language audio) | >25% of watch time from non-primary language | Very early in Thai | **Shortlist** |
| 6 | Football storytelling without broadcast footage | Tifo 1.8M subs; sampled Shorts 2.6M-6M views | Thai animated tactics/history is rare | **Shortlist** |
| 7 | Shoppable explainer / affiliate video | TikTok SEA GMV $45.6B (2x) | Saturated for hard selling; early for knowledge-led commerce | **Shortlist** |
| 8 | AI virtual host / VTuber character | Neuro-sama is Twitch's #1 subscribed channel | Thai AI VTubers are rare | **Shortlist** |
| 9 | Interactive Shorts (quiz/poll/Q&A stickers, video replies) | Official features, no usage data | Yes | Use as a layer on top of other formats |
| 10 | Data-visualization race/compare stories | Data Is Beautiful ~1.42M subs | Sampled Shorts get 5-7.5K views: saturated | Drop as a standalone format |
| 11 | Lore/deep-dive explainers (games, anime) | 71% of surveyed viewers watch fandom-unpacking videos (YouTube/NRG) | Thai space exists | Use as an angle inside #1/#3 |
| 12 | Kids edutainment | Ms Rachel ~15.8M subs; Netflix licence | — | Drop: made-for-kids cuts ad revenue (~80% reported) and AI-kids backlash is strong |
| 13 | Slow TV / fireplace / lofi | Lofi Girl ~14M subs | — | Fold into #4; no 2025 data |
| 14 | Video podcasts | 1B monthly podcast viewers; 700M TV hours | Thai podcasts growing | Fold into #3 (needs hosts, not the team's strength) |
| 15 | Clip-reuse of licensed TV dramas (Thai BL/lakorn edits) | Sampled Shorts 1.4M-10M views | — | Drop: reused content and Content ID risk |

---

## 2. Shortlist: 8 formats in detail

### F1. Original vertical micro-series (YouTube "Shorts series" plus apps)

- **Market (global):**
  - Short-drama apps reached about **$2.98B in-app revenue in 2025, up 115% YoY** [snippet: Marketing Dive citing Sensor Tower, 2026].
  - ReelShort and DramaBox each took close to **$140M in Q1 2026** [snippet: Sensor Tower State of Short Drama Apps 2026].
  - Owl & Co / Holywater put the ex-China vertical video economy at **about $150B in 2026, +41%**. Dedicated microdrama apps are about $4B of that [snippet: TheWrap; Advanced Television 13 Aug 2026; Senal News 24 Jul 2026].
  - **Warning sign:** US short-drama app in-app revenue fell 7%, 33% and 28% YoY in Q1-Q3 2026, even as US monthly users grew 93% [snippet: Net Influencer citing Sensor Tower, Nov 2026]. The money is moving from app paywalls to ads and platforms.
- **Southeast Asia and Thailand:**
  - SEA produced **32% of global short-drama downloads in Q1 2026**, ahead of LatAm (23%) and India (22%) [snippet: SEAsia 12 Nov 2026 citing Sensor Tower].
  - **Thailand led SEA in short-drama in-app revenue** while ranking only third on downloads [snippet: Bangkok Post via SEAsia].
  - Thailand's Q1 2025 IAP revenue was about $7.75M [snippet: Nation Thailand citing Diandian], and its Q1 2026 figure about $7.4M [snippet: Baijing citing Sensor Tower].
  - Thailand ranked #6 worldwide for vertical-series app downloads in H1 2025 [snippet: Nation Thailand citing SocialPeta].
  - About **9M AIS customers use vertical-series apps monthly, +56% YoY**. AIS and ReelShort offer 4,000+ titles dubbed or subtitled in Thai from THB 39 a month [snippet: Nation Thailand; Senal News, Apr 2026].
  - TikTok Thailand is launching a pay-per-episode short drama model (about THB 30 per episode) with AI script and edit support [snippet: The Standard, 22 Jun 2026], plus mini-series with local producers from Q3 2026 [snippet: Baijing].
- **Platform feature (YouTube):**
  - **"Shorts series"** lets creators group Shorts into seasons and episodes, with sequential play and members-only episodes. It reached web, mobile and TV for YPP creators around Sep-Oct 2026 [opened: blog.youtube "The evolution of web series on YouTube: Microdramas", 27 Oct 2026; snippet: TechCrunch 23 Sep 2026].
  - On YouTube, microdramas passed **6.5B views in H1 2026**. Watch time grew **50%+ YoY**, and microdrama views in APAC grew **70%+ YoY**.
  - **40% of views arrive more than 30 days after release**, so episodes keep earning long after launch [opened: same post].
- **Examples:**
  - GOKKO CLUB (Japan): 10B+ cumulative cross-platform views, 1,500+ dramas made, branded dramas for ZIPAIR and others [snippet: PR Times via Web Tan; washinmura].
  - Shorts Break (India) [opened: YouTube post].
  - Sampled Thai drama Shorts got 1.4M-10M views, but those are clips of licensed TV series, not original IP [sampled].
- **AI production:**
  - Holywater's AI-made line (MyMuse) converts viewers to paid subscribers at **23.6%, against 23.9% for its live-action line** [snippet: TheWrap, 2026].
  - Live-action micro-series cost about $100K-$300K a title. AI versions are estimated at $60K-$100K, and vendors claim $1K-$3K [snippet: LinkedIn / Media Odyssey, vendor claims].
  - Judian (China) reports AI-assisted cost at about one-third of traditional [snippet: Vitrina].
- **Monetization:** members-only episodes, in-feed ads (subject to the 10M Shorts gate), branded series as in the GOKKO model, and licensing to Thai telco and app players.
- **Typical cost for this team:** low. AI stills or animation in ComfyUI, ElevenLabs voices, HyperFrames titles.
- **Risks:**
  - AI-labeling rules apply to photoreal people.
  - Template-repetition enforcement.
  - The genre is melodrama-dominated. A "knowledge" or football micro-series is untested.
  - Competing with dubbed Chinese catalogues on melodrama is a losing game.
- **Gap for 2027:** episodic *non-fiction* or edutainment series in Thai, such as "a mystery in 8 episodes" or "a club's rise and fall in 10 episodes". It uses the Shorts series container without competing with ReelShort.

### F2. AI-native recurring character universes

- **Traction:**
  - "Fruit Love Island" and cheating-fruit soaps reached about **300M views and 23M likes**, with episodes often above 10M [snippet: RTE / Star / Tribune, Mar-Apr 2026].
  - One account reportedly gained **3.1M followers in 9 days** [snippet, same coverage].
  - Thairath and Nation Thailand describe a Thai "AI ผลไม้ / AI Fruit Drama" craze that remixes lakhon nam nao (Thai soap opera) tropes [snippet: Nation Thailand; Thairath, May 2026].
  - Sampled Thai fruit-drama Shorts got 1.4K-285K views, a mid-range spread [sampled].
- **The upside and the risk at scale:**
  - Kapwing's Oct 2025 scan found **278 all-AI channels with 63B views and 221M subscribers**.
  - Bandar Apna Dost (AI monkey, India) had about 2.07B views and an estimated **$4.25M a year** [snippet: Kapwing Nov 2025; Business Standard; IBTimes].
  - About **1 in 10 of the fastest-growing YouTube channels was all-AI** [snippet: The Guardian via Playboard, summer 2025].
  - Sampled AI cat animation Shorts: one at **248M views**, but most at 16-30K [sampled].
- **Monetization:** brand integrations and merchandise of the character. Ads only if the channel clears the 10M gate.
- **Risk:**
  - The highest enforcement risk on this list: the Jan 2026 terminations and the 130K-channel cluster removals [snippet].
  - Child-audience concerns: 200+ advocacy groups have asked YouTube to ban AI slop for kids [snippet: CTV/AP, Apr 2026].
- **How to make it defensible:** one owned character IP with a consistent design, written arcs and a recurring cast. The AI is a production tool, and the format is a show, not a template farm.

### F3. Narrated documentary long-form built for the TV screen

- **Platform data:**
  - TV passed mobile in watch time and is now YouTube's #1 device [snippet: YouTube 2025 letter via TheWrap].
  - **Over 1B hours a day** of YouTube are watched on TVs [opened: YPP 2027 post; Cannes 2025 snippet].
  - YouTube has been **#1 in US streaming watch time for nearly 3 years (Nielsen)** [opened: Mohan 2026 letter].
  - Shorts viewing on TVs exceeds **2B hours a month** [snippet: TechCrunch 14 May 2026].
  - Podcasts on TV reached **700M hours in Oct 2025, up from 400M** a year earlier [opened: blog.youtube, 18 Dec 2025].
  - YouTube has **1B+ monthly podcast viewers** [opened: blog.youtube, 26 Feb 2025].
- **Thailand:**
  - Connected-TV viewing more than doubled in 3 years. YouTube drama viewing time rose 115% YoY and podcasts 50% [snippet: Nation Thailand, "YouTube leads video platforms in driving ROI", 2025].
  - Streaming viewership in Thailand (54%) has passed broadcast TV (46%) [snippet: ThaiPR].
- **Examples:** OverSimplified, Fall of Civilizations, Epic History TV and Invicta are established faceless or near-faceless documentary channels [snippet: vendor roundups].
  - Documentary RPM estimates range from $5-9 to about $12.6 [snippet, vendor estimates: low confidence].
- **Monetization:** long-form ads, plus the **55% long-form share of the Premium pool**. Long-form watch hours are also the only realistic YPP entry path after Feb 2027.
- **Cost:** medium. 10-15 minute scripts, research and visuals, which the HyperFrames and archival pipeline already supports.
- **Risks:**
  - Faceless channels are reported as collateral damage of the AI-slop purge [snippet: TNW, 15 Jun 2026].
  - Archival footage needs clear licences (public-domain or CC sources).
  - "Reused content" applies if archival footage carries the video without commentary.
- **Gap:** Thai-language "TV-grade" explainers with chapters, made for lean-back viewing on a TV.

### F4. Sleep/ambient long-form narration ("history for sleep" and slow TV)

- **Traction:**
  - Sleepless Historian had **614K subscribers**, posts a multi-hour video daily, and has three videos above 1M views. Several similar AI channels have more than 100K subscribers [snippet: 404 Media, Sep 2025].
  - Sleepy History Channel: 64.4K subs, +6.9K in 28 days [snippet: vidIQ].
  - Lofi Girl: about 14M subs [snippet].
  - YouTube reports that fireplace videos peak on Dec 24-25 [snippet: blog.youtube fireplace post, Dec 2024].
- **Why it fits:** one 2-3 hour video piles up watch hours, the path to the 8,000-hour YPP bar. It plays on TVs. ElevenLabs Thai narration plus slow HyperFrames visuals is cheap to produce.
- **Risks:**
  - 404 Media documented factual errors in AI "boring history" channels.
  - It is a prime target for the "inauthentic / mass-produced" rule if it is templated daily.
  - No verified retention data. One "60-70% retention" claim has no source.
- **Gap:** Thai-language sleep content ("เล่าประวัติศาสตร์ก่อนนอน" and similar) appears very early. I did not find a large Thai channel in this search, but treat that as an unverified absence.

### F5. One channel, many languages (AI dubbing / multi-language audio)

- **Data:**
  - Creators who uploaded multi-language audio tracks got **over 25% of their watch time from non-primary-language views**.
  - Jamie Oliver's channel tripled its views (3x).
  - Mark Rober averages over 30 languages per video [opened: blog.youtube, 10 Sep 2025].
  - In Dec 2025, **6M+ daily viewers watched at least 10 minutes of auto-dubbed content**. Auto dubbing is now open to everyone in 27 languages, with lip-sync in pilot [opened: blog.youtube, 4 Feb 2026; Mohan letter].
- **Critical constraint for Thai** [opened: support.google.com/youtube/answer/15569972]:
  - YouTube auto dubbing accepts **Thai as a source language, but only dubs it into English**.
  - Thai is **not a target language**, so foreign-language videos cannot be auto-dubbed into Thai.
  - Videos containing copyrighted content, or with mostly music, are not eligible.
- **Opportunity:** the team already uses ElevenLabs. One Thai master video can carry creator-uploaded tracks (EN, ID, VI, JA and others) in a single upload. That pools watch time on one video, which helps reach the 8,000-hour and 10M-view gates.
- **Reverse play:** Thai viewers cannot get auto-dubbed Thai versions of foreign creators, so a Thai-voiced channel fills a gap the platform itself does not.
- **Cost:** ElevenLabs credits plus QA by a reviewer who knows each language.
- **Risk:**
  - Translation errors and on-screen Thai text in the visuals. The fix is language-neutral motion graphics.
  - Football content with club marks is ineligible anyway.

### F6. Football storytelling without broadcast footage

- **Traction:**
  - Tifo Football (The Athletic), animated tactics and history: about **1.82M subs**, +20K in 30 days [snippet: Social Blade / vidIQ].
  - Score 90 Shorts, animated football: about 332M views tracked in one period [snippet: tracker, low confidence].
  - Sampled Shorts: "Football Tactics Past vs Now" **2.6M**; "The True Story of Neymar Jr." **6M**; "The True Story of Lionel Messi" **5M**; "most dangerous formation" **525K** [sampled].
- **Why now:**
  - Leagues enforce footage rights. The Premier League runs an IP enforcement programme [snippet: premierleague.com].
  - Motion-graphics pitch boards, AI-illustrated players without real likeness, and data overlays avoid broadcast rights.
  - YouTube is adding sports plans to YouTube TV, which raises sports viewing on TV [opened: Mohan letter].
- **Monetization:** long-form explainers for ads and Premium, Shorts series for "story of a club" arcs, and later sponsorships from betting-free brands.
- **Risks:**
  - Player likeness: photoreal AI faces of real players trigger labels and possible likeness claims under YouTube's expanding likeness detection [snippet].
  - Club crests and league logos are banned in this repo's rules.
  - Using match footage gets a Content ID strike.
- **Gap:** Thai-language tactical and data storytelling. Most Thai football YouTube is talk or reaction.

### F7. Shoppable explainer and affiliate video

- **Data:**
  - TikTok Shop SEA GMV **doubled to $45.6B in 2025**, 71% of its $64.3B global total [snippet: TechNode / DealStreetAsia citing Momentum Works, Feb 2026].
  - Thailand's TikTok Shop GMV is estimated at $10-12B in 2025 [snippet: ContentGrip, estimate].
  - Thailand has more than **3M creators actively selling** [snippet: Thairath, Apr 2026].
  - SEA affiliate creators doubled YoY. Live GMV grew 136% and short-video GMV 95% [snippet: TikTok Newsroom, Oct 2025].
  - YouTube Shopping has **500K+ creators** [opened: Mohan letter]. Shopping thresholds are unchanged in 2027, and below-10M channels get "Shopping bonuses" [opened: YPP 2027 post].
- **Format angle:** "explain the science or history of a product category" knowledge Shorts with a product tag. This is the "knowledge-commerce" angle, not hard-sell live.
- **Risk:**
  - Thailand is live-commerce-first, so short video is crowded.
  - Trust erodes if the channel over-tags products.
  - Disclosure rules apply.
  - The TikTok Shop algorithm is a platform dependence.

### F8. AI virtual host / VTuber character

- **Data:**
  - **Neuro-sama** (an AI VTuber run by Vedal) became **Twitch's most-subscribed channel in Jan 2026**: about 162K-296K active subs depending on source, and a Hype Train record of level 123 [snippet: Tubefilter 5 Jan 2026; TechRadar; Dexerto].
  - **Bloo** (AI-assisted VTuber): about 2.5-2.8M subs, 700M+ views, $1M+ revenue [snippet: CNBC, Jul 2025; TheWrap].
  - YouTube plans "Shorts with your likeness" tools [opened: Mohan letter].
- **Fit:** a recurring Thai animated host, voiced with ElevenLabs and driven by HyperFrames, gives faceless knowledge and football channels an identity. This directly counters the "faceless = inauthentic" risk.
- **Risks:**
  - Building the character costs real effort.
  - Live AI interaction (the Neuro-sama model) needs an engineering stack.
  - Audiences dislike a voice that is obviously synthetic if quality is low.

---

## 3. Ranking by fit for this team in 2027

1. **F3 + F4: long-form for the TV screen.** The YPP 2027 rules push revenue toward long-form, and TV is the #1 screen.
2. **F1: episodic non-fiction Shorts series.** A new container with a 40% long-tail; Thai original IP is thin.
3. **F6: football without footage.** Avoids rights problems and the sampled numbers are strong.
4. **F5: multi-language tracks.** Cheap to add to everything; Thai → other languages is a gap the platform does not fill.
5. **F8: virtual host.** An identity layer that de-risks faceless channels.
6. **F2: character universe.** Highest upside and highest enforcement risk.
7. **F7: knowledge-commerce.** A revenue path below the 10M gate.

**Layer on everything:** interactive stickers (quiz/poll/Q&A/Add Yours; official, no usage data) [opened: blog.youtube, 7 Jul 2026].

## 4. Gaps and what to check

- Re-open the blocked primary sources (Sensor Tower SEA, Momentum Works, TheWrap/Owl & Co, Kapwing, 404 Media) once the hosts are allowed, and confirm the snippet figures.
- No Thai-specific data on Shorts series adoption or on Thai sleep/documentary channels. This needs a manual YouTube audit.
- The 10M Shorts gate goes live 1 Feb 2027. Watch for YouTube's details on the "milestone-based earnings" for smaller channels.
