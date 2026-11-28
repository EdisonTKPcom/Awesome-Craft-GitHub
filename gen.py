#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = '2026-11-16'
ACTIVE_SINCE = '2026-10-17'

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft GitHub"
SLUG = "Awesome-Craft-GitHub"
TAGLINE = "A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling."
SVG = "craft-github.svg"
SVG_ALT = "Pixel-art workshop with branch pipes, a three-stage actions pipeline and a pages board on a workbench, labelled CRAFT GITHUB"
LEAD = "Open-source tools can now cover a large part of a GitHub workflow: the official gh CLI and its extensions, GitHub Actions and runners, Octokit and other client libraries, the official GitHub MCP server, GitHub Copilot's CLI and SDK, community instruction collections, Copilot alternatives, Probot apps, and GitHub Pages and profile tooling. This list is about GitHub and GitHub Copilot, not Microsoft 365 Copilot; Microsoft 365 Copilot tools are listed in Awesome Craft Copilot. GitHub Spark, the hosted Copilot natural-language micro-app builder, is not open source and was deprecated on 31 August 2026; this list includes the remaining public template and CLI rather than the product itself. Every GitHub entry below was checked on 2026-11-16, and the Spark CLI and Spark Template entries were checked on 2026-11-28. Check each project's licence before you use it. Some official Copilot clients are source-available under GitHub's terms or a custom licence rather than an OSI licence, and those cases are flagged in the entry text."
LICENCE_NOTE = "Read each project licence before you use it with GitHub or GitHub Copilot. Some official Copilot clients use GitHub's terms or a custom CLI licence rather than an OSI licence. Mixed-licence repositories, including those with a separate licence under an ee/ directory, are also flagged in the entry text."

