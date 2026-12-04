# B. Thai-side gap measurement: where Thai-language Shorts supply is thin relative to demand

Measured 2026-12-04. Method: YouTube search with the Shorts filter (`sp=EgIYAQ%3D%3D`). Thai uses `hl=th&gl=TH`, the same URL as `tools/yt_views.py`. Global uses `hl=en&gl=US`. Queries ran one at a time with 2 s sleeps. Script: `scratchpad/scripts/sample.py`, which uses the same parsing as yt_views.py but keeps every result on the first page (~20-40) rather than only the first 8, and computes these columns:
- **n**: Shorts parsed on page 1
- **top**: highest view count
- **med**: median views
- **>=100K / >=1M**: number of results at or above that view count

How to read it:
- A **gap** is high demand (big Thai outliers, or strong global numbers for the same format) combined with thin Thai supply (few Thai results >=100K, low Thai median, or top results that are dubbed or reuploaded foreign content rather than original Thai work).
- One page of search is a sample, not a census. Results change between runs: the same micro-drama query returned a top of 200K and then 180K a minute later.
- Some "Thai" results are not Thai-language, for example the Genshin top hit. Page titles were spot-checked.
- Kids queries partly failed to parse. Made-for-kids Shorts use a different renderer, and only one Thai kids query returned data.

## 1. Business case-story Shorts ("why brand X failed / how brand Y won")
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ทำไมแบรนด์ เจ๊ง | th | 19 | 540,000 (Foodpanda) | 1,200 | 1 | 0 |
| ธุรกิจล้มละลาย เพราะ | th | 23 | 430,000 (news clip, JKN) | 1,300 | 1 | 0 |
| กรณีศึกษาธุรกิจ | th | 32 | 120,000 | 247 | 1 | 0 |
| ประวัติแบรนด์ | th | 25 | 1,700,000 | 2,200 | 4 | 2 |
| เบื้องหลังแบรนด์ดัง | th | 21 | 83,000 | 1,000 | 0 | 0 |
| business case study | en | 40 | 5,900,000 | 12,000 | 10 | 2 |
| why this brand failed | en | 24 | 447,000 | 1,300 | 1 | 0 |
| brand history story | en | 25 | 3,100,000 | 508 | 2 | 1 |

**Verdict: BIG GAP.** Four of the five Thai queries have 0-1 results above 100K, and Thai medians are about 250-2,200. Single Thai hits (540K Foodpanda, 1.7M Thai brand story) show the demand is there. Global "business case study" has 10 of 40 results above 100K. Supply is the bottleneck: the Thai results are mostly talking heads and news clips, and there are almost no animated, story-driven case Shorts. This fits stock footage plus motion graphics with no logos (use generic product shots).

## 2. Faceless real-story / mini-documentary Shorts
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| เรื่องจริง ที่เกิดขึ้น | th | 23 | 27,000 | 1,300 | 0 | 0 |
| เรื่องเล่า สารคดี | th | 24 | 130,000 | 1,400 | 1 | 0 |
| คดีดัง เรื่องจริง | th | 24 | 1,100,000 | 1,200 | 4 | 1 |
| สารคดีสั้น | th | 25 | 7,800,000 ("เรื่องจริง ผู้ผลิตยาขยันคนแรกของไทย / สารคดีสั้น") | 2,000 | 1 | 1 |
| เรื่องจริง ชีวิตคน สารคดีสั้น | th | 25 | 7,800,000 (same video) | 1,700 | 2 | 1 |
| true story documentary short | en | 25 | 21,000,000 | 1,200 | 4 | 3 |
| real story you won't believe | en | 24 | 9,100,000 | 4,700 | 4 | 1 |

**Verdict: BIG GAP.** Thai demand is proven: a Thai "สารคดีสั้น" about a Thai brand founder reached 7.8M, and Thai true-crime reached 1.1M. Beyond those outliers there is little: Thai medians are 1-2K and the generic "เรื่องจริง" query has 0 results above 100K. The global format reaches 9-21M tops. A Thai-origin real-life story told as an archival-photo mini-documentary is the clearest under-supplied format. It also overlaps with #1, since the 7.8M video is a business-founder story.

## 3. Book summary / psychology explainers (added)
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| สรุปหนังสือ | th | 22 | 23,000 | 455 | 0 | 0 |
| book summary | en | 39 | 2,100,000 | 10,000 | 5 | 1 |
| จิตวิทยา ความรู้ | th | 39 | 2,200,000 | 1,300 | 5 | 1 |
| psychology facts | en | 25 | 1,400,000 | 33,000 | 6 | 1 |

