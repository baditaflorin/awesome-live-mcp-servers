#!/usr/bin/env python3
"""
sync_mcp_servers.py

Writes the files of this repository from DomainScope's database:
  - data/mcp-servers.json and data/mcp-servers.csv (the list)
  - README.md and directory/*.md (the same list as pages)

With --from-data it writes only the pages again, from data/mcp-servers.json as it is: no database, no network, and the
date on the pages stays the date of the data.
"""

import urllib.request
import urllib.error
import json
import csv
import time
import os
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

DOMAINSCOPE_API = "https://domainscope.scrapetheworld.org/api/v1"
DOMAINSCOPE_WEB = "https://domainscope.scrapetheworld.org"
USER_AGENT = "Awesome-Live-MCP-Servers-Bot/1.0 (+https://github.com/baditaflorin/awesome-live-mcp-servers)"

def fetch_json(url, timeout=5):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="ignore"))
    except Exception:
        return None

def probe_endpoint(url, timeout=4):
    start = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = int((time.time() - start) * 1000)
            return resp.status in (200, 204), elapsed_ms
    except urllib.error.HTTPError as e:
        elapsed_ms = int((time.time() - start) * 1000)
        if e.code == 405:
            # Method Not Allowed: probe remote streamable HTTP endpoint with JSON-RPC POST
            try:
                post_data = b'{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
                post_req = urllib.request.Request(
                    url,
                    data=post_data,
                    headers={"User-Agent": USER_AGENT, "Content-Type": "application/json"},
                )
                with urllib.request.urlopen(post_req, timeout=timeout) as post_resp:
                    post_elapsed_ms = int((time.time() - start) * 1000)
                    return post_resp.status in (200, 204), post_elapsed_ms
            except urllib.error.HTTPError as post_e:
                post_elapsed_ms = int((time.time() - start) * 1000)
                if post_e.code in (200, 204, 401, 403):
                    return True, post_elapsed_ms
        elif e.code in (401, 403):
            return True, elapsed_ms
        return False, None
    except Exception:
        return False, None

def get_postgres_dsn():
    dsn = os.environ.get("POSTGRES_DSN") or os.environ.get("DATABASE_URL")
    if not dsn:
        candidates = [
            Path(".env"),
            Path("../.env"),
            Path("../go-url-categorizer-api/.env"),
        ]
        for c in candidates:
            if c.exists():
                try:
                    for line in c.read_text(encoding="utf-8").splitlines():
                        if line.startswith("POSTGRES_DSN="):
                            dsn = line.split("=", 1)[1].strip().strip("\"'")
                            break
                except Exception:
                    pass
            if dsn:
                break
    return dsn

def batch_load_domainscope_intelligence(domains):
    """
    Leverages DomainScope PostgreSQL database to batch-load full firmographic
    intelligence in a single high-speed join. Falls back to public API if DB unavailable.
    """
    intelligence = {}
    dsn = get_postgres_dsn()
    psql_path = shutil.which("psql")

    if dsn and psql_path and domains:
        print(f"🧠 Querying DomainScope PostgreSQL intelligence graph for {len(domains)} domains...")
        chunk_size = 500
        for i in range(0, len(domains), chunk_size):
            chunk = domains[i:i + chunk_size]
            in_list = ",".join(f"'{d}'" for d in chunk)
            sql = f"""
            SELECT 
                d.name,
                COALESCE(c.name, 'Technology'),
                COALESCE(ind.name, 'Software & Technology'),
                COALESCE(bm.name, 'B2B SaaS'),
                COALESCE(co.name, 'Global'),
                COALESCE(ci.name, ''),
                COALESCE(d.summary, '')
            FROM domains d
            LEFT JOIN categories c ON d.category_id = c.id
            LEFT JOIN industries ind ON d.industry_id = ind.id
            LEFT JOIN business_models bm ON d.business_model_id = bm.id
            LEFT JOIN countries co ON d.country_id = co.id
            LEFT JOIN cities ci ON d.city_id = ci.id
            WHERE d.name IN ({in_list});
            """
            env = os.environ.copy()
            env["PGCONNECT_TIMEOUT"] = "4"
            cmd = [psql_path, dsn, "-t", "-A", "-F", "|", "-c", sql]
            try:
                out = subprocess.check_output(cmd, text=True, env=env)
                for line in out.strip().splitlines():
                    if not line:
                        continue
                    parts = line.split("|")
                    if len(parts) >= 6:
                        name = parts[0]
                        intelligence[name] = {
                            "category": parts[1],
                            "industry": parts[2],
                            "business_model": parts[3],
                            "country": parts[4],
                            "city": parts[5],
                            "summary": parts[6] if len(parts) > 6 else "",
                        }
            except Exception as e:
                print(f"  [-] DB query error chunk: {e}")
                break

    print(f"  [✓] Successfully resolved {len(intelligence)} domains from DomainScope graph.")
    return intelligence

