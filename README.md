# Executive Assistant Skills

Skills in the [Agent Skills](https://agentskills.io) format that teach an AI assistant how to analyze a business, served over the Model Context Protocol (MCP) with its skills extension. Each skill is a method for one kind of analysis: the steps to follow, what to look for, and how to split a change into its parts. The assistant writes the queries and programs itself, for the data it finds.

The skills work with any company. The assistant maps the company's own tables to them, and takes its rules from the company's documents.

## Skills

| Skill                           | What it does                                                                                                                                                                                                                          |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `company-performance-review`    | Explains whether the whole company is getting closer to its goals and priorities, what connects the results of its areas, which ones help one part and harm another, and where it is heading, without telling the company what to do  |
| `financial-performance-review`  | Explains how profit, margin and expenses are doing against the budget and the year before, what moved them, whether the company can pay what it owes and keep going, and how the year may end, without telling the company what to do |
| `operations-performance-review` | Explains whether work is finished on time and well, how suppliers perform and whether there is too much or too little stock, and what is behind it, without telling the company what to do                                            |
| `sales-performance-review`      | Explains how sales are doing against the targets and the year before, and which products, prices, customers, sellers and channels are behind it, and whether the trend can last, without telling the company what to do               |

## What an assistant needs

- An MCP client that reads skills, such as [VERA](https://github.com/gaboeremita/laravel-vera).
- A tool that queries the company's data.
- The company's documents, best with a tool that searches them: its goals, definitions and limits come before the usual ones.
- A place to run programs, such as Python with pandas.
- For full reports: charts, and subagents to study several questions at once. Without subagents, the assistant takes the questions one at a time.

## Run the server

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

The skills are at `http://localhost:3002/mcp`. The server only answers this computer, has no token, and holds no company data. `PORT` changes the port.

In VERA, add that address on the MCP Servers page, connect the assistant to it, and tick the skills it can use.

## What a skill contains

```text
skills/financial-performance-review/
├── SKILL.md        when to use it, and the steps
└── references/
    ├── splits.md          how to split a change in profit into its parts
    └── example-report.md  a complete report about an invented company
```

The assistant reads `SKILL.md` first, and opens the files in `references` when it needs them.

The header of `SKILL.md` can have `long-task: 'true'` under `metadata`, for work that takes many steps. VERA gives the assistant more steps for it.

What several skills have in common is written once, in `shared`, outside their folders. `analysis-standards.md` holds how to check figures, prove causes and write a report, and `sql-guide.md` how to write queries that return right totals and run fast. A skill uses these files by naming them in the same header, separated by spaces, and VERA then adds their texts to the skill's instructions:

```yaml
metadata:
  shared: analysis-standards.md sql-guide.md
```

The server offers each shared file as the MCP resource `shared://<name>`, with its SHA-256 digest under `vera/digest` in `_meta`.

## Tests

The server, its types and its style:

```bash
npm run check
```