**Verdict: GAP for animated book summaries.** Thai book-summary Shorts are nearly absent (0 above 100K, top 23K) while the English equivalents work. Psychology is roughly at parity on hits, but the Thai median is about 25x lower.

## 4. Money / tax / law explainers for Gen Z
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ภาษี มนุษย์เงินเดือน | th | 40 | 200,000 | 1,000 | 1 | 0 |
| กฎหมายน่ารู้ | th | 32 | 38,000 | 648 | 0 | 0 |
| วางแผนการเงิน วัยรุ่น | th | 31 | 1,000,000 ("เงินเดือน 8,000 บาท บริหารยังไง") | 447 | 4 | 1 |
| เงินเดือนแรก ต้องรู้ | th | 23 | 590,000 | 845 | 1 | 0 |
| ภาษีคริปโต ประกันสังคม อธิบาย | th | 24 | 6,900 | 253 | 0 | 0 |
| law explained | en | 24 | 66,000,000 ("Laws Every Kid Should Know") | 10,000 | 4 | 2 |
| money explained | en | 25 | 1,600,000 | 735 | 4 | 1 |
| personal finance tips gen z | en | 24 | 29,000 | 429 | 0 | 0 |

**Verdict: MEDIUM-HIGH GAP.** Thai law Shorts are lawyer talking heads with medians around 650, and 0 results above 100K. Specific salary scenarios break out (1M, 590K), which shows that concrete numbers in baht carry the format. Globally, "laws you didn't know" packaging reaches 66M. Risk: facts must be verified (tax rates change), so it suits the research.md workflow.

## 5. Data-viz / ranking / size-comparison animations
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| อันดับ ข้อมูล กราฟ | th | 23 | 83,000 (an Excel tutorial, not data-viz) | 550 | 0 | 0 |
| เปรียบเทียบขนาด | th | 23 | 2,000,000 | 1,200 | 3 | 1 |
| จัดอันดับ ประเทศ | th | 23 | 2,600,000 | 18,000 | 8 | 1 |
| size comparison | en | 25 | 11,000,000 | 44,000 | 8 | 1 |
| data visualization comparison | en | 25 | 5,700,000 | 582 | 2 | 1 |

**Verdict: MEDIUM GAP.** Thai list-style rankings exist (8 of 23 above 100K), but true animated data-viz (bar races, scale zooms, maps) in Thai is practically absent: the "กราฟ" query returns Excel tutorials. The Thailand-size-comparison Short went viral at 2M. Code-based motion graphics are a direct fit.

## 6. Sports stories without match footage (football channel)
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ตำนานนักเตะ | th | 23 | 11,000,000 | 44,000 | 9 | 2 |
| เรื่องจริงนักฟุตบอล | th | 28 | 4,200,000 | 25,000 | 9 | 2 |
| ชีวิตนักเตะ ก่อนดัง | th | 22 | 450,000 | 3,500 | 2 | 0 |
| สารคดีฟุตบอล | th | 39 | 3,500,000 | 1,300 | 6 | 4 |
| football player story | en | 30 | 23,000,000 | 259,000 | 18 | 10 |
| footballer sad story | en | 24 | 16,000,000 | 218,000 | 14 | 8 |
| แท็กติกฟุตบอล อธิบาย | th | 36 | 930,000 (a skills tip, not tactics) | 1,700 | 6 | 0 |
| football tactics explained | en | 38 | 122,000,000 | 132,000 | 20 | 11 |
| จัดอันดับ นักฟุตบอล สถิติ | th | 38 | 1,300,000 | 8,000-9,000 | 8 | 1 |
| football stats ranking animation | en | 25 | 1,100,000 | 1,200 | 1 | 1 |

**Verdict: player legend stories are CROWDED in Thai** (9 results above 100K, top 11M), though the Thai median of 25-44K is still 5-10x below the English 218-259K. **Animated tactics explainers are a BIG GAP:** the Thai query returns skill tips with a median of 1.7K, while the English equivalent has 20 of 38 above 100K and a top of 122M. A tactics board drawn in code needs no match footage. Stats rankings are already competitive in Thai, so not a gap.

