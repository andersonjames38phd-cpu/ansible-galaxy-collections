# Ansible Galaxy Scraper: Collections, Downloads and Modules

[![Apify Actor](https://img.shields.io/badge/Apify-Actor-blue?logo=apify)](https://apify.com/Turboextract/ansible-galaxy-collections)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Pricing](https://img.shields.io/badge/pricing-%240.0005%20per%20collection-brightgreen)](#pricing)

**Export Ansible collections from Ansible Galaxy with namespace, latest version, total downloads, description, tags, license, required Ansible version, dependencies, module, role and plugin counts, authors, release dates, repository, docs and issue tracker.** Search by keyword, namespace or tag, or list the most downloaded collections. No API key.

Ansible Galaxy has 4,751 collections. amazon.aws leads the cloud ones with 97 million downloads and 141 modules.

**Try it now →** [apify.com/Turboextract/ansible-galaxy-collections](https://apify.com/Turboextract/ansible-galaxy-collections)

---

## Why this exists

- Galaxy search does not sort by downloads.
- License, module counts and links sit on each release page.
- Vendor collections are spread across many namespaces.
- Automation teams need collection metadata and downloads in one sheet.

---

## Who this is for

- **DevOps and platform engineers** comparing collections before they automate
- **Network and cloud vendors** tracking their collections and competitors
- **Security teams** checking which collections are signed, deprecated or stale
- **Developer tool companies** mapping the automation ecosystem
- **Researchers** studying infrastructure as code

---

## What you get

```json
{
  "fqcn": "amazon.aws",
  "namespace": "amazon",
  "name": "aws",
  "version": "12.1.0",
  "description": "A variety of Ansible content to help automate the management of AWS services.",
  "downloads": 97040713,
  "tags": ["amazon", "aws", "cloud"],
  "requiresAnsible": ">=2.18.0",
  "modules": 141,
  "plugins": 12,
  "lastRelease": "2026-11-04",
  "created": "2023-05-08",
  "repository": "https://github.com/ansible-collections/amazon.aws",
  "installCommand": "ansible-galaxy collection install amazon.aws",
  "url": "https://galaxy.ansible.com/ui/repo/published/amazon/aws/"
}
```

The sample is shortened. Rows also include license, dependencies, roles, content counts by type, authors, signed and deprecated flags, docs, homepage and issues.

---

## How it works

```mermaid
flowchart LR
    A[Search, namespace or tag] --> B[Galaxy search API]
    B --> C[Collection index with downloads]
    C --> D[Release details]
    D --> E[Rows]
```

---

## Quick start

1. Click **Try for free**.
2. Add **Search** words, like `kubernetes`, a **Namespace**, like `cisco`, or a **Tag**, like `networking`.
3. Leave everything empty for the most downloaded collections.
4. Click **Start**, then export to CSV, JSON, Excel or Google Sheets.

### API

```bash
curl -X POST "https://api.apify.com/v2/acts/Turboextract~ansible-galaxy-collections/run-sync-get-dataset-items?token=YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"namespaces": ["community"], "maxResults": 100}'
```

### Python

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_TOKEN")
run = client.actor("Turboextract/ansible-galaxy-collections").call(run_input={"searchQueries": ["docker"]})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["fqcn"], row["downloads"], row["modules"])
```

---

## Input fields

| Field | Default | What it does |
|---|---|---|
| `searchQueries` | aws | Words to search collections |
| `namespaces` | – | Every collection of a publisher |
| `tags` | – | Collection tags, like cloud or security |
| `sort` | downloads | Most downloaded, newest or Galaxy order |
| `includeDetails` | true | License, authors, module counts and links |
| `includeDeprecated` | false | Also include deprecated collections |
| `minDownloads` | 0 | Skip collections with fewer downloads |
| `updatedWithinDays` | 0 | Only collections released in the last N days |
| `maxResults` | 50 | Total cap per run |

---

## Pricing

**$0.0005 per collection delivered.** 1,000 collections cost $0.50.

| Option | 1,000 collections |
|---|---|
| **Ansible Galaxy Scraper** | **$0.50** |
| Writing your own API client | hours |
| Copying from galaxy.ansible.com by hand | days |

---

## Common use cases

- **Collection choice**: downloads, modules and release dates side by side
- **Vendor tracking**: every collection from cisco, fortinet or amazon
- **Stale content checks**: collections with no release in a year
- **Release monitoring**: new collection releases, daily
- **Datasets**: automation ecosystem metadata for research or AI

---

## Tips for best results

- Leave **Search** empty and set **Sort** to `Newest releases` for a daily feed of new releases.
- Use **Namespaces** for a complete list of a publisher's collections.
- Turn off **Include details** for a faster list without license and module counts.

---

## Pairs well with

- [Terraform Registry](https://apify.com/Turboextract/terraform-registry): Terraform providers and modules
- [Artifact Hub Packages](https://apify.com/Turboextract/artifact-hub-packages): Helm charts and operators
- [Docker Hub Images](https://apify.com/Turboextract/docker-hub-images): container images with pulls

---

## FAQ

**Do I need a key?** No. The actor uses the public Ansible Galaxy API.

**Does it cover roles?** It covers collections, the current way to share Ansible content. Roles inside collections are counted.

**Does it include author emails?** No. The actor keeps names and drops every email address.

**What does signed mean?** The release has a signature on Galaxy, so you can verify it on install.

**How fresh is the data?** Live. New releases show up within minutes.

---

## SEO keywords

Ansible Galaxy scraper, Ansible collections list, Ansible Galaxy API export, Ansible collection downloads, Ansible modules dataset, infrastructure as code packages, Ansible namespace collections, Galaxy collection search

---

## Support

- Actor page: https://apify.com/Turboextract/ansible-galaxy-collections
- Issues and questions: open an issue in this repo
- Community Discord: https://discord.gg/8SrXSCpvgj

Built and maintained by [Turboextract](https://apify.com/Turboextract) on the Apify platform.

---

## License

The documentation and examples in this repository are MIT licensed. The actor itself runs on the Apify platform.
