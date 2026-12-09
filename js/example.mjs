// TikTok transcript of one or more videos as plain text.
// Usage: node example.mjs https://www.tiktok.com/@garyvee/video/7716623886049152269
import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN first: https://console.apify.com/settings/integrations');
    process.exit(1);
}

const urls = process.argv.slice(2).length ? process.argv.slice(2) : ['https://www.tiktok.com/@apifylife/video/7338085038258457889'];
const client = new ApifyClient({ token });
const run = await client.actor('lagenuina_agency/tiktok-transcript-scraper').call({ postURLs: urls });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const it of items) {
    if (it.transcriptAvailable) console.log(`# @${it.authorName} (${it.language}, ${it.wordCount} words)\n${it.transcript}\n`);
    else console.log(`# ${it.input}: ${it.error} - ${it.message}\n`);
}
