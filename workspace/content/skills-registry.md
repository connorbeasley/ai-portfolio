# Skills Registry

Every skill or tool that can appear on the site. `id` is the fixture primary key and never changes. Only rows with status `confirmed` are written to `skills.json`. Intake confirms or adds rows; ids are grouped by category with gaps for new ones.

Categories: `ai-tool`, `framework`, `language`, `platform`, `concept` (labels in build 02 `models.md`).

| id | slug | name | category | order | status | used by (slugs) | note (shown on Skills page) |
|---|---|---|---|---|---|---|---|
| 1 | chatbase | Chatbase | ai-tool | 1 | confirmed | (site assistant, build 10) | Powers the chat assistant on every page of this site. |
| 2 | n8n | n8n | ai-tool | 2 | confirmed | job-search-agent, handyman-agent |
| 3 | google-ai-studio | Google AI Studio | ai-tool | 3 | confirmed | ai-studio-media |
| 4 | claude-code | Claude Code | ai-tool | 4 | confirmed | pickleball-league |
| 5 | claude | Claude | ai-tool | 5 | confirmed | job-search-agent (Claude Haiku 5.5 inside n8n), handyman-agent (Claude Sonnet 4.6 inside n8n), pickleball-league |
| 6 | chatgpt | ChatGPT | ai-tool | 6 | confirmed | (setup: me), ai-studio-media |
| 7 | microsoft-copilot | Microsoft Copilot | ai-tool | 7 | confirmed | (setup: me) |
| 8 | gemini | Gemini | ai-tool | 8 | confirmed | ai-studio-media |
| 10 | django | Django | framework | 1 | confirmed | pickleball-league |
| 11 | bootstrap | Bootstrap | framework | 2 | confirmed | pickleball-league |
| 12 | langchain | LangChain | framework | 3 | confirmed | langchain-agent |
| 13 | scikit-learn | scikit-learn | framework | 4 | confirmed | ml-scikit-learn |
| 14 | pandas | pandas | framework | 5 | confirmed | ml-scikit-learn |
| 20 | python | Python | language | 1 | confirmed | pickleball-league |
| 21 | html-css | HTML and CSS | language | 2 | confirmed | pickleball-league |
| 22 | sql | SQL | language | 3 | confirmed | (setup: me) |
| 30 | git-github | Git and GitHub | platform | 1 | confirmed | pickleball-league |
| 31 | render | Render | platform | 2 | confirmed | pickleball-league |
| 32 | sqlite | SQLite | platform | 3 | confirmed | pickleball-league |
| 33 | vs-code | VS Code | platform | 4 | confirmed | pickleball-league |
| 34 | jupyter | Jupyter / Colab notebooks | platform | 5 | candidate | ml-scikit-learn |
| 35 | excel | Excel (financial modeling, VBA) | platform | 6 | confirmed | (setup: me) |
| 36 | power-bi | Power BI | platform | 7 | confirmed | (setup: me) |
| 37 | sigma-bi | Sigma BI | platform | 8 | confirmed | (setup: me) |
| 38 | financial-data-platforms | Bloomberg, FactSet, Capital IQ, LSEG | platform | 9 | confirmed | (setup: me) |
| 39 | google-sheets | Google Sheets | platform | 10 | confirmed | job-search-agent |
| 40 | prompt-engineering | Prompt engineering | concept | 1 | confirmed | (site assistant, build 10) |
| 41 | knowledge-bases | Knowledge base design (RAG) | concept | 2 | confirmed | (site assistant, build 10) |
| 42 | spec-driven-development | Spec-driven development with AI | concept | 3 | confirmed | pickleball-league |
| 43 | workflow-automation | Workflow automation | concept | 4 | confirmed | job-search-agent, handyman-agent |
| 44 | ai-agents | AI agents and tool use | concept | 5 | confirmed | job-search-agent, handyman-agent, langchain-agent (also on resume) |
| 45 | model-evaluation | Model training and evaluation | concept | 6 | confirmed | ml-scikit-learn |
| 46 | requirements-gathering | Requirements gathering | concept | 7 | confirmed | pickleball-league |
| 47 | valuation | Valuation | concept | 8 | confirmed | (setup: me) |
| 48 | equity-research | Equity research | concept | 9 | confirmed | (setup: me) |
| 49 | financial-modeling | Financial modeling | concept | 10 | confirmed | (setup: me) |
| 50 | credit-analysis | Credit analysis | concept | 11 | confirmed | (setup: me) |
| 51 | api-integration | API integration | concept | 12 | confirmed | job-search-agent (Adzuna jobs API, Google OAuth) |
| 52 | image-video-generation | AI image and video generation | concept | 13 | confirmed | ai-studio-media |

## Rules

- `candidate` means "probably used, not yet confirmed by intake." Intake changes it to `confirmed` or deletes the row.
- New skill: next free id in its category's range (1 to 9 AI tools, 10 to 19 frameworks, 20 to 29 languages, 30 to 39 platforms, 40 to 59 concepts).
- `used by` is a planning note. The real link comes from each project fixture's `tools` list.
- Skills I add during `setup` (Excel, SQL, etc.) get `confirmed` and an empty `used by`.
- `note` is optional. Content 03-load copies it into `skills.json`; a blank note is `""`. Rows with no note cell have a blank note.