def get_domain_details_fallback(domain):
    data = fetch_json(f"{DOMAINSCOPE_API}/public/domain/{domain}")
    if data and "data" in data and data["data"]:
        d = data["data"]
        return {
            "category": d.get("category") or "Technology",
            "industry": d.get("industry") or "Software & Technology",
            "business_model": d.get("business_model") or "B2B SaaS",
            "country": d.get("country") or "Global",
            "city": d.get("city") or "",
            "summary": d.get("summary") or "",
        }
    return {
        "category": "Technology",
        "industry": "Software & Technology",
        "business_model": "B2B SaaS",
        "country": "Global",
        "city": "",
        "summary": "",
    }

def is_valid_manifest(data):
    if not isinstance(data, dict):
        return False
    if data.get("method") in ("notfound", "error") or data.get("error") is True:
        return False
    t = str(data.get("server_title") or data.get("server_name") or data.get("title") or data.get("name") or "").lower()
    if "не найдена" in t or "page not found" in t or "404" in t:
        return False
    return True

def fetch_manifest_details(domain):
    # 1. Try MCP Server Card first (/.well-known/mcp/server-card.json)
    card_url = f"https://{domain}/.well-known/mcp/server-card.json"
    card = fetch_json(card_url, timeout=3)
    if is_valid_manifest(card):
        title = card.get("server_title") or card.get("server_name") or card.get("name") or card.get("title") or domain
        desc = card.get("server_description") or card.get("description") or ""
        tools = card.get("tools") or []
        version = card.get("server_version") or card.get("version") or "1.0"
        return {
            "title": str(title),
            "description": str(desc),
            "tools_count": len(tools) if isinstance(tools, list) else 0,
            "version": str(version),
            "card_url": card_url,
            "type": "server_card",
        }
    
    # 2. Try AI Catalog manifest (/.well-known/ai-catalog.json)
    catalog_url = f"https://{domain}/.well-known/ai-catalog.json"
    cat = fetch_json(catalog_url, timeout=3)
    if is_valid_manifest(cat):
        servers = cat.get("mcp_servers") or cat.get("services") or cat.get("tools") or []
        title = cat.get("title") or cat.get("name") or domain
        desc = cat.get("description") or ""
        tools_count = len(servers) if isinstance(servers, (list, dict)) else 0
        if isinstance(servers, list) and len(servers) > 0 and isinstance(servers[0], dict):
            first = servers[0]
            title = first.get("title") or first.get("name") or title
            desc = first.get("description") or desc
            if isinstance(first.get("tools"), list):
                tools_count = len(first["tools"])
        return {
            "title": str(title),
            "description": str(desc),
            "tools_count": tools_count,
            "version": str(cat.get("version") or "1.0"),
            "card_url": catalog_url,
            "type": "ai_catalog",
        }

    # 3. Fallback to alternative endpoint (/.well-known/mcp)
    mcp_url = f"https://{domain}/.well-known/mcp"
    mcp_data = fetch_json(mcp_url, timeout=3)
    if is_valid_manifest(mcp_data):
        title = mcp_data.get("name") or domain
        desc = mcp_data.get("description") or ""
        tools = mcp_data.get("tools") or []
        return {
            "title": str(title),
            "description": str(desc),
            "tools_count": len(tools) if isinstance(tools, list) else 0,
            "version": "1.0",
            "card_url": mcp_url,
            "type": "mcp_endpoint",
        }

    return {
        "title": domain,
        "description": "",
        "tools_count": 0,
        "version": "1.0",
        "card_url": f"https://{domain}/.well-known/mcp/server-card.json",
        "type": "probe",
    }

