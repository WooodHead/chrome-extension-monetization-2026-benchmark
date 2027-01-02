# Chrome Extension Monetization 2026 Benchmark

Category-level monetization and 10k+ user distribution across **350,377** Chrome Web Store extensions (themes excluded), captured **December 25, 2026**.

- **Interactive web filter & CSV download:** https://audit.windtask.com/chrome-extensions
- **Custom 25-competitor pricing & review pack ($20 one-time):** https://audit.windtask.com/chrome-extensions#order
- **Stripe vs MoR payment fee calculator (2026):** https://audit.windtask.com/payment-fees

## Key Findings

- **Overall IAP adoption**: **28,411 / 350,377** extensions (**8.11%**) list in-app purchases.
- **10k+ user tier**: **7,467** extensions (**2.13%**) reach 10,000+ users; **584** of them (**7.82%**) use in-app purchases.
- **Highest monetization categories**:
  - `productivity/communication`: **13.16%** IAP overall (**17.44%** among 10k+ extensions)
  - `productivity/education`: **10.29%** IAP overall (**13.66%** among 10k+)
  - `lifestyle/social`: **10.12%** IAP overall (**11.63%** among 10k+)
  - `productivity/workflow`: **10.11%** IAP overall (**6.70%** among 10k+)
- **Lowest monetization categories**: `lifestyle/fun` (**1.61%**), `lifestyle/games` (**2.03%**), `make_chrome_yours/functionality` (**3.18%**), and `lifestyle/news` (**3.73%**).

## All 18 Extension Categories

| Category | Total Extensions | With IAP | IAP % | 10k+ Users | 10k+ Share | 10k+ & IAP | 10k+ IAP % |
|---|---:|---:|---:|---:|---:|---:|---:|
| `productivity/communication` | 9,435 | 1,242 | 13.16% | 86 | 0.91% | 15 | 17.44% |
| `productivity/education` | 15,766 | 1,622 | 10.29% | 183 | 1.16% | 25 | 13.66% |
| `lifestyle/social` | 8,883 | 899 | 10.12% | 344 | 3.87% | 40 | 11.63% |
| `productivity/workflow` | 58,271 | 5,891 | 10.11% | 2,269 | 3.89% | 152 | 6.70% |
| `productivity/tools` | 138,408 | 13,071 | 9.44% | 1,877 | 1.36% | 210 | 11.19% |
| `make_chrome_yours/privacy` | 8,315 | 713 | 8.57% | 204 | 2.45% | 22 | 10.78% |
| `lifestyle/shopping` | 11,617 | 880 | 7.58% | 297 | 2.56% | 11 | 3.70% |
| `lifestyle/well_being` | 3,705 | 236 | 6.37% | 25 | 0.67% | 3 | 12.00% |
| `lifestyle/household` | 840 | 48 | 5.71% | 3 | 0.36% | 0 | 0.00% |
| `productivity/developer` | 35,016 | 1,821 | 5.20% | 673 | 1.92% | 32 | 4.75% |
| `lifestyle/travel` | 1,212 | 63 | 5.20% | 8 | 0.66% | 0 | 0.00% |
| `lifestyle/art` | 4,474 | 232 | 5.19% | 77 | 1.72% | 6 | 7.79% |
| `lifestyle/entertainment` | 8,934 | 436 | 4.88% | 152 | 1.70% | 13 | 8.55% |
| `make_chrome_yours/accessibility` | 9,434 | 380 | 4.03% | 489 | 5.18% | 23 | 4.70% |
| `lifestyle/news` | 2,037 | 76 | 3.73% | 36 | 1.77% | 1 | 2.78% |
| `make_chrome_yours/functionality` | 13,588 | 432 | 3.18% | 235 | 1.73% | 17 | 7.23% |
| `lifestyle/games` | 9,459 | 192 | 2.03% | 160 | 1.69% | 2 | 1.25% |
| `lifestyle/fun` | 10,983 | 177 | 1.61% | 349 | 3.18% | 12 | 3.44% |

## Data Notes