## 7. Vertical micro-drama
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ละครสั้นแนวตั้ง | th | 25 | 180,000-200,000 (two runs) | 11,000 | 2 | 0 |
| ละครสั้น ตอนที่ 1 | th | 23 | 480,000 | 7,100 | 7 | 0 |
| ละครสั้น ตบหน้า สะใจ | th | 24 | 750,000 | 1,200 | 2 | 0 |
| ซีรีส์แนวตั้ง | th | 24 | 260,000 | 14,000 | 3 | 0 |
| ซีรีส์จีนแนวตั้ง พากย์ไทย | th | 25 | 2,300,000 | 59,000 | 10 | 2 |
| ดราม่าแนวตั้ง ซับไทย | th | 35 | 6,400,000 | 150,000 | 18 | 5 |
| short drama revenge | en | 35 | 41,000,000 | 111,000 | 19 | 5 |
| minidrama EP 1 | en | 25 | 683,000 | 227 | 1 | 0 |
| vertical micro drama | en | 25 | 3,000,000 | 5,100 | 2 | 1 |

**Verdict: DEMAND HIGH, ORIGINAL THAI SUPPLY THIN, but a poor fit for this team.** Dubbed or subtitled Chinese verticals dominate: 18 of 35 above 100K with a median of 150K, against Thai-original medians of 1-14K and no Thai original above 1M. The gap needs live actors, which this team does not have. See #8 for the AI version.

## 8. AI-animated mini series / AI drama
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| การ์ตูน AI ซีรีส์ | th | 25 | 7,200,000 | 23,000 | 8 | 6 |
| แอนิเมชั่น AI ไทย | th | 39 | 6,200,000 | 56,000 | 18 | 10 |
| ละครสั้น AI | th | 25 | 2,200,000 ("ละครAIผลไม้" fruit drama) | 5,300 | 2 | 1 |
| ai animated series | en | 24 | 14,000,000 | 23,000 | 5 | 1 |
| ai micro drama | en | 25 | 131,000 | 3,100 | 1 | 0 |

**Verdict: NOT A GAP. Thai is ahead of the English sample.** Thai AI animation already has 18 of 39 results above 100K and 10 above 1M. The Thai market has caught onto this: it is a crowded race, and "AI fruit drama" is a known Thai trend.

## 9. Game / anime lore explainers
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| zenless zone zero เนื้อเรื่อง | th | 24 | 790,000 | 15,000 | 7 | 0 |
| genshin lore ไทย | th | 24 | 11,000,000 (not Thai-language) | 51,000 | 7 | 2 |
| honkai star rail เนื้อเรื่อง สรุป | th | 23 | 260,000 | 80,000 | 7 | 0 |
| genshin lore | en | 24 | 500,000 | 4,700 | 3 | 0 |
| zenless zone zero lore | en | 24 | 623,000 | 45,000 | 5 | 0 |

**Verdict: HEALTHY NICHE, MODERATE SUPPLY.** The Thai HSR median of 80K is high. Many top hits are edits or fanservice rather than lore explainers. Demand is solid, and a Thai lore-explainer slot is open but small. Copyright: game assets are needed, so check publisher fan-content policies.

## 10. History what-if
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ถ้า ประวัติศาสตร์ เปลี่ยน | th | 39 | 6,100,000 | 1,700 | 8 | 6 |
| จะเกิดอะไรขึ้นถ้า | th | 24 | 2,700,000 | 22,000 | 7 | 1 |
| ประวัติศาสตร์ไทย เรื่องจริง | th | 37 | 4,500,000 | 18,000 | 15 | 8 |
| what if history | en | 24 | 1,300,000 | 33,000 | 7 | 1 |
| what would happen if | en | 25 | 8,000,000 | 26,000 | 10 | 7 |

**Verdict: NOT A GAP. Thai matches global.** Thai history is crowded (15 of 37 above 100K).

## 11. Science "try now" experiments
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| การทดลองวิทยาศาสตร์ ง่ายๆ | th | 40 | 12,000,000 | 19,000 | 6 | 3 |
| ทดลองทำที่บ้าน วิทยาศาสตร์ | th | 39 | 36,000,000 | 49,000 | 12 | 7 |
| science experiment at home | en | 40 | 203,000,000 | 1,400,000 | 29 | 22 |
| ทำไม ถึง เป็นแบบนี้ วิทยาศาสตร์ | th | 36 | 4,300,000 | 1,200 | 6 | 3 |
| why does this happen science | en | 25 | 4,000,000 | 1,100 | 1 | 1 |