def categorize_server(domain, d_info, title, desc):
    """
    Intelligent classifier using DomainScope firmographic intelligence
    combined with manifest metadata.
    """
    cat = d_info.get("category", "").lower()
    ind = d_info.get("industry", "").lower()
    text = f"{domain} {cat} {ind} {title} {desc}".lower()

    if any(k in text for k in ["anthropic", "openai", "mistral", "hugging", "deepseek", "stability", "openrouter", "foundation model", "llm provider"]):
        return "🧠 AI Foundations & Model Inference"
    if any(k in text for k in ["agent", "jasper", "kaiber", "sider", "fal.ai", "ideogram", "murf", "workflow", "copilot", "autonomous", "generator"]):
        return "🤖 Autonomous Agents & Workflow Automation"
    if any(k in text for k in ["cloudflare", "railway", "1inch", "vercel", "supabase", "docker", "api", "git", "dev", "developer", "sdk", "infra", "defi", "crypto"]):
        return "🛠️ Developer Platforms, DevOps & Web3"
    if any(k in text for k in ["search", "scrap", "crawl", "extract", "proxy", "spider", "duck", "bing", "dataset"]):
        return "🌐 Web Search, Crawling & Data Extraction"
    if any(k in text for k in ["analytics", "metrics", "bi", "telemetry", "reducto", "explorium", "sitegpt", "research"]):
        return "📊 Enterprise Intelligence & Analytics"
    if any(k in text for k in ["shop", "ecommerce", "retail", "stripe", "payment", "store", "commerce"]):
        return "🛒 E-Commerce & Commercial Services"
    if any(k in text for k in ["security", "auth", "identity", "cyber", "dns", "cert", "tls", "audit"]):
        return "🔒 Cybersecurity & Infrastructure"
    return "💼 Enterprise SaaS & B2B Solutions"

DB_ROWS_SQL = """
SELECT row_to_json(t) FROM (
  SELECT d.name AS domain,
         (array_agg(s.server_name ORDER BY s.id))[1] AS title,
         (array_agg(COALESCE(s.server_description, '') ORDER BY s.id))[1] AS description,
         (array_agg(COALESCE(s.server_version, '') ORDER BY s.id))[1] AS version,
         (array_agg(s.server_card_url ORDER BY s.id))[1] AS card_url,
         COUNT(*) AS server_count,
         bool_or(s.mcp_endpoint_reachable) AS handshake_ok,
         bool_and(s.mcp_endpoint_reachable IS NOT DISTINCT FROM false) AS all_failed
    FROM domain_mcp_servers s JOIN domains d ON d.id = s.domain_id
   GROUP BY d.name ORDER BY d.name
) t;
"""

DB_STATS_SQL = """
SELECT row_to_json(t) FROM (
  SELECT (SELECT COUNT(*) FROM domain_ai_catalog) AS scanned,
         (SELECT COUNT(*) FROM domain_ai_catalog
           WHERE has_ai_catalog AND (COALESCE(ai_artifact_count,0) > 0 OR COALESCE(mcp_server_count,0) > 0
                 OR COALESCE(a2a_agent_count,0) > 0 OR COALESCE(nested_catalog_count,0) > 0)) AS catalogs
) t;
"""


def psql_json_lines(sql):
    dsn = get_postgres_dsn()
    psql_path = shutil.which("psql")
    if not dsn or not psql_path:
        raise SystemExit("DomainScope is the source of truth: set POSTGRES_DSN and install psql "
                         "(or pass --rows-json exported from the database). Refusing to invent data.")
    env = os.environ.copy()
    env["PGCONNECT_TIMEOUT"] = "10"
    out = subprocess.check_output([psql_path, dsn, "-t", "-A", "-c", sql], text=True, env=env)
    return [json.loads(l) for l in out.splitlines() if l.strip()]


def load_from_database(rows_json=None):
    """All servers + corpus stats come from Postgres (domain_mcp_servers), never from crawler files."""
    if rows_json:
        blob = json.load(open(rows_json))
        return blob["rows"], blob["stats"], blob.get("intel")
    rows = psql_json_lines(DB_ROWS_SQL)
    stats = psql_json_lines(DB_STATS_SQL)[0]
    return rows, stats, None