C = [
    (
        "CLI and extensions",
        None,
        [
            (
                "gh",
                "cli/cli",
                "GitHub's official command-line tool, which brings pull requests, issues and other GitHub concepts to the terminal alongside Git.",
            ),
            (
                "gh-copilot",
                "github/gh-copilot",
                "Former GitHub CLI extension for asking Copilot for assistance in the terminal. The README says GitHub Copilot in the CLI was deprecated on 25 October 2025 in favour of GitHub Copilot CLI. The repository is archived and GitHub reports no licence file. This snapshot last saw a push on 2025-10-30.",
            ),
            (
                "gh-dash",
                "dlvhdr/gh-dash",
                "GitHub CLI extension that provides a rich terminal UI for GitHub, designed so you can review pull requests and issues without leaving the terminal.",
            ),
            (
                "gh-grep",
                "k1LoW/gh-grep",
                "GitHub CLI extension that prints lines matching a pattern in repositories, using the GitHub API.",
            ),
            (
                "gh-markdown-preview",
                "yusukebe/gh-markdown-preview",
                "GitHub CLI extension that starts a local web server and previews Markdown the way GitHub renders it, using GitHub's official Markdown rendering.",
            ),
            (
                "gh-notify",
                "meiji163/gh-notify",
                "GitHub CLI extension for viewing GitHub notifications from the command line. This snapshot last saw a push on 2026-04-08.",
            ),
            (
                "GitHub Agentic Workflows",
                "github/gh-aw",
                "Official GitHub tooling for agentic workflows, described in the README as Actions plus an agent plus safety controls.",
            ),
            (
                "go-gh",
                "cli/go-gh",
                "Collection of Go modules for authoring GitHub CLI extensions and for interacting with gh and the GitHub API from the command line, following GitHub CLI conventions by default.",
            ),
            (
                "hub",
                "mislav/hub",
                "Command-line tool that wraps Git with extra features and commands for GitHub. The README points to the official GitHub CLI as a potentially more user-friendly interface and compares the two. This snapshot last saw a push on 2023-10-04.",
            ),
        ],
    ),
    (
        "GitHub Actions",
        None,
        [
            (
                "act",
                "nektos/act",
                "Tool for running GitHub Actions locally.",
            ),
            (
                "actionlint",
                "rhysd/actionlint",
                "Static checker for GitHub Actions workflow files. This snapshot last saw a push on 2026-04-19.",
            ),
            (
                "Cache",
                "actions/cache",
                "Official GitHub Action for caching dependencies and build outputs in workflows.",
            ),
            (
                "Checkout",
                "actions/checkout",
                "Official GitHub Action for checking out a repository in a workflow.",
            ),
            (
                "CodeQL",
                "github/codeql",
                "Libraries and queries that power CodeQL, used by security researchers and by GitHub's code scanning.",
            ),
            (
                "CodeQL Action",
                "github/codeql-action",
                "Official GitHub Actions for running CodeQL analysis in a workflow.",
            ),
            (
                "GitHub Script",
                "actions/github-script",
                "Official GitHub Action for writing workflow steps that script the GitHub API in JavaScript. This snapshot last saw a push on 2026-04-09.",
            ),
            (
                "GitHub ToolKit",
                "actions/toolkit",
                "Official toolkit of Node.js packages for developing GitHub Actions.",
            ),
            (
                "Release Action",
                "softprops/action-gh-release",
                "GitHub Action for creating GitHub Releases from a workflow.",
            ),
            (
                "Runner",
                "actions/runner",
                "Application that runs jobs from a GitHub Actions workflow, used for both GitHub-hosted and self-hosted runners.",
            ),
            (
                "Runner images",
                "actions/runner-images",
                "Source for the virtual machine images used by GitHub-hosted runners.",
            ),
            (
                "Super-Linter",
                "super-linter/super-linter",
                "Combination of multiple linters that can run as a GitHub Action or standalone.",
            ),
        ],
    ),
    (
        "Client libraries",
        None,
        [
            (
                "github-api",
                "hub4j/github-api",
                "Java client library for the GitHub API, previously published as kohsuke/github-api.",
            ),
            (
                "go-github",
                "google/go-github",
                "Go library for accessing the GitHub REST API.",
            ),
            (
                "Octokit.js",
                "octokit/octokit.js",
                "Official JavaScript and TypeScript SDK for the GitHub REST and GraphQL APIs.",
            ),
            (
                "Octokit.net",
                "octokit/octokit.net",
                "Official .NET SDK for the GitHub API. This snapshot last saw a push on 2025-01-08.",
            ),
            (
                "Octokit.rb",
                "octokit/octokit.rb",
                "Official Ruby SDK for the GitHub API. This snapshot last saw a push on 2026-01-12.",
            ),
            (
                "PyGithub",
                "PyGithub/PyGithub",
                "Python library for accessing the GitHub REST API.",
            ),
            (
                "REST API description",
                "github/rest-api-description",
                "OpenAPI description of GitHub's REST API, used to generate official client SDKs and documentation.",
            ),
        ],
    ),
    (
        "GitHub Copilot and MCP",
        None,
        [
            (
                "Awesome Copilot",
                "github/awesome-copilot",
                "Community collection of custom agents, instructions, skills, hooks, workflows and plugins for GitHub Copilot, with a searchable website and a machine-readable listing for agents.",
            ),
            (
                "Copilot CLI",
                "github/copilot-cli",
                "Official CLI that brings GitHub Copilot coding agent to the terminal, so you can build, debug and understand code through natural language conversations. GitHub reports no standard SPDX licence; the tree includes a custom GitHub Copilot CLI licence rather than an OSI licence.",
            ),
            (
                "Copilot for Xcode",
                "github/CopilotForXcode",
                "Open-source GitHub Copilot client for Xcode, providing completions, chat and agent-mode features for Swift, Objective-C and iOS or macOS development.",
            ),
            (
                "Copilot SDK",
                "github/copilot-sdk",
                "Multi-platform SDK for embedding the Copilot agent runtime in applications, with libraries for TypeScript, Python, Go, .NET, Java and Rust. The README says GitHub Copilot SDK is becoming Microsoft Copilot SDK and that the repository will move to the Microsoft organisation as part of a phased transition, with no immediate changes required for existing users.",
            ),
            (
                "Copilot.vim",
                "github/copilot.vim",
                "Vim and Neovim plugin for GitHub Copilot. The project is source-available; GitHub reports no standard SPDX licence and the licence file points to GitHub's terms of service and reserves all rights.",
            ),
            (
                "GitHub MCP Server",
                "github/github-mcp-server",
                "Official Model Context Protocol server that connects AI tools to GitHub, so an agent can read repositories, manage issues and pull requests, analyse code and automate workflows.",
            ),
            (
                "Preview SDK for Copilot Extensions",
                "copilot-extensions/preview-sdk.js",
                "JavaScript SDK for building a GitHub Copilot Extension as an agent, handling request verification, response formatting and API interactions. The README describes the API as alpha software under semantic versioning. This snapshot last saw a push on 2025-02-27.",
            ),
            (
                "Spark CLI",
                "github/gh-runtime-cli",
                "GitHub CLI extension that allows you to deploy to the GitHub runtime. GitHub Spark, the hosted product this extension deployed to, was deprecated on 31 August 2026. This snapshot last saw a push on 2026-04-08.",
            ),
            (
                "Spark Template",
                "github/spark-template",
                "Starter template for Spark development, described as a blank canvas with a minimal setup for building and testing Spark applications. The README says GitHub Spark was deprecated on 31 August 2026. The repository is archived. This snapshot last saw a push on 2026-09-17.",
            ),
        ],
    ),
    (
        "Copilot alternatives",
        None,
        [
            (
                "Aider",
                "Aider-AI/aider",
                "Command-line tool for pair programming with large language models, to start a new project or work on an existing codebase. This snapshot last saw a push on 2026-05-22.",
            ),
            (
                "Avante.nvim",
                "yetone/avante.nvim",
                "Neovim plugin that aims to provide an AI-assisted editing experience similar to Cursor.",
            ),
            (
                "Continue",
                "continuedev/continue",
                "Coding agent available as a CLI, a Visual Studio Code extension and a JetBrains plugin. The README says the continuedev/continue repository is no longer actively maintained and is read-only, and that a final 2.0.0 release was published. This snapshot last saw a push on 2026-07-21.",
            ),
            (
                "OpenCode",
                "anomalyco/opencode",
                "Open-source coding agent. The repository was previously published as sst/opencode.",
            ),
            (
                "Tabby",
                "TabbyML/tabby",
                "Self-hosted AI coding assistant presented as an open-source, on-premises alternative to GitHub Copilot, with a self-contained setup, an OpenAPI interface and support for consumer-grade GPUs. GitHub reports no standard SPDX licence; content outside the ee/ directory is Apache 2.0, and content under ee/ has a separate licence.",
            ),
            (
                "Void",
                "voideditor/void",
                "Open-source, VS Code-compatible editor that was positioned as a Copilot-style coding assistant. The README says Void is deprecated, no longer accepting contributions, and remains available as a reference for forking VS Code. The repository is archived. This snapshot last saw a push on 2026-06-02.",
            ),
        ],
    ),
    (
        "Probot and automation",
        None,
        [
            (
                "Create Pull Request",
                "peter-evans/create-pull-request",
                "GitHub Action that creates a pull request for changes committed to a repository during a workflow run.",
            ),
            (
                "Danger JS",
                "danger/danger-js",
                "JavaScript implementation of Danger, which runs during CI to help automate code-review checks.",
            ),
            (
                "Probot",
                "probot/probot",
                "Framework for building GitHub Apps that automate and improve GitHub repositories.",
            ),
            (
                "Release Drafter",
                "release-drafter/release-drafter",
                "GitHub Action that drafts the next release notes as pull requests are merged, using labels and pull request titles.",
            ),
            (
                "semantic-release",
                "semantic-release/semantic-release",
                "Fully automated version management and package publishing, driven by commit messages.",
            ),
        ],
    ),
    (
        "Pages, profiles and self-hosted runners",
        None,
        [
            (
                "Actions Runner Controller",
                "actions/actions-runner-controller",
                "Kubernetes controller for GitHub Actions self-hosted runners. The repository was previously published as actions-runner-controller/actions-runner-controller.",
            ),
            (
                "GitHub Pages action",
                "peaceiris/actions-gh-pages",
                "GitHub Action for deploying a project to GitHub Pages.",
            ),
            (
                "GitHub Pages Deploy Action",
                "JamesIves/github-pages-deploy-action",
                "GitHub Action that deploys a project to GitHub Pages by pushing production-ready files to a chosen branch, such as gh-pages or docs.",
            ),
            (
                "GitHub Pages gem",
                "github/pages-gem",
                "Official Ruby gem that bootstraps the dependencies for setting up and maintaining a local Jekyll environment that matches GitHub Pages.",
            ),
            (
                "GitHub Readme Stats",
                "anuraghazra/github-readme-stats",
                "Service that dynamically generates GitHub statistic cards for profile READMEs. The README says this repository is no longer maintained and points to GitHub Stats Extended as the actively maintained successor. This snapshot last saw a push on 2026-06-30.",
            ),
            (
                "GitHub Readme Streak Stats",
                "DenverCoder1/github-readme-streak-stats",
                "Service that displays total contributions, the current streak and the longest streak on a GitHub profile README.",
            ),
            (
                "GitHub Skyline",
                "github/gh-skyline",
                "Official GitHub CLI extension that generates a 3D-printable STL model of a GitHub contribution graph.",
            ),
            (
                "GitHub Stats Extended",
                "stats-organization/github-stats-extended",
                "Actively maintained successor of GitHub Readme Stats, which dynamically generates customisable GitHub statistic cards for profile READMEs.",
            ),
            (
                "Metrics",
                "lowlighter/metrics",
                "Infographics generator with many plugins and options for displaying GitHub account statistics as SVG, Markdown, PDF or JSON, including on a profile README. This snapshot last saw a push on 2023-12-18.",
            ),
        ],
    ),
]