**Verdict: LARGE MEDIAN GAP (19-49K vs 1.4M), but POOR FIT.** The format needs filmed experiments, and Thai viewers already watch non-verbal global videos. The "why does X happen" animated variant is at parity.

## 12. Kids edutainment (partial data)
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| การ์ตูนความรู้ สำหรับเด็ก | th | 20 | 3,800,000 | 3,000 | 5 | 2 |
| นิทานเด็ก สอนใจ / เรียนรู้ สำหรับเด็ก | th | not parsed (made-for-kids renderer) | | | | |
| kids learning | en | 10 | 510,000,000 | 11-33M | 9-10 | 9-10 |

**Verdict: INCONCLUSIVE.** The order-of-magnitude gap against global is real, but made-for-kids content has no comments and limited monetisation, and the format is far from this team's existing channels.

## 13. How things are made (factories)
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| โรงงานผลิต ขั้นตอน | th | 24 | 7,800,000 | 35,000 | 9 | 4 |
| กระบวนการผลิต ในโรงงาน | th | 40 | 3,100,000 | 14,000 | 8 | 3 |
| ผลิตยังไง | th | 25 | 2,900,000 (chip manufacturing) | 2,900 | 4 | 1 |
| how it's made factory | en | 25 | 9,400,000 | 76,000 | 12 | 5 |

**Verdict: SMALL GAP.** Thai supply exists, and Thai news channels film factory tours. A narrated Thai version of global factory processes (chips, EV batteries) using stock footage still has room.

## 14. Thai legends tied to real places
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| ตำนาน สถานที่จริง | th | 38 | 17,000,000 | 1,700 | 12 | 8 |
| ตำนานผี สถานที่จริง ไทย | th | 32 | 5,000,000 | 4,300 | 6 | 2 |
| urban legend real place | en | 24 | 71,000,000 | 1,300,000 | 20 | 14 |

**Verdict: MEDIUM GAP.** Thai has big outliers (17M) and 8 results above 1M, but the median is only 1.7K, against a global median of 1.3M. Many uploaders are chasing the format and few produce it well. Ghost content is already crowded; mystery or legend investigation with real-place stock footage and maps is less so.

## 15. AI-dubbed foreign documentaries / creator localization
| Query | lang | n | top | med | >=100K | >=1M |
|---|---|---|---|---|---|---|
| สารคดี พากย์ไทย | th | 32 | 2,900,000 | 1,700 | 6 | 3 |
| พากย์ไทย mrbeast | th | 24 | 3,100,000 | 140,000 | 14 | 3 |
| ไวรัลจีน พากย์ไทย | th | 35 | 2,200,000 | 5,000 | 9 | 1 |
| ai dubbed documentary | en | 25 | 1,100,000 | 343 | 2 | 2 |

**Verdict: DEMAND PROVEN, RIGHTS-BLOCKED.** The MrBeast Thai dub has a median of 140K. Dubbed content works in Thai, but dubbing other people's footage is a copyright problem. The legal route is licensing, or a Thai "remake" of public-domain or CC documentaries.

---

## Market data (Thailand)

Note: datareportal.com, nationthailand.com and relevantaudience.com could not be opened from this session because the sandbox network blocks those hosts. Every figure below is **snippet** level, taken from web-search result summaries, and should be verified before publishing.

