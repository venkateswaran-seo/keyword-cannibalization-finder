# Keyword Cannibalization Finder

Python SEO automation tool that finds search queries where multiple URLs from the same website compete against each other in Google Search Console data.

## Problem

When a blog, category page and product page all rank for the same commercial query, clicks and authority split across URLs. Google gets confused about the primary page, and revenue pages lose traffic to informational pages.

## What This Tool Does

- Pulls query + page data from Google Search Console API
- Groups data by query
- Finds queries with 2 or more ranking URLs
- Calculates impression share and click share per URL
- Flags the likely owner URL and competing URLs
- Exports a prioritized CSV with recommended action

## Method

1. Fetch query-page clicks, impressions, CTR and position
2. Group by query using pandas
3. Count URLs per query and total impressions
4. Calculate share percentage for each URL
5. Sort by total impressions to prioritize business impact

## Output Columns

Query | Page | Clicks | Impressions | CTR | Position | Impression Share % | URL Count | Recommended Action

## Recommended Actions

- One primary owner per intent: keep strongest URL, support it with internal links
- Blog owning commercial query: add blog-to-product internal links, adjust blog title intent
- Duplicate product/category pages: consolidate with canonical or 301 redirect
- Thin competing page: merge content into primary page

## Tech Stack

Python | Google Colab | Google Search Console API | pandas

## Safety Note

No API keys, OAuth secrets or client data are included. Users must add their own credentials locally.

## Author

Venkateswaran C - SEO Specialist  
LinkedIn: https://www.linkedin.com/in/venkates-waran-seo
