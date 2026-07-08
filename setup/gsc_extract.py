#!/usr/bin/env python3
"""
SEO OS — Extraction Google Search Console (OAuth "application de bureau")

Usage:
  python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr--days 28
  python setup/gsc_extract.py --site https://www.dormakaba.com/fr-fr--months 16

Prérequis:
  pip install google-api-python-client google-auth-oauthlib google-auth
  setup/gsc-oauth-client.json = ID client OAuth "Application de bureau"
  setup/gsc-token.json = token généré une fois en local (persistant)
"""
import argparse, json, csv, os
from datetime import date, timedelta
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
BASE = os.path.dirname(os.path.abspath(__file__))
CLIENT_SECRET = os.path.join(BASE, "gsc-oauth-client.json")
TOKEN_FILE = os.path.join(BASE, "gsc-token.json")
ROW_LIMIT = 25000


def client():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            with open(TOKEN_FILE, "w") as f:
                f.write(creds.to_json())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
            creds = flow.run_local_server(port=0)
            with open(TOKEN_FILE, "w") as f:
                f.write(creds.to_json())
    return build("searchconsole", "v1", credentials=creds)


def query(svc, site, start, end, dimensions, filters=None, search_type="web"):
    rows, start_row = [], 0
    while True:
        body = {
            "startDate": str(start), "endDate": str(end),
            "dimensions": dimensions, "rowLimit": ROW_LIMIT, "startRow": start_row,
            "type": search_type,
        }
        if filters:
            body["dimensionFilterGroups"] = [{"filters": filters}]
        resp = svc.searchanalytics().query(siteUrl=site, body=body).execute()
        batch = resp.get("rows", [])
        rows.extend(batch)
        if len(batch) < ROW_LIMIT:
            break
        start_row += ROW_LIMIT
    return rows


def save(rows, outdir, name, dimensions):
    os.makedirs(outdir, exist_ok=True)
    with open(f"{outdir}/{name}.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False)
    with open(f"{outdir}/{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(dimensions + ["clicks", "impressions", "ctr", "position"])
        for r in rows:
            w.writerow(r["keys"] + [r["clicks"], r["impressions"], round(r["ctr"], 4), round(r["position"], 1)])
    print(f"  {name}: {len(rows)} lignes")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True)
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--months", type=int, default=0, help="Si >0, extraction mensuelle longue durée")
    args = ap.parse_args()

    svc = client()
    today = date.today()
    lag = 2
    end = today - timedelta(days=lag)
    outdir = f"data/gsc/{today.isoformat()}"

    if args.months:
        start = end - timedelta(days=args.months * 30)
        print(f"Tendances {args.months} mois: {start} -> {end}")
        save(query(svc, args.site, start, end, ["date", "query"]), outdir, "monthly_trends", ["date", "query"])
        return

    cur_start = end - timedelta(days=args.days - 1)
    prev_end = cur_start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=args.days - 1)

    for label, s, e in [("current", cur_start, end), ("previous", prev_start, prev_end)]:
        print(f"Période {label}: {s} -> {e}")
        save(query(svc, args.site, s, e, ["query"]), outdir, f"{label}_queries", ["query"])
        save(query(svc, args.site, s, e, ["page"]), outdir, f"{label}_pages", ["page"])
        save(query(svc, args.site, s, e, ["query", "page"]), outdir, f"{label}_query_page", ["query", "page"])

    save(query(svc, args.site, cur_start, end, ["device"]), outdir, "current_devices", ["device"])

    try:
        rows = query(svc, args.site, cur_start, end, ["searchAppearance"])
        save(rows, outdir, "search_appearance", ["searchAppearance"])
    except Exception as e:
        print(f"  searchAppearance indisponible: {e}")

    meta = {"site": args.site, "extracted": today.isoformat(),
            "current": [str(cur_start), str(end)], "previous": [str(prev_start), str(prev_end)]}
    with open(f"{outdir}/meta.json", "w") as f:
        json.dump(meta, f)
    print(f"Snapshot complet dans {outdir}/")


if __name__ == "__main__":
    main()
