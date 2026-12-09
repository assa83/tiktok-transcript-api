"""Download TikTok transcripts (videos or whole profiles) to text + SRT files and one CSV.

Usage:
  python example.py https://www.tiktok.com/@garyvee/video/7716623886049152269
  python example.py --profile garyvee --max 10
  python example.py --profile nasa --after 2026-12-01
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient

ACTOR = "lagenuina_agency/tiktok-transcript-scraper"
TOKEN = os.environ.get("APIFY_TOKEN")
if not TOKEN:
    sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("urls", nargs="*", help="TikTok video URLs or vm./vt. short links")
    p.add_argument("--profile", nargs="+", default=[], help="@usernames or profile URLs: transcribe their newest videos")
    p.add_argument("--max", type=int, default=10, help="max videos per profile")
    p.add_argument("--after", help="only videos posted after this date (YYYY-MM-DD)")
    p.add_argument("--out", default="transcripts", help="output folder")
    a = p.parse_args()
    if not a.urls and not a.profile:
        p.error("pass at least one video URL or --profile")

    run_input = {"postURLs": a.urls, "profiles": a.profile, "maxVideosPerProfile": a.max, "includeSrt": True}
    if a.after:
        run_input["postedAfter"] = a.after
    client = ApifyClient(TOKEN)
    run = client.actor(ACTOR).call(run_input=run_input)
    items = client.dataset(run["defaultDatasetId"]).list_items().items

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "transcripts.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "author", "posted", "views", "language", "words", "url", "error"])
        for it in items:
            w.writerow([it.get("id"), it.get("authorName"), it.get("createTimeISO"), it.get("playCount"),
                        it.get("language"), it.get("wordCount"), it.get("url"), it.get("error", "")])
            if it.get("transcriptAvailable"):
                name = f"{it.get('authorName')}_{it['id']}"
                with open(os.path.join(a.out, name + ".txt"), "w", encoding="utf-8") as t:
                    t.write(f"{it['url']}\n{it.get('text') or ''}\n\n{it['transcript']}\n")
                with open(os.path.join(a.out, name + ".srt"), "w", encoding="utf-8") as t:
                    t.write(it["srt"])
    ok = sum(1 for it in items if it.get("transcriptAvailable"))
    print(f"{ok} transcript(s), {len(items) - ok} without speech/failed (not charged) -> {a.out}/")


if __name__ == "__main__":
    main()
