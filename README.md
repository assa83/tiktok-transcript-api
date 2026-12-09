# TikTok Transcript API in Python and JavaScript – working example

Turn **TikTok videos into text**: get the **transcript / captions / subtitles** of any TikTok video or of the newest videos of whole **profiles**, as clean text, timestamped segments, **SRT** or **VTT**, from Python, JavaScript, n8n or any AI agent (MCP). Schedule it as a **monitor** to get only the new videos of the creators you follow.

Powered by the [TikTok Transcript Scraper & Monitor](https://apify.com/lagenuina_agency/tiktok-transcript-scraper) actor on Apify. No TikTok account, no login, no speech-to-text bill: it reads the captions TikTok itself generates.

## Example output (real result, shortened)

```json
{
  "url": "https://www.tiktok.com/@garyvee/video/7716623886049152269",
  "authorName": "garyvee",
  "createTimeISO": "2026-12-07T21:00:00.000Z",
  "playCount": 74400,
  "transcriptAvailable": true,
  "language": "eng-US",
  "captionSource": "ASR",
  "transcript": "Go donate five hours to a retirement home. Go literally Google chat GPT retirement homes around me call. ...",
  "wordCount": 154,
  "segments": [{ "start": 0, "end": 2.62, "text": "Go donate five hours to a retirement home." }]
}
```

## Quickstart (3 steps)

1. Create a free Apify account and copy your API token from [Settings → Integrations](https://console.apify.com/settings/integrations).
2. Put it in an environment variable (never in code): `export APIFY_TOKEN=your_token`
3. Run the example:

```bash
pip install -r python/requirements.txt
python python/example.py https://www.tiktok.com/@garyvee/video/7716623886049152269
python python/example.py --profile garyvee nasa --max 10 --after 2026-12-01
```

It writes one `.txt` and one `.srt` per video plus `transcripts.csv` into `./transcripts/`.

JavaScript: `cd js && npm install && node example.mjs https://www.tiktok.com/@apifylife/video/7338085038258457889`

## Examples

**Python** (`pip install "apify-client<2"`)

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("lagenuina_agency/tiktok-transcript-scraper").call(run_input={
    "postURLs": ["https://www.tiktok.com/@apifylife/video/7338085038258457889"],
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item.get("transcript") or item["message"])
```

**JavaScript / Node.js** (`npm install apify-client`)

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('lagenuina_agency/tiktok-transcript-scraper').call({ profiles: ['garyvee'], maxVideosPerProfile: 5 });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.map((it) => it.transcript));
```

**cURL / any language** – one HTTP call, results in the response:

```bash
curl -X POST "https://api.apify.com/v2/acts/lagenuina_agency~tiktok-transcript-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"postURLs": ["https://www.tiktok.com/@apifylife/video/7338085038258457889"], "includeSrt": true}'
```

Main inputs: `postURLs` (video URLs, vm./vt. short links), `profiles` (@usernames or profile URLs), `maxVideosPerProfile`, `postedAfter`, `onlyNew` + `monitorStoreName` (monitor), `captionLanguage`, `includeSrt`, `includeVtt`. Input names of the other popular TikTok transcript actors (`videos`, `videoUrl`, `usernames`…) are accepted too. All fields are documented on the [actor page](https://apify.com/lagenuina_agency/tiktok-transcript-scraper) (Input tab).

## n8n workflow (daily creator monitor)

[`n8n/workflow.json`](n8n/workflow.json): every day 08:00 → only the **new** videos of @garyvee and @nasa since the last run (`onlyNew`) → one row per video with speech (author, date, URL, views, language, words, transcript) → append to Google Sheets.

1. In n8n: **Workflows → Import from File** and pick `n8n/workflow.json`.
2. Create a **Header Auth** credential named `Apify API token` with name `Authorization` and value `Bearer <your token>`, and select it in the *Run Apify actor* node.
3. Edit the JSON body (your creators), set your Google Sheet ID and activate.

The `run-sync-get-dataset-items` endpoint waits up to 300 s; for bigger runs use `/runs` plus a webhook.

## Use with AI agents (MCP)

Give Claude, ChatGPT, Cursor or any MCP client this actor as a tool, then ask *"summarise this TikTok: <url>"* or *"what did @garyvee talk about this week?"*:

```json
{
  "mcpServers": {
    "tiktok-transcript-scraper": {
      "url": "https://mcp.apify.com/?actors=lagenuina_agency/tiktok-transcript-scraper"
    }
  }
}
```

Sign in with Apify OAuth when asked, or send `Authorization: Bearer <APIFY_TOKEN>`.

## Pricing

Pay per transcript, platform usage and proxies included, no start fee:

| Apify plan | Per 1,000 transcripts |
|---|---|
| Free | $0.80 |
| Bronze | $0.70 |
| Silver | $0.60 |
| Gold, Platinum, Diamond | $0.50 |

Videos without speech or captions (music-only, slideshows), private, deleted or failed videos are free. See [lagenuina_agency/tiktok-transcript-scraper](https://apify.com/lagenuina_agency/tiktok-transcript-scraper).

## More tools from Quelli di Carne Genuina

- **Ad intelligence:** [Google Ads Transparency](https://github.com/assa83/google-ads-transparency-api) · [Meta Ad Library](https://github.com/assa83/facebook-ad-library-api) · [TikTok Top Ads](https://github.com/assa83/tiktok-top-ads-api) · [LinkedIn Ad Library](https://github.com/assa83/linkedin-ad-library-api)
- **Competitor & SEO research:** [Similarweb traffic](https://github.com/assa83/similarweb-traffic-api) · [Google Trends](https://github.com/assa83/google-trends-api-python) · [Google Play](https://github.com/assa83/google-play-scraper-api)
- **Travel prices:** [Google Hotels](https://github.com/assa83/google-hotels-prices-api) · [Google Flights](https://github.com/assa83/google-flights-api)
- **Retail prices:** [Woolworths & Coles](https://github.com/assa83/australian-supermarket-prices-api)
- **Content & social data:** [YouTube transcripts](https://github.com/assa83/youtube-transcript-scraper-api) · [YouTube comments](https://github.com/assa83/youtube-comments-api) · [Threads](https://github.com/assa83/threads-scraper-api) · [Medium](https://github.com/assa83/medium-scraper-api) · [Likee](https://github.com/assa83/likee-scraper-api)

All actors: [apify.com/lagenuina_agency](https://apify.com/lagenuina_agency) · Tutorials: [assa83.github.io](https://assa83.github.io)

## Disclaimer

Independent, not affiliated with or endorsed by TikTok or ByteDance. It reads only publicly available captions. Use it in line with copyright, the applicable terms and laws.

## License

[MIT](LICENSE) © Quelli di Carne Genuina
