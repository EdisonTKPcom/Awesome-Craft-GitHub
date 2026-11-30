<div align="center">

# Awesome Craft GitHub [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.

<img src="assets/craft-github.svg" alt="Pixel-art workshop with branch pipes, a three-stage actions pipeline and a pages board on a workbench, labelled CRAFT GITHUB" width="100%">

![Tools](https://img.shields.io/badge/tools-57-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-962.5k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-GitHub?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-GitHub?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub/commits/main)

</div>

Open-source tools can now cover a large part of a GitHub workflow: the official gh CLI and its extensions, GitHub Actions and runners, Octokit and other client libraries, the official GitHub MCP server, GitHub Copilot's CLI and SDK, community instruction collections, Copilot alternatives, Probot apps, and GitHub Pages and profile tooling. This list is about GitHub and GitHub Copilot, not Microsoft 365 Copilot; Microsoft 365 Copilot tools are listed in Awesome Craft Copilot. GitHub Spark, the hosted Copilot natural-language micro-app builder, is not open source and was deprecated on 31 August 2026; this list includes the remaining public template and CLI rather than the product itself. Every GitHub entry below was checked on 2026-11-16, and the Spark CLI and Spark Template entries were checked on 2026-11-28. Check each project's licence before you use it. Some official Copilot clients are source-available under GitHub's terms or a custom licence rather than an OSI licence, and those cases are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [CLI and extensions](#cli-and-extensions)
- [GitHub Actions](#github-actions)
- [Client libraries](#client-libraries)
- [GitHub Copilot and MCP](#github-copilot-and-mcp)
- [Copilot alternatives](#copilot-alternatives)
- [Probot and automation](#probot-and-automation)
- [Pages, profiles and self-hosted runners](#pages-profiles-and-self-hosted-runners)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">57</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">962.5k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">155.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">33/57</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">15</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">962.5k</span>) and combined forks (<span class="ev-est">155.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (57 of 57 entries for stars, 57 of 57 for forks).
- Pushed in the last 30 days (<span class="ev-est">33/57</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- The Spark CLI and Spark Template entries were checked on 2026-11-28, using the same method as the 2026-11-16 snapshot.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>OpenCode</b></td><td>Copilot alternatives</td><td align="right"><span class="ev-fact">227.2k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>GitHub Readme Stats</b></td><td>Pages, profiles and self-hosted runners</td><td align="right"><span class="ev-fact">79.8k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">🥉</td><td><b>act</b></td><td>GitHub Actions</td><td align="right"><span class="ev-fact">72.7k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">4</td><td><b>Aider</b></td><td>Copilot alternatives</td><td align="right"><span class="ev-fact">50.1k</span></td><td><code>████</code></td></tr>
<tr><td align="center">5</td><td><b>gh</b></td><td>CLI and extensions</td><td align="right"><span class="ev-fact">47.0k</span></td><td><code>████</code></td></tr>
<tr><td align="center">6</td><td><b>Awesome Copilot</b></td><td>GitHub Copilot and MCP</td><td align="right"><span class="ev-fact">41.2k</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>Continue</b></td><td>Copilot alternatives</td><td align="right"><span class="ev-fact">36.5k</span></td><td><code>███</code></td></tr>
<tr><td align="center">8</td><td><b>GitHub MCP Server</b></td><td>GitHub Copilot and MCP</td><td align="right"><span class="ev-fact">34.5k</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>Tabby</b></td><td>Copilot alternatives</td><td align="right"><span class="ev-fact">33.9k</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>Void</b></td><td>Copilot alternatives</td><td align="right"><span class="ev-fact">28.7k</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "CLI and extensions" : 91503
    "GitHub Actions" : 151208
    "Client libraries" : 36762
    "GitHub Copilot and MCP" : 116104
    "Copilot alternatives" : 394712
    "Probot and automation" : 46162
    "Pages, profiles and self-hosted runners" : 126091
```

### Licences

![MIT](https://img.shields.io/badge/MIT-43-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-5-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-3-64748b?style=flat-square) ![ISC](https://img.shields.io/badge/ISC-2-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![Unlicense](https://img.shields.io/badge/Unlicense-1-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-1-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with GitHub or GitHub Copilot. Some official Copilot clients use GitHub's terms or a custom CLI licence rather than an OSI licence. Mixed-licence repositories, including those with a separate licence under an ee/ directory, are also flagged in the entry text.

## CLI and extensions

The official gh CLI, a Go module for writing extensions, selected community extensions, official agentic workflows, the archived gh-copilot extension, and hub, the earlier Git wrapper that the official CLI largely replaced.

- [gh](https://github.com/cli/cli) - GitHub's official command-line tool, which brings pull requests, issues and other GitHub concepts to the terminal alongside Git. ![Stars](https://img.shields.io/github/stars/cli/cli?style=flat-square&label=%E2%AD%90)
- [gh-copilot](https://github.com/github/gh-copilot) - Former GitHub CLI extension for asking Copilot for assistance in the terminal. The README says GitHub Copilot in the CLI was deprecated on 25 October 2025 in favour of GitHub Copilot CLI. The repository is archived and GitHub reports no licence file. This snapshot last saw a push on 2025-10-30. ![Stars](https://img.shields.io/github/stars/github/gh-copilot?style=flat-square&label=%E2%AD%90)
- [gh-dash](https://github.com/dlvhdr/gh-dash) - GitHub CLI extension that provides a rich terminal UI for GitHub, designed so you can review pull requests and issues without leaving the terminal. ![Stars](https://img.shields.io/github/stars/dlvhdr/gh-dash?style=flat-square&label=%E2%AD%90)
- [gh-grep](https://github.com/k1LoW/gh-grep) - GitHub CLI extension that prints lines matching a pattern in repositories, using the GitHub API. ![Stars](https://img.shields.io/github/stars/k1LoW/gh-grep?style=flat-square&label=%E2%AD%90)
- [gh-markdown-preview](https://github.com/yusukebe/gh-markdown-preview) - GitHub CLI extension that starts a local web server and previews Markdown the way GitHub renders it, using GitHub's official Markdown rendering. ![Stars](https://img.shields.io/github/stars/yusukebe/gh-markdown-preview?style=flat-square&label=%E2%AD%90)
- [gh-notify](https://github.com/meiji163/gh-notify) - GitHub CLI extension for viewing GitHub notifications from the command line. This snapshot last saw a push on 2026-04-08. ![Stars](https://img.shields.io/github/stars/meiji163/gh-notify?style=flat-square&label=%E2%AD%90)
- [GitHub Agentic Workflows](https://github.com/github/gh-aw) - Official GitHub tooling for agentic workflows, described in the README as Actions plus an agent plus safety controls. ![Stars](https://img.shields.io/github/stars/github/gh-aw?style=flat-square&label=%E2%AD%90)
- [go-gh](https://github.com/cli/go-gh) - Collection of Go modules for authoring GitHub CLI extensions and for interacting with gh and the GitHub API from the command line, following GitHub CLI conventions by default. ![Stars](https://img.shields.io/github/stars/cli/go-gh?style=flat-square&label=%E2%AD%90)
- [hub](https://github.com/mislav/hub) - Command-line tool that wraps Git with extra features and commands for GitHub. The README points to the official GitHub CLI as a potentially more user-friendly interface and compares the two. This snapshot last saw a push on 2023-10-04. Stale: last push 2024-02-02, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/mislav/hub?style=flat-square&label=%E2%AD%90)

## GitHub Actions

Official Actions toolkit and runner components, widely used official actions, CodeQL, a local runner, and a workflow linter.

- [act](https://github.com/nektos/act) - Tool for running GitHub Actions locally. ![Stars](https://img.shields.io/github/stars/nektos/act?style=flat-square&label=%E2%AD%90)
- [actionlint](https://github.com/rhysd/actionlint) - Static checker for GitHub Actions workflow files. This snapshot last saw a push on 2026-04-19. ![Stars](https://img.shields.io/github/stars/rhysd/actionlint?style=flat-square&label=%E2%AD%90)
- [Cache](https://github.com/actions/cache) - Official GitHub Action for caching dependencies and build outputs in workflows. ![Stars](https://img.shields.io/github/stars/actions/cache?style=flat-square&label=%E2%AD%90)
- [Checkout](https://github.com/actions/checkout) - Official GitHub Action for checking out a repository in a workflow. ![Stars](https://img.shields.io/github/stars/actions/checkout?style=flat-square&label=%E2%AD%90)
- [CodeQL](https://github.com/github/codeql) - Libraries and queries that power CodeQL, used by security researchers and by GitHub's code scanning. ![Stars](https://img.shields.io/github/stars/github/codeql?style=flat-square&label=%E2%AD%90)
- [CodeQL Action](https://github.com/github/codeql-action) - Official GitHub Actions for running CodeQL analysis in a workflow. ![Stars](https://img.shields.io/github/stars/github/codeql-action?style=flat-square&label=%E2%AD%90)
- [GitHub Script](https://github.com/actions/github-script) - Official GitHub Action for writing workflow steps that script the GitHub API in JavaScript. This snapshot last saw a push on 2026-04-09. ![Stars](https://img.shields.io/github/stars/actions/github-script?style=flat-square&label=%E2%AD%90)
- [GitHub ToolKit](https://github.com/actions/toolkit) - Official toolkit of Node.js packages for developing GitHub Actions. ![Stars](https://img.shields.io/github/stars/actions/toolkit?style=flat-square&label=%E2%AD%90)
- [Release Action](https://github.com/softprops/action-gh-release) - GitHub Action for creating GitHub Releases from a workflow. ![Stars](https://img.shields.io/github/stars/softprops/action-gh-release?style=flat-square&label=%E2%AD%90)
- [Runner](https://github.com/actions/runner) - Application that runs jobs from a GitHub Actions workflow, used for both GitHub-hosted and self-hosted runners. ![Stars](https://img.shields.io/github/stars/actions/runner?style=flat-square&label=%E2%AD%90)
- [Runner images](https://github.com/actions/runner-images) - Source for the virtual machine images used by GitHub-hosted runners. ![Stars](https://img.shields.io/github/stars/actions/runner-images?style=flat-square&label=%E2%AD%90)
- [Super-Linter](https://github.com/super-linter/super-linter) - Combination of multiple linters that can run as a GitHub Action or standalone. ![Stars](https://img.shields.io/github/stars/super-linter/super-linter?style=flat-square&label=%E2%AD%90)

## Client libraries

Official Octokit SDKs, the OpenAPI description of GitHub's REST API, and widely used community clients in Go, Python and Java.

- [github-api](https://github.com/hub4j/github-api) - Java client library for the GitHub API, previously published as kohsuke/github-api. ![Stars](https://img.shields.io/github/stars/hub4j/github-api?style=flat-square&label=%E2%AD%90)
- [go-github](https://github.com/google/go-github) - Go library for accessing the GitHub REST API. ![Stars](https://img.shields.io/github/stars/google/go-github?style=flat-square&label=%E2%AD%90)
- [Octokit.js](https://github.com/octokit/octokit.js) - Official JavaScript and TypeScript SDK for the GitHub REST and GraphQL APIs. ![Stars](https://img.shields.io/github/stars/octokit/octokit.js?style=flat-square&label=%E2%AD%90)
- [Octokit.net](https://github.com/octokit/octokit.net) - Official .NET SDK for the GitHub API. This snapshot last saw a push on 2025-01-08. ![Stars](https://img.shields.io/github/stars/octokit/octokit.net?style=flat-square&label=%E2%AD%90)
- [Octokit.rb](https://github.com/octokit/octokit.rb) - Official Ruby SDK for the GitHub API. This snapshot last saw a push on 2026-01-12. ![Stars](https://img.shields.io/github/stars/octokit/octokit.rb?style=flat-square&label=%E2%AD%90)
- [PyGithub](https://github.com/PyGithub/PyGithub) - Python library for accessing the GitHub REST API. ![Stars](https://img.shields.io/github/stars/PyGithub/PyGithub?style=flat-square&label=%E2%AD%90)
- [REST API description](https://github.com/github/rest-api-description) - OpenAPI description of GitHub's REST API, used to generate official client SDKs and documentation. ![Stars](https://img.shields.io/github/stars/github/rest-api-description?style=flat-square&label=%E2%AD%90)

## GitHub Copilot and MCP

Official GitHub Copilot CLI, SDK and editor plugins, the official GitHub MCP server, the Awesome Copilot collection of instructions and agents, an older SDK for Copilot Extensions, and the remaining public pieces of GitHub Spark. GitHub Spark was a closed hosted product for building micro-apps from natural language; it stopped accepting new users and apps on 4 August 2026 and was retired on 31 August 2026. The Spark SDK is published on npm as @github/spark under the MIT licence, but the package metadata does not link a public source repository, so it is not listed as a separate entry. Some official clients use a custom licence or GitHub's terms rather than an OSI licence. Microsoft 365 Copilot tools are listed in Awesome Craft Copilot.

- [Awesome Copilot](https://github.com/github/awesome-copilot) - Community collection of custom agents, instructions, skills, hooks, workflows and plugins for GitHub Copilot, with a searchable website and a machine-readable listing for agents. ![Stars](https://img.shields.io/github/stars/github/awesome-copilot?style=flat-square&label=%E2%AD%90)
- [Copilot CLI](https://github.com/github/copilot-cli) - Official CLI that brings GitHub Copilot coding agent to the terminal, so you can build, debug and understand code through natural language conversations. GitHub reports no standard SPDX licence; the tree includes a custom GitHub Copilot CLI licence rather than an OSI licence. ![Stars](https://img.shields.io/github/stars/github/copilot-cli?style=flat-square&label=%E2%AD%90)
- [Copilot for Xcode](https://github.com/github/CopilotForXcode) - Open-source GitHub Copilot client for Xcode, providing completions, chat and agent-mode features for Swift, Objective-C and iOS or macOS development. ![Stars](https://img.shields.io/github/stars/github/CopilotForXcode?style=flat-square&label=%E2%AD%90)
- [Copilot SDK](https://github.com/microsoft/copilot-sdk) - Multi-platform SDK for embedding the Copilot agent runtime in applications, with libraries for TypeScript, Python, Go, .NET, Java and Rust. The README says GitHub Copilot SDK is becoming Microsoft Copilot SDK and that the repository will move to the Microsoft organisation as part of a phased transition, with no immediate changes required for existing users. ![Stars](https://img.shields.io/github/stars/microsoft/copilot-sdk?style=flat-square&label=%E2%AD%90)
- [Copilot.vim](https://github.com/github/copilot.vim) - Vim and Neovim plugin for GitHub Copilot. The project is source-available; GitHub reports no standard SPDX licence and the licence file points to GitHub's terms of service and reserves all rights. ![Stars](https://img.shields.io/github/stars/github/copilot.vim?style=flat-square&label=%E2%AD%90)
- [GitHub MCP Server](https://github.com/github/github-mcp-server) - Official Model Context Protocol server that connects AI tools to GitHub, so an agent can read repositories, manage issues and pull requests, analyse code and automate workflows. ![Stars](https://img.shields.io/github/stars/github/github-mcp-server?style=flat-square&label=%E2%AD%90)
- [Preview SDK for Copilot Extensions](https://github.com/copilot-extensions/preview-sdk.js) - JavaScript SDK for building a GitHub Copilot Extension as an agent, handling request verification, response formatting and API interactions. The README describes the API as alpha software under semantic versioning. This snapshot last saw a push on 2025-02-27. ![Stars](https://img.shields.io/github/stars/copilot-extensions/preview-sdk.js?style=flat-square&label=%E2%AD%90)
- [Spark CLI](https://github.com/github/gh-runtime-cli) - GitHub CLI extension that allows you to deploy to the GitHub runtime. GitHub Spark, the hosted product this extension deployed to, was deprecated on 31 August 2026. This snapshot last saw a push on 2026-04-08. ![Stars](https://img.shields.io/github/stars/github/gh-runtime-cli?style=flat-square&label=%E2%AD%90)
- [Spark Template](https://github.com/github/spark-template) - Starter template for Spark development, described as a blank canvas with a minimal setup for building and testing Spark applications. The README says GitHub Spark was deprecated on 31 August 2026. The repository is archived. This snapshot last saw a push on 2026-09-17. ![Stars](https://img.shields.io/github/stars/github/spark-template?style=flat-square&label=%E2%AD%90)

## Copilot alternatives

Open-source coding agents and assistants that can be used instead of GitHub Copilot. Several of these projects are unmaintained or archived and are flagged in the entry text.

- [Aider](https://github.com/Aider-AI/aider) - Command-line tool for pair programming with large language models, to start a new project or work on an existing codebase. This snapshot last saw a push on 2026-05-22. ![Stars](https://img.shields.io/github/stars/Aider-AI/aider?style=flat-square&label=%E2%AD%90)
- [Avante.nvim](https://github.com/avante-corp/avante.nvim) - Neovim plugin that aims to provide an AI-assisted editing experience similar to Cursor. ![Stars](https://img.shields.io/github/stars/avante-corp/avante.nvim?style=flat-square&label=%E2%AD%90)
- [Continue](https://github.com/continuedev/continue) - Coding agent available as a CLI, a Visual Studio Code extension and a JetBrains plugin. The README says the continuedev/continue repository is no longer actively maintained and is read-only, and that a final 2.0.0 release was published. This snapshot last saw a push on 2026-07-21. ![Stars](https://img.shields.io/github/stars/continuedev/continue?style=flat-square&label=%E2%AD%90)
- [OpenCode](https://github.com/anomalyco/opencode) - Open-source coding agent. The repository was previously published as sst/opencode. ![Stars](https://img.shields.io/github/stars/anomalyco/opencode?style=flat-square&label=%E2%AD%90)
- [Tabby](https://github.com/TabbyML/tabby) - Self-hosted AI coding assistant presented as an open-source, on-premises alternative to GitHub Copilot, with a self-contained setup, an OpenAPI interface and support for consumer-grade GPUs. GitHub reports no standard SPDX licence; content outside the ee/ directory is Apache 2.0, and content under ee/ has a separate licence. ![Stars](https://img.shields.io/github/stars/TabbyML/tabby?style=flat-square&label=%E2%AD%90)
- [Void](https://github.com/voideditor/void) - Open-source, VS Code-compatible editor that was positioned as a Copilot-style coding assistant. The README says Void is deprecated, no longer accepting contributions, and remains available as a reference for forking VS Code. The repository is archived. This snapshot last saw a push on 2026-06-02. ![Stars](https://img.shields.io/github/stars/voideditor/void?style=flat-square&label=%E2%AD%90)

## Probot and automation

The Probot framework for GitHub Apps, plus popular tools that automate releases, versioning and pull-request workflows.

- [Create Pull Request](https://github.com/peter-evans/create-pull-request) - GitHub Action that creates a pull request for changes committed to a repository during a workflow run. ![Stars](https://img.shields.io/github/stars/peter-evans/create-pull-request?style=flat-square&label=%E2%AD%90)
- [Danger JS](https://github.com/danger/danger-js) - JavaScript implementation of Danger, which runs during CI to help automate code-review checks. ![Stars](https://img.shields.io/github/stars/danger/danger-js?style=flat-square&label=%E2%AD%90)
- [Probot](https://github.com/probot/probot) - Framework for building GitHub Apps that automate and improve GitHub repositories. ![Stars](https://img.shields.io/github/stars/probot/probot?style=flat-square&label=%E2%AD%90)
- [Release Drafter](https://github.com/release-drafter/release-drafter) - GitHub Action that drafts the next release notes as pull requests are merged, using labels and pull request titles. ![Stars](https://img.shields.io/github/stars/release-drafter/release-drafter?style=flat-square&label=%E2%AD%90)
- [semantic-release](https://github.com/semantic-release/semantic-release) - Fully automated version management and package publishing, driven by commit messages. ![Stars](https://img.shields.io/github/stars/semantic-release/semantic-release?style=flat-square&label=%E2%AD%90)

## Pages, profiles and self-hosted runners

The official GitHub Pages gem, Actions that publish a site, a Kubernetes controller for self-hosted runners, and tools that generate profile README cards or a 3D contribution model. GitHub Readme Stats is no longer maintained; GitHub Stats Extended is the successor named in its README.

- [Actions Runner Controller](https://github.com/actions/actions-runner-controller) - Kubernetes controller for GitHub Actions self-hosted runners. The repository was previously published as actions-runner-controller/actions-runner-controller. ![Stars](https://img.shields.io/github/stars/actions/actions-runner-controller?style=flat-square&label=%E2%AD%90)
- [GitHub Pages action](https://github.com/peaceiris/actions-gh-pages) - GitHub Action for deploying a project to GitHub Pages. ![Stars](https://img.shields.io/github/stars/peaceiris/actions-gh-pages?style=flat-square&label=%E2%AD%90)
- [GitHub Pages Deploy Action](https://github.com/JamesIves/github-pages-deploy-action) - GitHub Action that deploys a project to GitHub Pages by pushing production-ready files to a chosen branch, such as gh-pages or docs. ![Stars](https://img.shields.io/github/stars/JamesIves/github-pages-deploy-action?style=flat-square&label=%E2%AD%90)
- [GitHub Pages gem](https://github.com/github/pages-gem) - Official Ruby gem that bootstraps the dependencies for setting up and maintaining a local Jekyll environment that matches GitHub Pages. ![Stars](https://img.shields.io/github/stars/github/pages-gem?style=flat-square&label=%E2%AD%90)
- [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) - Service that dynamically generates GitHub statistic cards for profile READMEs. The README says this repository is no longer maintained and points to GitHub Stats Extended as the actively maintained successor. This snapshot last saw a push on 2026-06-30. ![Stars](https://img.shields.io/github/stars/anuraghazra/github-readme-stats?style=flat-square&label=%E2%AD%90)
- [GitHub Readme Streak Stats](https://github.com/DenverCoder1/github-readme-streak-stats) - Service that displays total contributions, the current streak and the longest streak on a GitHub profile README. ![Stars](https://img.shields.io/github/stars/DenverCoder1/github-readme-streak-stats?style=flat-square&label=%E2%AD%90)
- [GitHub Skyline](https://github.com/github/gh-skyline) - Official GitHub CLI extension that generates a 3D-printable STL model of a GitHub contribution graph. ![Stars](https://img.shields.io/github/stars/github/gh-skyline?style=flat-square&label=%E2%AD%90)
- [GitHub Stats Extended](https://github.com/stats-organization/github-stats-extended) - Actively maintained successor of GitHub Readme Stats, which dynamically generates customisable GitHub statistic cards for profile READMEs. ![Stars](https://img.shields.io/github/stars/stats-organization/github-stats-extended?style=flat-square&label=%E2%AD%90)
- [Metrics](https://github.com/lowlighter/metrics) - Infographics generator with many plugins and options for displaying GitHub account statistics as SVG, Markdown, PDF or JSON, including on a profile README. This snapshot last saw a push on 2023-12-18. ![Stars](https://img.shields.io/github/stars/lowlighter/metrics?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-GitHub&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-GitHub&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
