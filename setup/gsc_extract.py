#!/usr/bin/env python3
"""
SEO OS — Extraction Google Search Console (service account)
Usage:
  python setup/gsc_extract.py --site https://tondomaine.fr --days 28
  python setup/gsc_extract.py --site https://tondomaine.fr --months 16   # tendances longues

Prérequis:
  pip install google-api-python-client google-auth
  setup/gsc-credentials.json = clé du service account (ajouté en utilisateur GSC)
"""
import argparse, json, csv, os
from datetime import date, timedelta
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
CREDS = os.path.join(os.path.dirname(__file__), "gsc-credentials.json")
ROW_LIMIT = 25000


def client():
    creds = service_account.Credentials.from_service_account_file(CREDS, scopes=SCOPES)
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
    lag = 2  # GSC a ~2 jours de latence
    end = today - timedelta(days=lag)
    outdir = f"data/gsc/{today.isoformat()}"

    if args.months:
        start = end - timedelta(days=args.months * 30)
        print(f"Tendances {args.months} mois: {start} -> {end}")
        save(query(svc, args.site, start, end, ["date", "query"]), outdir, "monthly_trends", ["date", "query"])
        return

    # Période courante + période précédente (comparaison à périmètre constant)
    cur_start = end - timedelta(days=args.days - 1)
    prev_end = cur_start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=args.days - 1)

    for label, s, e in [("current", cur_start, end), ("previous", prev_start, prev_end)]:
        print(f"Période {label}: {s} -> {e}")
        save(query(svc, args.site, s, e, ["query"]), outdir, f"{label}_queries", ["query"])
        save(query(svc, args.site, s, e, ["page"]), outdir, f"{label}_pages", ["page"])
        save(query(svc, args.site, s, e, ["query", "page"]), outdir, f"{label}_query_page", ["query", "page"])

    save(query(svc, args.site, cur_start, end, ["device"]), outdir, "current_devices", ["device"])

    # AI Overviews (searchAppearance) — disponible selon les propriétés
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