def build_server_entry(row, intel):
    """Directory entry from a database row. 'reachable' means a live MCP initialize handshake succeeded."""
    domain = row["domain"]
    d_info = intel.get(domain) or {}
    title = row.get("title") or domain
    desc = row.get("description") or d_info.get("summary") or f"{d_info.get('category', 'Technology')} platform & services."
    if row.get("handshake_ok"):
        verification = "handshake_ok"
    elif row.get("all_failed"):
        verification = "unreachable"
    else:
        verification = "protected_or_unverified"
    return {
        "domain": domain,
        "title": title,
        "description": desc[:300],
        "category": categorize_server(domain, d_info, title, desc),
        "domainscope_category": d_info.get("category", "Technology"),
        "industry": d_info.get("industry", "Technology"),
        "business_model": d_info.get("business_model", "B2B SaaS"),
        "country": d_info.get("country", "Global"),
        "city": d_info.get("city", ""),
        "reachable": bool(row.get("handshake_ok")),
        "verification": verification,
        "latency_ms": 0,
        "tools_count": 0,
        "version": row.get("version") or "",
        "card_url": row.get("card_url") or "",
        "repo_url": "", "docs_url": "", "registry": "", "package": "", "transport": "",
        "server_count": row.get("server_count", 1),
        "artifact_count": 0,
        "dossier_url": f"{DOMAINSCOPE_WEB}/domains/{domain}",
        "source": "domainscope-db",
    }


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Regenerate the directory FROM DomainScope Postgres.")
    ap.add_argument("--rows-json", help="offline: JSON {rows:[...], stats:{...}} exported from the database")
    ap.add_argument("--from-data", action="store_true", help="only write README.md and directory/*.md again, from data/mcp-servers.json")
    args = ap.parse_args()

    if args.from_data:
        with open("data/mcp-servers.json", encoding="utf-8") as f:
            data = json.load(f)
        write_readme(data["servers"], data["metadata"]["total_scanned_domains"], data["metadata"]["generated_at"])
        return

    rows, stats, intel_cache = load_from_database(args.rows_json)
    if intel_cache is None:
        intel_cache = batch_load_domainscope_intelligence([r["domain"] for r in rows])
    processed_servers = [build_server_entry(r, intel_cache) for r in rows]
    processed_servers.sort(key=lambda s: (not s["reachable"], s["category"], s["domain"]))

    active_count = sum(1 for s in processed_servers if s["reachable"])
    print(f"✅ {len(processed_servers)} servers from the database; {active_count} pass a live MCP handshake.")

    total_scanned = int(stats["scanned"])
    total_catalogs = int(stats["catalogs"])
    generated_at = datetime.now(timezone.utc).isoformat()
    write_json(processed_servers, total_scanned, total_catalogs, generated_at)
    write_csv(processed_servers)
    write_readme(processed_servers, total_scanned, generated_at)
    print("🎉 Sync completed: README.md, data/mcp-servers.json and data/mcp-servers.csv derived from Postgres.")

