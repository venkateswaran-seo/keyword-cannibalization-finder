"""
Keyword Cannibalization Finder
Finds queries where multiple URLs compete using Google Search Console API.
No API keys or client data included. Add your own OAuth credentials locally.
Author: Venkateswaran C
"""

import pandas as pd
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]

def get_gsc_service(client_secret_file="client_secret.json"):
    flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES)
    credentials = flow.run_local_server(port=0)
    return build("searchconsole", "v1", credentials=credentials)

def fetch_query_page_data(service, site_url, start_date, end_date, row_limit=25000):
    request = {
        "startDate": start_date,
        "endDate": end_date,
        "dimensions": ["query", "page"],
        "rowLimit": row_limit,
    }
    response = service.searchanalytics().query(siteUrl=site_url, body=request).execute()
    rows = []
    for row in response.get("rows", []):
        rows.append({
            "query": row["keys"][0],
            "page": row["keys"][1],
            "clicks": row.get("clicks", 0),
            "impressions": row.get("impressions", 0),
            "ctr": row.get("ctr", 0),
            "position": row.get("position", 0),
        })
    return pd.DataFrame(rows)

def find_cannibalization(df, min_impressions=50):
    grouped = df.groupby("query").agg(
        url_count=("page", "nunique"),
        total_clicks=("clicks", "sum"),
        total_impressions=("impressions", "sum"),
    ).reset_index()

    competing_queries = grouped[
        (grouped["url_count"] >= 2) &
        (grouped["total_impressions"] >= min_impressions)
    ]

    result = df.merge(competing_queries, on="query", how="inner")
    result["impression_share_pct"] = (
        result["impressions"] / result["total_impressions"] * 100
    ).round(1)
    result["click_share_pct"] = (
        result["clicks"] / result["total_clicks"].replace(0, pd.NA) * 100
    ).fillna(0).round(1)

    result = result.sort_values(
        ["total_impressions", "query", "impressions"],
        ascending=[False, True, False]
    )
    return result

def recommend_action(group):
    top_share = group["impression_share_pct"].max()
    if top_share >= 80:
        return "Clear owner exists, support owner with internal links"
    if top_share >= 50:
        return "Weak owner, strengthen primary URL and adjust competing page intent"
    return "No clear owner, consolidate or assign one primary URL per intent"

if __name__ == "__main__":
    SITE_URL = "https://example.com/"  # Replace with your verified GSC property
    service = get_gsc_service()

    data = fetch_query_page_data(service, SITE_URL, "2026-09-19", "2026-12-17")
    result = find_cannibalization(data)

    result.to_csv("cannibalization_report.csv", index=False)
    print(f"Competing query-page rows found: {len(result)}")
    print(result.head(30).to_string(index=False))