INTRO = {
    "CLI and extensions": "The official gh CLI, a Go module for writing extensions, selected community extensions, official agentic workflows, the archived gh-copilot extension, and hub, the earlier Git wrapper that the official CLI largely replaced.\n",
    "GitHub Actions": "Official Actions toolkit and runner components, widely used official actions, CodeQL, a local runner, and a workflow linter.\n",
    "Client libraries": "Official Octokit SDKs, the OpenAPI description of GitHub's REST API, and widely used community clients in Go, Python and Java.\n",
    "GitHub Copilot and MCP": "Official GitHub Copilot CLI, SDK and editor plugins, the official GitHub MCP server, the Awesome Copilot collection of instructions and agents, an older SDK for Copilot Extensions, and the remaining public pieces of GitHub Spark. GitHub Spark was a closed hosted product for building micro-apps from natural language; it stopped accepting new users and apps on 4 August 2026 and was retired on 31 August 2026. The Spark SDK is published on npm as @github/spark under the MIT licence, but the package metadata does not link a public source repository, so it is not listed as a separate entry. Some official clients use a custom licence or GitHub's terms rather than an OSI licence. Microsoft 365 Copilot tools are listed in Awesome Craft Copilot.\n",
    "Copilot alternatives": "Open-source coding agents and assistants that can be used instead of GitHub Copilot. Several of these projects are unmaintained or archived and are flagged in the entry text.\n",
    "Probot and automation": "The Probot framework for GitHub Apps, plus popular tools that automate releases, versioning and pull-request workflows.\n",
    "Pages, profiles and self-hosted runners": "The official GitHub Pages gem, Actions that publish a site, a Kubernetes controller for self-hosted runners, and tools that generate profile README cards or a 3D contribution model. GitHub Readme Stats is no longer maintained; GitHub Stats Extended is the successor named in its README.\n",
}


RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- The Spark CLI and Spark Template entries were checked on 2026-11-28, using the same method as the 2026-11-16 snapshot.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