def write_json(servers, total_scanned, total_catalogs, generated_at):
    out = {
        "metadata": {
            "generated_at": generated_at,
            "generator": "DomainScope Live Scanner & Firmographic Intelligence Engine",
            "intelligence_source": "https://domainscope.scrapetheworld.org",
            "total_scanned_domains": total_scanned,
            "total_active_catalogs": total_catalogs,
            "total_mcp_servers": len(servers),
            "live_reachable_count": sum(1 for s in servers if s["reachable"])
        },
        "servers": servers
    }
    os.makedirs("data", exist_ok=True)
    with open("data/mcp-servers.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

def write_csv(servers):
    os.makedirs("data", exist_ok=True)
    keys = [
        "domain", "title", "category", "domainscope_category", "business_model",
        "industry", "country", "reachable", "latency_ms", "tools_count",
        "card_url", "repo_url", "docs_url", "registry", "transport", "dossier_url", "description"
    ]
    with open("data/mcp-servers.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for s in servers:
            writer.writerow({k: s.get(k, "") for k in keys})

STATUS = {"handshake_ok": "🟢 Answered", "unreachable": "🔴 No answer"}


def status_of(s):
    """What happened when the program connected. Everything else is 'not confirmed': a login is needed, or it was not tried."""
    return STATUS.get(s.get("verification"), "🟡 Not confirmed")


def count_of(n, word):
    return f"{n:,} {word}{'' if n == 1 else 's'}"


def write_readme(servers, total_scanned, generated_at):
    made = datetime.fromisoformat(generated_at)
    day = f"{made.day} {made:%B %Y}"
    active_count = sum(1 for s in servers if s["reachable"])
    silent = sum(1 for s in servers if s.get("verification") == "unreachable")
    unsure = len(servers) - active_count - silent

    # Group by category
    categories = {}
    biz_models = {}
    for s in servers:
        cat = s["category"]
        bm = s.get("business_model") or "B2B SaaS"
        categories.setdefault(cat, []).append(s)
        biz_models.setdefault(bm, []).append(s)

    lines = [
        "# Awesome Live MCP Servers 🌐⚡",
        "",
        "> **A list of websites that have a public Model Context Protocol (MCP) server.** An AI program connects to an address on the web; there is nothing to install.",
        "",
        f"[![MCP servers](https://img.shields.io/badge/MCP_Servers-{len(servers)}-purple?style=for-the-badge)](data/mcp-servers.json)",
        f"[![Answered](https://img.shields.io/badge/Answered-{active_count}-emerald?style=for-the-badge)](data/mcp-servers.json)",
        f"[![Data of](https://img.shields.io/badge/Data_of-{day.replace(' ', '_')}-blue?style=for-the-badge)](data/mcp-servers.json)",
        "[![CI: Woodpecker](https://img.shields.io/badge/CI-Woodpecker-2088FF?style=for-the-badge&logo=linux)](https://ci.0exec.com)",
        "",
        f"**The data are from {day}.** The list has {count_of(len(servers), 'website')}. When our program connected:",
        "",
        "| Result | Websites | What it means |",
        "|---|---:|---|",
        f"| 🟢 Answered | {active_count:,} | It gave a correct answer to the MCP `initialize` request |",
        f"| 🔴 No answer | {silent:,} | No connection, an error, or an answer that is not MCP |",
        f"| 🟡 Not confirmed | {unsure:,} | It asks for a login or a key, or it was not tried |",
        "",
        "Each server was tried on that day or earlier. One that answered then may be gone now, and the other way round.",
        "",
        "---",
        "",
        "## How the list is made",
        "",
        f"1. [DomainScope](https://domainscope.scrapetheworld.org) asks websites for an MCP server card (such as `/.well-known/mcp/server-card.json`) or an AI catalog (`/.well-known/ai-catalog.json`). It had asked {count_of(total_scanned, 'website')} when these data were made. A server on any other website is missing here, so this is not a complete list.",
        "2. Where the card gives a web address, the program sends one MCP `initialize` request to it. The table above says what came back. Speed and the number of tools are not measured.",
        "3. The category is chosen by a script, from words in the name and the description. The business model is DomainScope's guess from the website. Both can be wrong.",
        "4. [`scripts/sync_mcp_servers.py`](scripts/sync_mcp_servers.py) writes the data files and these pages from DomainScope's database. Nobody checks the entries by hand, and being on the list is not a recommendation.",
        "",
        "The [directory on the DomainScope website](https://domainscope.scrapetheworld.org/mcp-directory) reads the current database, so its numbers are newer than the ones here.",
        "",
        "## 📥 The data as files",
        "",
        "- **JSON**: [`data/mcp-servers.json`](data/mcp-servers.json)",
        "- **CSV**: [`data/mcp-servers.csv`](data/mcp-servers.csv)",
        "- **Search from an AI program**: the tool `domainscope_search_mcp_servers` at `https://domainscope.scrapetheworld.org/mcp`",
        "",
        "---",
        "",
        "## 🔌 Connect to the search",
        "",
        "### Cursor (`.cursor/mcp.json`)",
        "```json",
        "{",
        '  "mcpServers": {',
        '    "domainscope": {',
        '      "url": "https://domainscope.scrapetheworld.org/mcp"',
        "    }",
        "  }",
        "}",
        "```",
        "",
        "### Claude Desktop (`claude_desktop_config.json`)",
        "```json",
        "{",
        '  "mcpServers": {',
        '    "domainscope": {',
        '      "url": "https://domainscope.scrapetheworld.org/mcp"',
        "    }",
        "  }",
        "}",
        "```",
        "",
        "---",
        "",
        "## 📑 The list by category",
        ""
    ]

    # Define vertical category metadata and directory pages
    category_meta = {
        "🛠️ Developer Platforms, DevOps & Web3": {
            "slug": "developer-platforms.md",
            "desc": "Developer tooling, APIs, CI/CD, cloud orchestration, web3, and IDE integrations."
        },
        "💼 Enterprise SaaS & B2B Solutions": {
            "slug": "enterprise-saas.md",
            "desc": "Enterprise cloud services, workflow software, corporate knowledge, and B2B platforms."
        },
        "🤖 Autonomous Agents & Workflow Automation": {
            "slug": "autonomous-agents.md",
            "desc": "AI agent swarms, automated assistants, reasoning runtimes, and autonomous pipelines."
        },
        "🛒 E-Commerce & Commercial Services": {
            "slug": "ecommerce.md",
            "desc": "Online storefronts, retail catalogs, merchant operations, and commerce tools."
        },
        "📊 Enterprise Intelligence & Analytics": {
            "slug": "analytics.md",
            "desc": "Data pipelines, market intelligence, telemetry monitoring, BI, and metrics."
        },
        "🌐 Web Search, Crawling & Data Extraction": {
            "slug": "web-search-crawling.md",
            "desc": "Web scrapers, search indices, document parsing, content extraction, and search tools."
        },
        "🔒 Cybersecurity & Infrastructure": {
            "slug": "cybersecurity.md",
            "desc": "Auth, threat detection, secret management, identity verification, TLS, and audit."
        },
        "🧠 AI Foundations & Model Inference": {
            "slug": "ai-foundations.md",
            "desc": "Model serving endpoints, foundation labs, LLM hosting providers, and inference runtimes."
        },
    }

    dir_path = Path("directory")
    dir_path.mkdir(exist_ok=True)

    # 1. Write dedicated markdown files for each vertical category
    for cat_name, cat_servers in categories.items():
        meta = category_meta.get(cat_name, {"slug": "other.md", "desc": "Specialized services and tools."})
        cat_file = dir_path / meta["slug"]
        cat_live = sum(1 for s in cat_servers if s["reachable"])

        cat_lines = [
            f"# {cat_name}",
            "",
            f"> {meta['desc']}",
            ">",
            f"> **{count_of(len(cat_servers), 'server')}**, {cat_live:,} answered. Data of {day}, from [DomainScope](https://domainscope.scrapetheworld.org). [What the marks mean](../README.md)",
            "",
            "[← Back to Main Repository](../README.md)",
            "",
            "---",
            "",
            "| Server / Host | Business Model | Status | Manifest | DomainScope Dossier |",
            "|---|---|:---:|:---:|:---:|",
        ]
        for s in cat_servers:
            status_badge = status_of(s)
            bm_badge = f"`{s['business_model']}`" if s.get("business_model") else "`B2B SaaS`"
            repo_link = f" • [Repo ↗]({s['repo_url']})" if s.get("repo_url") else ""
            cat_lines.append(f"| **[{s['domain']}](https://{s['domain']})**<br>*{s['title']}*{repo_link} | {bm_badge} | {status_badge} | [Manifest ↗]({s['card_url']}) | [Dossier ↗]({s['dossier_url']}) |")

        cat_lines.extend([
            "",
            "---",
            "",
            "[← Back to Main Repository](../README.md) • [Download Machine JSON](../data/mcp-servers.json) • [Download CSV](../data/mcp-servers.csv)",
        ])
        cat_file.write_text("\n".join(cat_lines) + "\n", encoding="utf-8")

    # 2. Build Category Index Table in README.md
    lines.append("| Category | Answered | Servers | About | Full list |")
    lines.append("|---|:---:|:---:|---|:---:|")
    for cat_name in sorted(categories.keys(), key=lambda k: len(categories[k]), reverse=True):
        cat_servers = categories[cat_name]
        meta = category_meta.get(cat_name, {"slug": "other.md", "desc": "Specialized services."})
        cat_live = sum(1 for s in cat_servers if s["reachable"])
        lines.append(f"| **{cat_name}** | {cat_live} | {len(cat_servers)} | {meta['desc']} | [**See all {len(cat_servers)} ↗**](directory/{meta['slug']}) |")
    lines.append("")

    # 3. The first 100 that answered, in the order of the data (category, then name): the README stays quick to load
    featured_slice = [s for s in servers if s["reachable"]][:100]

    lines.extend([
        "---",
        "",
        f"## The first {len(featured_slice)} that answered",
        "",
        f"> By category, then by name; not a choice of the best. All {len(servers):,} are in the pages above and in the data files.",
        "",
        "| Server / Host | Category | Business Model | Status | Manifest | DomainScope Dossier |",
        "|---|---|---|:---:|:---:|:---:|",
    ])
    for s in featured_slice:
        status_badge = status_of(s)
        bm_badge = f"`{s['business_model']}`" if s.get("business_model") else "`B2B SaaS`"
        repo_link = f" • [Repo ↗]({s['repo_url']})" if s.get("repo_url") else ""
        lines.append(f"| **[{s['domain']}](https://{s['domain']})**<br>*{s['title']}*{repo_link} | {s['category']} | {bm_badge} | {status_badge} | [Manifest ↗]({s['card_url']}) | [Dossier ↗]({s['dossier_url']}) |")
    lines.append("")

    # The most frequent business models
    by_size = sorted(biz_models.items(), key=lambda kv: len(kv[1]), reverse=True)
    lines.extend([
        "---",
        "",
        "## 🏢 Business models",
        "",
        "DomainScope's guess, in its own words. The most frequent:",
        ""
    ])
    lines.extend(f"- **{name}**: {count_of(len(found), 'server')}" for name, found in by_size[:10])
    if by_size[10:]:
        lines.append(f"- {count_of(len(by_size) - 10, 'other description')}: {count_of(sum(len(found) for _, found in by_size[10:]), 'server')}")

    lines.extend([
        "",
        "---",
        "",
        "## 🤝 Contributing & Submitting a Server",
        "",
        "Host your MCP server card at `https://yourdomain.com/.well-known/mcp/server-card.json` or `/.well-known/ai-catalog.json`. DomainScope finds it the next time it looks at your website. You can also open an issue or a pull request.",
        "",
        "---",
        "",
        "## 📚 Citation",
        "",
        "If you use the list in an article or in research, please cite it, with the date of the data:",
        "",
        "### Markdown / Plain Text",
        "> Badita, F. (2026). *Awesome Live MCP Servers: a list of websites with a public Model Context Protocol server*. DomainScope at Scrape the World. https://github.com/baditaflorin/awesome-live-mcp-servers",
        "",
        "### BibTeX",
        "```bibtex",
        "@misc{badita2026awesomelivemcpservers,",
        "  author = {Badita, Florin},",
        "  title = {Awesome Live MCP Servers: a list of websites with a public Model Context Protocol server},",
        "  institution = {DomainScope at Scrape the World},",
        "  year = {2026},",
        "  publisher = {GitHub},",
        "  journal = {GitHub repository},",
        "  howpublished = {\\url{https://github.com/baditaflorin/awesome-live-mcp-servers}},",
        "  url = {https://github.com/baditaflorin/awesome-live-mcp-servers}",
        "}",
        "```",
        "",
        "---",
        "",
        "## 📬 Contact, Press & Research Inquiries",
        "",
        "For media interviews, research collaborations, custom dataset slices, or partnership inquiries:",
        "- **Author / Maintainer**: Florin Badita",
        "- **Email**: [`florin@badita.org`](mailto:florin@badita.org)",
        "- **Initiative**: [DomainScope at Scrape the World](https://domainscope.scrapetheworld.org)",
        "- **License**: [Apache-2.0](LICENSE)",
        "",
        "**Maintained by Florin Badita & [DomainScope at Scrape the World](https://domainscope.scrapetheworld.org)** · *Licensed under Apache-2.0*."
    ])

    with open("README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    main()
