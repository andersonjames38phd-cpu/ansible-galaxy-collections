// Ansible Galaxy Scraper - Node.js example
// npm install apify-client
// APIFY_TOKEN=your_token node node.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

// Docker collections
const run = await client.actor('Turboextract/ansible-galaxy-collections').call({
    "searchQueries": [
        "docker"
    ]
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.fqcn, item.version, item.downloads);
}