| Metric | Figure | Source | Status |
|---|---|---|---|
| Internet users, Oct 2025 | 67.8M | DataReportal Digital 2026 Thailand https://datareportal.com/reports/digital-2026-thailand | snippet |
| Social media user identities, Oct 2025 | 56.6M (79.1% of population) | same | snippet |
| Internet users, late 2026 | 67.6M, 94.6% penetration | DataReportal Digital 2027 Thailand (published around Nov 2026) https://datareportal.com/reports/digital-2027-thailand | snippet |
| Social media identities, Oct 2026 | 70.3M (DataReportal flags this as possibly not unique people) | same | snippet |
| TikTok adult ad reach | 70.3M, +24.2% YoY (exceeds Thailand's 18+ population) | Digital 2027 via relevantaudience.com / Marketing Oops | snippet, secondary |
| YouTube ad reach | 48.2M (67.4% of population, 71.3% of internet users), +1.0M (+2.1%) YoY | Digital 2027 Thailand | snippet |
| Facebook ad reach | 50.7M, down 1.35M | Digital 2027 Thailand | snippet |
| Time on YouTube | 42 h 14 m per month per user (global 27 h 10 m); Thailand is YouTube's #2 most-engaged market | We Are Social / Meltwater Digital 2025 via The Star / Nation, Aug 2025 https://www.thestar.com.my/aseanplus/aseanplus-news/2025/08/11/thai-users-top-asia-and-rank-second-globally-for-tiktok-use-says-we-are-social | snippet |
| Time on TikTok | 37 h 40 m per month; Thailand is #2 globally for TikTok monthly use (more than 8 in 10 internet users) | same | snippet |
| News consumption | Short-form video (TikTok, YouTube Shorts, Reels) drives the Thai news landscape | Reuters Institute DNR 2026 Thailand https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/thailand | snippet |
| TikTok Southeast Asia GMV 2025 | US$45.6B, doubled YoY; Thailand named among the growth drivers | Momentum Works via TechNode, Feb 2026 https://technode.global/2026/02/11/tiktoks-southeast-asia-doubles-gmv-year-on-year-to-45-6b-in-2025/ | snippet |
| TikTok Shop Thailand GMV 2025 | Estimated US$10-12B; Q1 2025 GMV more than tripled YoY | Secondary blog citing Momentum Works (contentgrip.com) | snippet, unverified estimate |
| Thailand total e-commerce GMV 2025 | US$35.5B, +51.8% YoY | Momentum Works via DealStreetAsia https://www.dealstreetasia.com/stories/momentum-works-report-2025-479044 | snippet |
| Micro-drama apps | Thailand ranked #6 globally for vertical-series app downloads in H1 2025 (SocialPeta) | Nation Thailand https://www.nationthailand.com/business/economy/40068585 | snippet |
| Micro-drama apps | Thailand leads Southeast Asia in short-drama in-app revenue while ranking #3 in regional downloads (Sensor Tower via Bangkok Post); Southeast Asia is 32% of global micro-drama downloads | Sensor Tower State of Short Drama Apps 2026 https://sensortower.com/blog/state-of-short-drama-apps-2026-report ; seasia.co 2026-11-12 | snippet |
| Micro-drama apps | AIS: 9M customers use vertical-series apps monthly; AIS x ReelShort 5G package from 39 THB/month. Melolo growing in Thailand in 2026 | Nation Thailand / Sensor Tower | snippet |
| Creator economy | Thai creator/influencer market about 45B THB (2024); 9-11M creators (estimate) | Nation Thailand creator-economy articles https://www.nationthailand.com/news/general/40069207 | snippet |
| Creator economy | Projection of US$172B by 2030 (TikTok Shop / Accenture). The definition differs from the 45B THB figure, so do not compare the two | Thairath English https://en.thairath.co.th/money/tech_innovation/digital_transformation/2910428 | snippet |
| YouTube Thailand GDP/jobs (Oxford Economics) | **Not found.** Oxford Economics YouTube impact studies cover Indonesia, UK, US, Canada and Portugal, not Thailand | oxfordeconomics.com | n/a |

## Gap ranking (Thai supply thin vs demand, weighted by fit for an AI + motion-graphics + stock-footage studio)
1. Animated football tactics explainers: Thai median 1.7K, 0 Thai results above 1M; English 20 of 38 above 100K, top 122M.
2. Thai real-story mini-documentaries from archival photos: Thai "เรื่องจริง" query 0 above 100K, median 1-2K, yet a Thai สารคดีสั้น hit 7.8M; global top 21M.
3. Business case-story Shorts: 0-1 above 100K on 4 of 5 Thai queries, medians 250-2,200, single Thai hits of 540K-1.7M; English "business case study" 10 of 40 above 100K.
4. Animated book summaries: Thai 0 above 100K, top 23K; English top 2.1M.
5. Gen Z money/law explainers built on concrete baht scenarios: law query 0 above 100K, median 648; salary scenario Shorts break 590K-1M.
6. True animated data-viz / scale comparisons: the Thai "กราฟ" query returns no data-viz; Thai size-comparison went viral at 2M; English size comparison top 11M.
7. Real-place legends and mysteries: Thai median 1.7K vs global 1.3M, but Thai outliers reach 17M.
Not gaps: AI-animated series (Thai 18 of 39 above 100K), history what-if, football legend stories (crowded), stats rankings.
Demand without fit: original Thai micro-drama (needs actors; dubbed Chinese dominates at a 150K median), science experiments (needs filming), kids content (made-for-kids limits), dubbing foreign content (rights).