- Snapshot covers **Chrome Web Store extensions only** (`extensionType=1`, excluding ~80k themes).
- Counts reflect store-declared `hasInAppPurchases` metadata. Extensions that monetize purely via external SaaS logins without declaring in-app purchases are not counted under IAP.
- User counts are rounded buckets reported by the Chrome Web Store.

## Quick CLI

Requires Python 3 standard library only (zero external packages).

```bash
# List all 18 categories sorted by IAP rate
python3 scripts/score_category.py

# Filter by minimum IAP %
python3 scripts/score_category.py --min-iap 8.0

# Inspect a specific category
python3 scripts/score_category.py communication
```

## Related Resources & Companion Benchmarks

- Custom competitor pricing teardowns & 2026 SaaS pricing CSV sample: [TeardownDesk Pricing Data](https://audit.windtask.com/pricing-data)
- Free AI API credits & low-cost VPS cost comparison: [FreeStack](https://credits.windsail.link)
- Companion open MIT benchmark repositories:
  - [`indie-saas-pricing-benchmark-2026`](https://github.com/WooodHead/indie-saas-pricing-benchmark-2026) — SaaS pricing percentiles & 12 functional need-tag groups
  - [`saas-payment-stack-benchmark-2026`](https://github.com/WooodHead/saas-payment-stack-benchmark-2026) — Payment processor adoption & fee calculator CLI
  - [`saas-growth-channels-2026-benchmark`](https://github.com/WooodHead/saas-growth-channels-2026-benchmark) — 9 distribution channels across 31,294 software products
  - [`saas-free-tier-and-trial-benchmark-2026`](https://github.com/WooodHead/saas-free-tier-and-trial-benchmark-2026) — 24-category free-tier vs free-trial vs quote-only data
  - [`free-llm-api-and-vps-2026-benchmark`](https://github.com/WooodHead/free-llm-api-and-vps-2026-benchmark) — Free LLM API tiers & monthly VPS deployment scenarios

## License

MIT — free to use, modify, and cite with attribution.

## Live Data APIs & Remote MCP

- **MarketScope Remote MCP (2 free calls/day, no key)**: `claude mcp add --transport http marketscope https://marketscope.windseed.app/mcp` — query 310k Chrome extensions, 5.3M iOS apps, 2.57M Android apps, 475k+ digital products (52 stores) & 31.6k SaaS pricing pages ([docs & $19 credit pack / $19/mo](https://marketscope.windseed.app/#pricing))
- **Remote MCP (free, no key)**: `https://mcp.windtask.com/mcp` ([docs](https://mcp.windtask.com/))
- **Bulk Pay-Per-Event APIs (Apify Store)**:
  - [Chrome Web Store Scraper (310k+ Extensions, $1.50/1K)](https://apify.com/windseed/chrome-web-store-intelligence)
  - [Apple App Store Scraper (5.3M Apps, $1.50/1K)](https://apify.com/windseed/apple-app-store-intelligence)
  - [Google Play Scraper (2.5M+ Apps, $1.20/1K)](https://apify.com/windseed/google-play-store-intelligence)
- **Instant Datasets & Audit Packs (Dodo Payments)**: [300 Paid Chrome & iOS Niches Database ($9)](https://windseed.app/app-niches-database?from=chrome-ext-benchmark) · [165-Check SEO & Email Audit Pack ($29)](https://audit.windtask.com/email-deliverability)

> **Partner Disclosure:** Links below use tracked referral redirects on `windseed.app/go/`. We may earn a commission if you upgrade, at no extra cost to you.

- [Firecrawl — 10% off paid plans](https://windseed.app/go/firecrawl?from=chrome-ext-benchmark&surface=github&placement=readme) — turn store pages, pricing sheets, and user docs into clean structured data.
- [Flare — 10-day free trial](https://windseed.app/go/flare?from=chrome-ext-benchmark&surface=github&placement=readme) — track extension backend API and billing webhook errors in real time.
- [Mailcoach — Pay per email sent](https://windseed.app/go/mailcoach?from=chrome-ext-benchmark&surface=github&placement=readme) — deliver onboarding emails, receipts, and renewal reminders without per-subscriber tiers.
