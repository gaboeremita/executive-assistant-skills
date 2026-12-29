# Executive Assistant Skills

Instructions that an AI agent, such as Claude Code, follows to review how a company is doing and explain why.

The agent brings the tools: it queries the company's data, runs programs and writes. The skills bring the method: which questions a review has to answer, what to check before trusting a figure, how to tell a proven cause from a likely one, and what belongs in the report.

For example, you ask "Write the full report on our finances last year." The agent opens the financial review, finds where the profit changed, looks for the cause in the records, and says how sure it is.

## Skills

| Skill                           | Questions it answers                                                                                                                       |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `sales-performance-review`      | How much are we selling, and how is that changing? Which products, customers and sellers are behind it? Can it last?                       |
| `financial-performance-review`  | Are we making money? What moved the profit? Can we pay what we owe? How may the year end?                                                  |
| `operations-performance-review` | Is work finished on time and done well? Do suppliers send what we need? Is there too much or too little stock? Can we meet the work ahead? |
| `company-performance-review`    | Is the company getting closer to its goals? How do its areas affect each other? Where is it heading?                                       |

Each skill produces a full report, and the agent opens it only when you ask for the full report, a complete review or the skill by name. It answers other questions, and requests for a simple report, directly from the data. The reports explain what is happening and why, and leave the decisions to the reader.

## What the agent needs

- Access to the company's records, such as a database it can query. Read-only access is enough.
- A way to run programs, such as Python, for the calculations.

These are optional:

- **The company's documents,** with its goals, budget, definitions and limits. Without targets, the skills compare with the year before.
- **Subagents,** to study several questions at once. Without them, the agent takes the questions one at a time.
- **Charts,** which the skills recommend for most reports.

## Install the skills

The skills follow the [Agent Skills](https://agentskills.io) format, which many agents can read from a folder. Clone this repo and copy `skills` and `shared` to the place where your agent looks for skills. For Claude Code:

```bash
mkdir -p ~/.claude && cp -R skills shared ~/.claude/
```

Copy both folders, and keep them next to each other: every skill uses the two guides in `shared`.

## Or serve them over MCP

The repo also has a server, for agents that load skills over the Model Context Protocol (MCP). The [list of MCP clients](https://modelcontextprotocol.io/extensions/client-matrix) shows which ones support skills.

It needs Node 26 or newer.

```bash
npm install
```

```bash
npm run dev
```

Or with Docker:

```bash
docker compose up -d
```

The skills are at `http://localhost:3002/mcp`. By default, the server only answers this computer. It has no token, and holds no company data. `PORT` changes the port.

## What a skill contains

```text
shared/
├── analysis-standards.md      how to check figures, prove causes and write a report
└── sql-guide.md               how to write queries that return right totals and run fast
skills/financial-performance-review/
├── SKILL.md                   when to use it, and the steps
└── references/
    ├── splits.md              how to split a change in profit into its parts
    └── example-report.md      a complete report about an invented company
```

The agent reads `SKILL.md` first. It tells the agent to read the two guides in `shared` before the first step, and when to open the files in `references`.

The server offers each guide as the MCP resource `shared://<name>`, such as `shared://sql-guide.md`.

## Use them in VERA

[VERA](https://github.com/gaboeremita/laravel-vera) is an app for creating AI assistants. Add the address of the server on its MCP Servers page, connect an assistant to it, and tick the skills the assistant can use.

VERA reads two fields under `metadata` in the header of `SKILL.md`:

- `shared` names the guides, separated by spaces. VERA adds their texts to the skill's instructions, so the assistant doesn't have to open them. It checks each one against the SHA-256 digest that the server gives under `vera/digest` in the resource's `_meta`.
- `long-task: 'true'` gives the assistant more steps, for work that takes many.

## Tests

The server, its types and its style:

```bash
npm run check
```

## Contributing

Corrections, ideas and new skills are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to change or add a skill, and everyone who takes part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Security

Report vulnerabilities privately, as [SECURITY.md](SECURITY.md) explains. It also says how to use the skills safely.

## License

MIT. See [LICENSE](LICENSE).
