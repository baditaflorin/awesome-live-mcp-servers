# Awesome Live MCP Servers 🌐⚡

> **A list of websites that have a public Model Context Protocol (MCP) server.** An AI program connects to an address on the web; there is nothing to install.

[![MCP servers](https://img.shields.io/badge/MCP_Servers-1271-purple?style=for-the-badge)](data/mcp-servers.json)
[![Answered](https://img.shields.io/badge/Answered-406-emerald?style=for-the-badge)](data/mcp-servers.json)
[![Data of](https://img.shields.io/badge/Data_of-29_September_2026-blue?style=for-the-badge)](data/mcp-servers.json)
[![CI: Woodpecker](https://img.shields.io/badge/CI-Woodpecker-2088FF?style=for-the-badge&logo=linux)](https://ci.0exec.com)

**The data are from 29 September 2026.** The list has 1,271 websites. When our program connected:

| Result | Websites | What it means |
|---|---:|---|
| 🟢 Answered | 406 | It gave a correct answer to the MCP `initialize` request |
| 🔴 No answer | 169 | No connection, an error, or an answer that is not MCP |
| 🟡 Not confirmed | 696 | It asks for a login or a key, or it was not tried |

Each server was tried on that day or earlier. One that answered then may be gone now, and the other way round.

---

## How the list is made

1. [DomainScope](https://domainscope.scrapetheworld.org) asks websites for an MCP server card (such as `/.well-known/mcp/server-card.json`) or an AI catalog (`/.well-known/ai-catalog.json`). It had asked 462,308 websites when these data were made. A server on any other website is missing here, so this is not a complete list.
2. Where the card gives a web address, the program sends one MCP `initialize` request to it. The table above says what came back. Speed and the number of tools are not measured.
3. The category is chosen by a script, from words in the name and the description. The business model is DomainScope's guess from the website. Both can be wrong.
4. [`scripts/sync_mcp_servers.py`](scripts/sync_mcp_servers.py) writes the data files and these pages from DomainScope's database. Nobody checks the entries by hand, and being on the list is not a recommendation.

The [directory on the DomainScope website](https://domainscope.scrapetheworld.org/mcp-directory) reads the current database, so its numbers are newer than the ones here.

## 📥 The data as files

- **JSON**: [`data/mcp-servers.json`](data/mcp-servers.json)
- **CSV**: [`data/mcp-servers.csv`](data/mcp-servers.csv)
- **Search from an AI program**: the tool `domainscope_search_mcp_servers` at `https://domainscope.scrapetheworld.org/mcp`

---

## 🔌 Connect to the search

### Cursor (`.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "domainscope": {
      "url": "https://domainscope.scrapetheworld.org/mcp"
    }
  }
}
```

### Claude Desktop (`claude_desktop_config.json`)
```json
{
  "mcpServers": {
    "domainscope": {
      "url": "https://domainscope.scrapetheworld.org/mcp"
    }
  }
}
```

---

## 📑 The list by category

| Category | Answered | Servers | About | Full list |
|---|:---:|:---:|---|:---:|
| **🛠️ Developer Platforms, DevOps & Web3** | 177 | 415 | Developer tooling, APIs, CI/CD, cloud orchestration, web3, and IDE integrations. | [**See all 415 ↗**](directory/developer-platforms.md) |
| **🤖 Autonomous Agents & Workflow Automation** | 78 | 315 | AI agent swarms, automated assistants, reasoning runtimes, and autonomous pipelines. | [**See all 315 ↗**](directory/autonomous-agents.md) |
| **💼 Enterprise SaaS & B2B Solutions** | 64 | 269 | Enterprise cloud services, workflow software, corporate knowledge, and B2B platforms. | [**See all 269 ↗**](directory/enterprise-saas.md) |
| **🌐 Web Search, Crawling & Data Extraction** | 52 | 104 | Web scrapers, search indices, document parsing, content extraction, and search tools. | [**See all 104 ↗**](directory/web-search-crawling.md) |
| **🛒 E-Commerce & Commercial Services** | 8 | 67 | Online storefronts, retail catalogs, merchant operations, and commerce tools. | [**See all 67 ↗**](directory/ecommerce.md) |
| **📊 Enterprise Intelligence & Analytics** | 9 | 52 | Data pipelines, market intelligence, telemetry monitoring, BI, and metrics. | [**See all 52 ↗**](directory/analytics.md) |
| **🔒 Cybersecurity & Infrastructure** | 17 | 37 | Auth, threat detection, secret management, identity verification, TLS, and audit. | [**See all 37 ↗**](directory/cybersecurity.md) |
| **🧠 AI Foundations & Model Inference** | 1 | 12 | Model serving endpoints, foundation labs, LLM hosting providers, and inference runtimes. | [**See all 12 ↗**](directory/ai-foundations.md) |

---

## The first 100 that answered

> By category, then by name; not a choice of the best. All 1,271 are in the pages above and in the data files.

| Server / Host | Category | Business Model | Status | Manifest | DomainScope Dossier |
|---|---|---|:---:|:---:|:---:|
| **[a2milk.vn](https://a2milk.vn)**<br>*a2milk.vn* | 🌐 Web Search, Crawling & Data Extraction | `Retail Sales` | 🟢 Answered | [Manifest ↗](https://a2milk.vn/.well-known/mcp/) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/a2milk.vn) |
| **[a2nutrition.com.au](https://a2nutrition.com.au)**<br>*a2nutrition.com.au* | 🌐 Web Search, Crawling & Data Extraction | `B2C Sales` | 🟢 Answered | [Manifest ↗](https://a2nutrition.com.au/.well-known/mcp/) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/a2nutrition.com.au) |
| **[advances.in](https://advances.in)**<br>*advances-in-psychology* | 🌐 Web Search, Crawling & Data Extraction | `Subscription/Article Processing Charges (APCs)` | 🟢 Answered | [Manifest ↗](https://advances.in/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/advances.in) |
| **[aegean.ai](https://aegean.ai)**<br>*aegean.ai Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `AI Services & Solutions` | 🟢 Answered | [Manifest ↗](https://aegean.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/aegean.ai) |
| **[alphasignal.ai](https://alphasignal.ai)**<br>*ai.alphasignal/news* | 🌐 Web Search, Crawling & Data Extraction | `Email subscription` | 🟢 Answered | [Manifest ↗](https://api.alphasignal.ai/mcp/server-card) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/alphasignal.ai) |
| **[artisangrowthstrategies.com](https://artisangrowthstrategies.com)**<br>*com.artisangrowthstrategies/knowledge* | 🌐 Web Search, Crawling & Data Extraction | `Professional Services (Consulting)` | 🟢 Answered | [Manifest ↗](https://www.artisangrowthstrategies.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/artisangrowthstrategies.com) |
| **[biooart.com](https://biooart.com)**<br>*com.myhuiban.www/conference-partner* | 🌐 Web Search, Crawling & Data Extraction | `Event Organizing` | 🟢 Answered | [Manifest ↗](https://www.myhuiban.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/biooart.com) |
| **[blockbear.app](https://blockbear.app)**<br>*Block Bear Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://blockbear.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/blockbear.app) |
| **[bsncraft.com](https://bsncraft.com)**<br>*BusinessCraft Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `Software Licensing` | 🟢 Answered | [Manifest ↗](https://bsncraft.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/bsncraft.com) |
| **[bsvradar.com](https://bsvradar.com)**<br>*BSV Radar Directory* | 🌐 Web Search, Crawling & Data Extraction | `Community-driven engagement, advertising, and potential partnerships with BSV ecosystem projects` | 🟢 Answered | [Manifest ↗](https://bsvradar.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/bsvradar.com) |
| **[buharex.com](https://buharex.com)**<br>*Buharex Catalog* | 🌐 Web Search, Crawling & Data Extraction | `E-commerce` | 🟢 Answered | [Manifest ↗](https://www.buharx.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/buharex.com) |
| **[buharx.com](https://buharx.com)**<br>*Buharex Catalog* | 🌐 Web Search, Crawling & Data Extraction | `Domain registration and management services` | 🟢 Answered | [Manifest ↗](https://www.buharx.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/buharx.com) |
| **[buscamed.com](https://buscamed.com)**<br>*com.buscamed/storefront* | 🌐 Web Search, Crawling & Data Extraction | `E-commerce` | 🟢 Answered | [Manifest ↗](https://buscamed.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/buscamed.com) |
| **[chronotab.app](https://chronotab.app)**<br>*Chronotab Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `Freemium (with optional premium features)` | 🟢 Answered | [Manifest ↗](https://chronotab.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/chronotab.app) |
| **[concya.com](https://concya.com)**<br>*concya* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://www.concya.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/concya.com) |
| **[constitucion.ai](https://constitucion.ai)**<br>*com.kemenystudio/buyer-commerce* | 🌐 Web Search, Crawling & Data Extraction | `Non-profit` | 🟢 Answered | [Manifest ↗](https://kemenystudio.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/constitucion.ai) |
| **[curlec.com](https://curlec.com)**<br>*Razorpay Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://curlec.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/curlec.com) |
| **[davidbuenov.com](https://davidbuenov.com)**<br>*Model Context Protocol (MCP) Remote Server* | 🌐 Web Search, Crawling & Data Extraction | `Unknown` | 🟢 Answered | [Manifest ↗](https://davidbuenov.com/mcp) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/davidbuenov.com) |
| **[dchub.cloud](https://dchub.cloud)**<br>*DC Hub MCP Server* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://dchub.cloud/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/dchub.cloud) |
| **[dynamikorbits.com](https://dynamikorbits.com)**<br>*dynamik-public* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://api.dynamikorbits.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/dynamikorbits.com) |
| **[easyrealty.app](https://easyrealty.app)**<br>*EasyRealty* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://easyrealty.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/easyrealty.app) |
| **[etla.fi](https://etla.fi)**<br>*Etla* | 🌐 Web Search, Crawling & Data Extraction | `Research Grants and Projects` | 🟢 Answered | [Manifest ↗](https://etla.fi/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/etla.fi) |
| **[flevy.com](https://flevy.com)**<br>*Flevy* | 🌐 Web Search, Crawling & Data Extraction | `Marketplace with both free and paid resources` | 🟢 Answered | [Manifest ↗](https://flevy.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/flevy.com) |
| **[fluege.de](https://fluege.de)**<br>*de.fluege/flights* | 🌐 Web Search, Crawling & Data Extraction | `Commission-based ( earns money by redirecting users to airline websites)` | 🟢 Answered | [Manifest ↗](https://www.fluege.de/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/fluege.de) |
| **[frase.io](https://frase.io)**<br>*io.frase/mcp* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://www.frase.io/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/frase.io) |
| **[getcatalog.ai](https://getcatalog.ai)**<br>*ai.getcatalog/site* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://www.getcatalog.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/getcatalog.ai) |
| **[globalesim.app](https://globalesim.app)**<br>*Global eSIM MCP* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://globalesim.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/globalesim.app) |
| **[greenbook.org](https://greenbook.org)**<br>*GreenBook MCP Server* | 🌐 Web Search, Crawling & Data Extraction | `Directory Listing Service` | 🟢 Answered | [Manifest ↗](https://www.greenbook.org/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/greenbook.org) |
| **[grosswald.org](https://grosswald.org)**<br>*grosswald-data* | 🌐 Web Search, Crawling & Data Extraction | `Subscription/Access-based` | 🟢 Answered | [Manifest ↗](https://www.grosswald.org/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/grosswald.org) |
| **[hypepaper.app](https://hypepaper.app)**<br>*app.hypepaper/hypepaper* | 🌐 Web Search, Crawling & Data Extraction | `Unknown` | 🟢 Answered | [Manifest ↗](https://hypepaper.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/hypepaper.app) |
| **[infino.ai](https://infino.ai)**<br>*Infino Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://infino.ai/docs/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/infino.ai) |
| **[instant.ai](https://instant.ai)**<br>*ai.instant/domain-search* | 🌐 Web Search, Crawling & Data Extraction | `E-commerce` | 🟢 Answered | [Manifest ↗](https://instant.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/instant.ai) |
| **[instant.ca](https://instant.ca)**<br>*ai.instant/domain-search* | 🌐 Web Search, Crawling & Data Extraction | `Domain Name Registration Fees` | 🟢 Answered | [Manifest ↗](https://instant.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/instant.ca) |
| **[listingbooster.ai](https://listingbooster.ai)**<br>*listingbooster-public-discovery* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://listingbooster.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/listingbooster.ai) |
| **[mainstreetwealth.ai](https://mainstreetwealth.ai)**<br>*main-street-wealth-mcp* | 🌐 Web Search, Crawling & Data Extraction | `Commission-based` | 🟢 Answered | [Manifest ↗](https://mainstreetwealth.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/mainstreetwealth.ai) |
| **[maldivesindependent.com](https://maldivesindependent.com)**<br>*maldives-independent-mcp* | 🌐 Web Search, Crawling & Data Extraction | `Advertising` | 🟢 Answered | [Manifest ↗](https://maldivesindependent.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/maldivesindependent.com) |
| **[multidrive.app](https://multidrive.app)**<br>*multidrive* | 🌐 Web Search, Crawling & Data Extraction | `Freeware with potential premium features` | 🟢 Answered | [Manifest ↗](https://multidrive.io/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/multidrive.app) |
| **[name.ai](https://name.ai)**<br>*name-ai* | 🌐 Web Search, Crawling & Data Extraction | `Marketplace, Brokerage` | 🟢 Answered | [Manifest ↗](https://name.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/name.ai) |
| **[nomadlist.com](https://nomadlist.com)**<br>*Nomads.com* | 🌐 Web Search, Crawling & Data Extraction | `Advertising, Affiliate Marketing` | 🟢 Answered | [Manifest ↗](https://nomads.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/nomadlist.com) |
| **[padlet.help](https://padlet.help)**<br>*help.padlet/padlet-helpdocs* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://padlet.help/api/mcp/server-card) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/padlet.help) |
| **[plantis.ai](https://plantis.ai)**<br>*The AI Conductor Framework Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://plantis.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/plantis.ai) |
| **[preetham.org](https://preetham.org)**<br>*preetham kyanam Docs MCP* | 🌐 Web Search, Crawling & Data Extraction | `Freelance/Independent` | 🟢 Answered | [Manifest ↗](https://preetham.org/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/preetham.org) |
| **[prosperconsulting.ai](https://prosperconsulting.ai)**<br>*ai.prosperconsulting/public* | 🌐 Web Search, Crawling & Data Extraction | `Consulting Services` | 🟢 Answered | [Manifest ↗](https://prosperconsulting.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/prosperconsulting.ai) |
| **[servmeco.com](https://servmeco.com)**<br>*servme-content* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://servmeco.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/servmeco.com) |
| **[silkdata.tech](https://silkdata.tech)**<br>*silkdata-search* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://silkdata.tech/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/silkdata.tech) |
| **[startuphub.ai](https://startuphub.ai)**<br>*StartupHub.ai* | 🌐 Web Search, Crawling & Data Extraction | `Advertising & Sponsored Content` | 🟢 Answered | [Manifest ↗](https://www.startuphub.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/startuphub.ai) |
| **[tooldirectory.ai](https://tooldirectory.ai)**<br>*tooldirectory-ai* | 🌐 Web Search, Crawling & Data Extraction | `Advertising, Affiliate Marketing` | 🟢 Answered | [Manifest ↗](https://tooldirectory.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/tooldirectory.ai) |
| **[truetone.ai](https://truetone.ai)**<br>*truetone-ai* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://www.truetone.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/truetone.ai) |
| **[vaaya.ai](https://vaaya.ai)**<br>*vaaya* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://vaaya.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/vaaya.ai) |
| **[visibilio.ai](https://visibilio.ai)**<br>*visibilio-content-hub* | 🌐 Web Search, Crawling & Data Extraction | `SaaS_subscription` | 🟢 Answered | [Manifest ↗](https://visibilio.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/visibilio.ai) |
| **[windowsforum.com](https://windowsforum.com)**<br>*WindowsForum MCP Server* | 🌐 Web Search, Crawling & Data Extraction | `Advertising` | 🟢 Answered | [Manifest ↗](https://windowsforum.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/windowsforum.com) |
| **[xerpa.ai](https://xerpa.ai)**<br>*xerpa-site-mcp* | 🌐 Web Search, Crawling & Data Extraction | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://xerpa.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/xerpa.ai) |
| **[100ke.ai](https://100ke.ai)**<br>*100K Experts Content* | 💼 Enterprise SaaS & B2B Solutions | `Free, Non-Profit` | 🟢 Answered | [Manifest ↗](https://100ke.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/100ke.ai) |
| **[3byggetilbud.dk](https://3byggetilbud.dk)**<br>*3byggetilbud-site* | 💼 Enterprise SaaS & B2B Solutions | `Lead Generation` | 🟢 Answered | [Manifest ↗](https://3byggetilbud.dk/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/3byggetilbud.dk) |
| **[9punto5.cl](https://9punto5.cl)**<br>*cl.9punto5/application-preparation* | 💼 Enterprise SaaS & B2B Solutions | `Event-based` | 🟢 Answered | [Manifest ↗](https://9punto5.cl/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/9punto5.cl) |
| **[aave.com](https://aave.com)**<br>*com.aave/mcp* | 💼 Enterprise SaaS & B2B Solutions | `Open-source software development, decentralized finance platform` | 🟢 Answered | [Manifest ↗](https://mcp.aave.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/aave.com) |
| **[aave.org](https://aave.org)**<br>*com.aave/mcp* | 💼 Enterprise SaaS & B2B Solutions | `Open-source protocol with decentralized governance` | 🟢 Answered | [Manifest ↗](https://aave.org/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/aave.org) |
| **[ajansspor.com](https://ajansspor.com)**<br>*com.ajansspor/news* | 💼 Enterprise SaaS & B2B Solutions | `Advertising` | 🟢 Answered | [Manifest ↗](https://ajansspor.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/ajansspor.com) |
| **[armorathletics.com](https://armorathletics.com)**<br>*armor-athletics* | 💼 Enterprise SaaS & B2B Solutions | `Membership fees (monthly plans, drop-ins, punch cards, and personal training sessions)` | 🟢 Answered | [Manifest ↗](https://armorathletics.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/armorathletics.com) |
| **[auftrag.ai](https://auftrag.ai)**<br>*Auftrag One* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based SaaS` | 🟢 Answered | [Manifest ↗](https://auftragone.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/auftrag.ai) |
| **[bodyland.nl](https://bodyland.nl)**<br>*mensbodyland-discovery* | 💼 Enterprise SaaS & B2B Solutions | `Appointment-based Services` | 🟢 Answered | [Manifest ↗](https://bodyland.nl/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/bodyland.nl) |
| **[brito.ai](https://brito.ai)**<br>*ai.brito/website* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://brito.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/brito.ai) |
| **[cars-data.com](https://cars-data.com)**<br>*cars-data.com Car Specs MCP* | 💼 Enterprise SaaS & B2B Solutions | `Advertising` | 🟢 Answered | [Manifest ↗](https://cars-data.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/cars-data.com) |
| **[chavesnamao.com.br](https://chavesnamao.com.br)**<br>*chavesnamao-mcp* | 💼 Enterprise SaaS & B2B Solutions | `Advertising` | 🟢 Answered | [Manifest ↗](https://chavesnamao.com.br/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/chavesnamao.com.br) |
| **[checkatrade.com](https://checkatrade.com)**<br>*com.checkatrade/consumer-mcp* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based leads generation` | 🟢 Answered | [Manifest ↗](https://www.checkatrade.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/checkatrade.com) |
| **[clairemed.ai](https://clairemed.ai)**<br>*Claire Knowledge MCP* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://clairemed.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/clairemed.ai) |
| **[coastalecoheatair.com](https://coastalecoheatair.com)**<br>*Coastal Eco Heating & Air* | 💼 Enterprise SaaS & B2B Solutions | `Service Fee` | 🟢 Answered | [Manifest ↗](https://coastalecoheatair.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/coastalecoheatair.com) |
| **[conversion.com.br](https://conversion.com.br)**<br>*conversion-public-content* | 💼 Enterprise SaaS & B2B Solutions | `Project-based consulting and retainer services` | 🟢 Answered | [Manifest ↗](https://www.conversion.com.br/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/conversion.com.br) |
| **[datreal.com](https://datreal.com)**<br>*Datreal.com MCP Server* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based` | 🟢 Answered | [Manifest ↗](https://datreal.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/datreal.com) |
| **[directcare.ai](https://directcare.ai)**<br>*directcare-ai* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based` | 🟢 Answered | [Manifest ↗](https://www.directcare.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/directcare.ai) |
| **[domainsales.ai](https://domainsales.ai)**<br>*connect* | 💼 Enterprise SaaS & B2B Solutions | `E-commerce` | 🟢 Answered | [Manifest ↗](https://youspot.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/domainsales.ai) |
| **[durhamdenturesandimplants.com](https://durhamdenturesandimplants.com)**<br>*Durham Dentures and Implants* | 💼 Enterprise SaaS & B2B Solutions | `Private Practice` | 🟢 Answered | [Manifest ↗](https://durhamdenturesandimplants.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/durhamdenturesandimplants.com) |
| **[duyet.net](https://duyet.net)**<br>*duyet-mcp-server* | 💼 Enterprise SaaS & B2B Solutions | `B2B SaaS` | 🟢 Answered | [Manifest ↗](https://duyet.net/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/duyet.net) |
| **[ec-eco-10060.com](https://ec-eco-10060.com)**<br>*SPARKS CPG Knowledge Graph* | 💼 Enterprise SaaS & B2B Solutions | `regulatory_standardization` | 🟢 Answered | [Manifest ↗](https://ec-eco-10060.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/ec-eco-10060.com) |
| **[edenspiekermann.com](https://edenspiekermann.com)**<br>*edenspiekermann-public* | 💼 Enterprise SaaS & B2B Solutions | `Project-based and retainer services` | 🟢 Answered | [Manifest ↗](https://www.edenspiekermann.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/edenspiekermann.com) |
| **[engineeringleaders.cz](https://engineeringleaders.cz)**<br>*elc-toolkit* | 💼 Enterprise SaaS & B2B Solutions | `Volunteer-driven` | 🟢 Answered | [Manifest ↗](https://www.engineeringleaders.io/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/engineeringleaders.cz) |
| **[every.to](https://every.to)**<br>*every-to* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based (includes access to articles, software products, and community)` | 🟢 Answered | [Manifest ↗](https://every.to/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/every.to) |
| **[fertilityscience.ai](https://fertilityscience.ai)**<br>*FertilityScience* | 💼 Enterprise SaaS & B2B Solutions | `Subscription` | 🟢 Answered | [Manifest ↗](https://fertilityscience.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/fertilityscience.ai) |
| **[finartha.ai](https://finartha.ai)**<br>*finartha* | 💼 Enterprise SaaS & B2B Solutions | `Subscription-based services` | 🟢 Answered | [Manifest ↗](https://finartha.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/finartha.ai) |
| **[flamel.ai](https://flamel.ai)**<br>*flamel-public-content* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://www.flamel.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/flamel.ai) |
| **[fonestorm.ai](https://fonestorm.ai)**<br>*fonestorm-ai* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://fonestorm.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/fonestorm.ai) |
| **[fplai.app](https://fplai.app)**<br>*FPLai Content MCP* | 💼 Enterprise SaaS & B2B Solutions | `Subscription` | 🟢 Answered | [Manifest ↗](https://fplai.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/fplai.app) |
| **[guitarwiz.app](https://guitarwiz.app)**<br>*guitarwiz-mcp* | 💼 Enterprise SaaS & B2B Solutions | `Freemium (with in-app purchases)` | 🟢 Answered | [Manifest ↗](https://guitarwiz.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/guitarwiz.app) |
| **[hypercube.ai](https://hypercube.ai)**<br>*pinecone-marketing* | 💼 Enterprise SaaS & B2B Solutions | `SaaS_subscription` | 🟢 Answered | [Manifest ↗](https://www.pinecone.io/.well-known/mcp) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/hypercube.ai) |
| **[idescat.cat](https://idescat.cat)**<br>*cat.idescat/mcp* | 💼 Enterprise SaaS & B2B Solutions | `Public Funding` | 🟢 Answered | [Manifest ↗](https://api.idescat.cat/mcp) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/idescat.cat) |
| **[ironwise.app](https://ironwise.app)**<br>*ironwise* | 💼 Enterprise SaaS & B2B Solutions | `Membership subscription` | 🟢 Answered | [Manifest ↗](https://ironwise.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/ironwise.app) |
| **[launchdub.ai](https://launchdub.ai)**<br>*launchdubai-book* | 💼 Enterprise SaaS & B2B Solutions | `Professional Services` | 🟢 Answered | [Manifest ↗](https://launchdub.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/launchdub.ai) |
| **[lifescenario.ai](https://lifescenario.ai)**<br>*ai.lifescenario/info* | 💼 Enterprise SaaS & B2B Solutions | `Subscription` | 🟢 Answered | [Manifest ↗](https://lifescenario.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/lifescenario.ai) |
| **[loops.so](https://loops.so)**<br>*so.loops/mcp* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://loops.so/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/loops.so) |
| **[mentimeter.com](https://mentimeter.com)**<br>*mentimeter-content* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription with free and paid plans` | 🟢 Answered | [Manifest ↗](https://www.mentimeter.com/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/mentimeter.com) |
| **[muenchener-verein.de](https://muenchener-verein.de)**<br>*Münchener Verein MCP* | 💼 Enterprise SaaS & B2B Solutions | `Premium-based` | 🟢 Answered | [Manifest ↗](https://www.muenchener-verein.de/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/muenchener-verein.de) |
| **[neteon.ai](https://neteon.ai)**<br>*neteon-ai* | 💼 Enterprise SaaS & B2B Solutions | `Hardware Sales` | 🟢 Answered | [Manifest ↗](https://neteon.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/neteon.ai) |
| **[otomoto.pl](https://otomoto.pl)**<br>*Otomoto* | 💼 Enterprise SaaS & B2B Solutions | `Advertising (Classified Ads)` | 🟢 Answered | [Manifest ↗](https://www.otomoto.pl:443/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/otomoto.pl) |
| **[phish.in](https://phish.in)**<br>*phishin* | 💼 Enterprise SaaS & B2B Solutions | `Donation-based` | 🟢 Answered | [Manifest ↗](https://phish.in/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/phish.in) |
| **[plaved.tech](https://plaved.tech)**<br>*plaved-tech* | 💼 Enterprise SaaS & B2B Solutions | `Consulting Services` | 🟢 Answered | [Manifest ↗](https://plaved.tech/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/plaved.tech) |
| **[playlistable.io](https://playlistable.io)**<br>*Playlistable* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://playlistable.io/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/playlistable.io) |
| **[pocket.science](https://pocket.science)**<br>*pocket-science-mcp* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription, Hardware sales` | 🟢 Answered | [Manifest ↗](https://pocket.science/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/pocket.science) |
| **[pointhacks.com.au](https://pointhacks.com.au)**<br>*com.pointhacks/mcp* | 💼 Enterprise SaaS & B2B Solutions | `Affiliate Marketing (credit card referrals)` | 🟢 Answered | [Manifest ↗](https://www.pointhacks.com.au/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/pointhacks.com.au) |
| **[raconte.ai](https://raconte.ai)**<br>*ai.raconte/raconte* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://raconte.ai/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/raconte.ai) |
| **[radianthealth.app](https://radianthealth.app)**<br>*radianthealth-mcp* | 💼 Enterprise SaaS & B2B Solutions | `SaaS subscription` | 🟢 Answered | [Manifest ↗](https://radianthealth.app/.well-known/mcp/server-card.json) | [Dossier ↗](https://domainscope.scrapetheworld.org/domains/radianthealth.app) |

---

## 🏢 Business models

DomainScope's guess, in its own words. The most frequent:

- **SaaS subscription**: 606 servers
- **Advertising**: 42 servers
- **Open Source**: 33 servers
- **E-commerce**: 25 servers
- **Consulting Services**: 21 servers
- **B2B SaaS**: 16 servers
- **Non-profit**: 14 servers
- **SaaS_subscription**: 14 servers
- **Unknown**: 8 servers
- **Transaction fees**: 8 servers
- 373 other descriptions: 484 servers

---

## 🤝 Contributing & Submitting a Server

Host your MCP server card at `https://yourdomain.com/.well-known/mcp/server-card.json` or `/.well-known/ai-catalog.json`. DomainScope finds it the next time it looks at your website. You can also open an issue or a pull request.

---

## 📚 Citation

If you use the list in an article or in research, please cite it, with the date of the data:

### Markdown / Plain Text
> Badita, F. (2026). *Awesome Live MCP Servers: a list of websites with a public Model Context Protocol server*. DomainScope at Scrape the World. https://github.com/baditaflorin/awesome-live-mcp-servers

### BibTeX
```bibtex
@misc{badita2026awesomelivemcpservers,
  author = {Badita, Florin},
  title = {Awesome Live MCP Servers: a list of websites with a public Model Context Protocol server},
  institution = {DomainScope at Scrape the World},
  year = {2026},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/baditaflorin/awesome-live-mcp-servers}},
  url = {https://github.com/baditaflorin/awesome-live-mcp-servers}
}
```

---

## 📬 Contact, Press & Research Inquiries

For media interviews, research collaborations, custom dataset slices, or partnership inquiries:
- **Author / Maintainer**: Florin Badita
- **Email**: [`florin@badita.org`](mailto:florin@badita.org)
- **Initiative**: [DomainScope at Scrape the World](https://domainscope.scrapetheworld.org)
- **License**: [Apache-2.0](LICENSE)

**Maintained by Florin Badita & [DomainScope at Scrape the World](https://domainscope.scrapetheworld.org)** · *Licensed under Apache-2.0*.
