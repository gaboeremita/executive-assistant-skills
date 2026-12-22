# Executive Assistant Skills

Skills that teach an AI assistant how to analyze a business, served over the Model Context Protocol (MCP) with its [skills extension](https://agentskills.io). Each skill is a method for one kind of analysis: steps to follow, guides for each part, and in some of them tested Python code that does the calculations.

The skills work with any company. The assistant maps the company's own tables to them, and takes its rules from the company's documents.

## Skills

| Skill                         | What it does                                                                                                                                                                                        |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `comprehensive-budget-review` | Compares results with the budget, finds what moved profit and which causes the data proves, compares the options for what to decide next, and writes a short answer or a full report for executives |
| `sales-performance-review`    | Explains how sales are doing against the targets and the year before, and which products, prices, customers, sellers and channels are behind it, without telling the company what to do             |

## What an assistant needs

- An MCP client that reads skills, such as [VERA](https://github.com/gaboeremita/laravel-vera).
- A tool that queries the company's data.
- The company's documents, best with a tool that searches them: its rules, goals and priorities decide what the skill recommends.
- A place to run Python 3.14 with pandas 3 and NumPy 2, where the skill's `scripts` folder can be imported.
- For full reports: subagents, a reviewer and charts. Without them, the assistant does each step itself.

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
skills/comprehensive-budget-review/
├── SKILL.md                  when to use it, the steps and the rules
├── references/
│   ├── data.md               the data it needs and how to load it
│   ├── method.md             how to run the calculations and read them
│   ├── investigations/       a guide for each area a subagent studies
│   ├── decision.md           how to compare the options of a decision
│   ├── report.md             how to write the short answer and the report
│   └── review.md             what the reviewer has to check
└── scripts/
    ├── budget_analysis/      the comparison with the budget
    └── decision_analysis/    the comparison of the options of any decision
```

The header of `SKILL.md` can have `long-task: 'true'` under `metadata`, for work that takes many steps. VERA gives the assistant more steps for it.

What several skills have in common is written once, in `shared`, outside their folders. `analysis-standards.md` holds how to check figures, prove causes and write a report. A skill uses one of these files by naming it in the same header, and VERA then adds its text to the skill's instructions:

```yaml
metadata:
  shared: analysis-standards.md
```

The server offers each shared file as the MCP resource `shared://<name>`, with its SHA-256 digest under `vera/digest` in `_meta`.

The assistant reads `SKILL.md` first and opens each other file when it needs it. The code stops with an explanation when the data would give a wrong answer, such as a missing month or parts that don't add up to their total.

## Tests

The server, its types and its style:

```bash
npm run check
```

The calculations, on two made-up companies that keep their books in different ways. They need the packages in `tests/skills/requirements.txt`:

```bash
npm run test:skills
```

## Try a skill on a made-up company

`evals/questions.md` has questions to ask an assistant, and what a good answer contains. They are about the two companies of the `adventure-works` repository:

- **Adventure Works Cycles** is the one to work with. Its data is large and messy, as in a real company.
- **Halden Skincare** is small, its dates never change and its right answers are known. Use it once a skill works, to see that it does as well on another company.
