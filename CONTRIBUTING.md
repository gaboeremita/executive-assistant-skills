# Contributing

Corrections, better explanations and new skills are welcome. For a new skill or a large change, open an issue first, so that we agree on what it should do.

## Setup

You need Node 26 or newer.

```bash
npm install
```

```bash
npm run dev
```

`npm run dev` starts the server and restarts it when a file in `src`, `skills` or `shared` changes.

## Changing a skill

- **Keep it general.** Name no real company, database, table or app. Examples are about invented companies.
- **Explain why.** An agent follows an instruction better when it knows the reason for it.
- **Write each rule once.** What applies to every review goes in `shared`, and what is particular to one goes in its folder.
- **Describe problems, and recommend nothing.** The reader of a report decides what to do.
- **Try it.** Ask an agent a question that needs the part you changed, and compare the figures in its answer with queries of your own. Say in the pull request what you asked and what changed.

## Adding a skill

1. Create `skills/<name>/SKILL.md`. The folder and the `name` in the header have to match, as the [Agent Skills specification](https://agentskills.io/specification) asks.
2. Say in `description` what the skill does and when to use it. The agent chooses the skill by reading only that.
3. Point to the guides in `shared` the way the other skills do, in the text and in `metadata.shared`.
4. Put longer material in `references`, and say in `SKILL.md` when to open each file.
5. Add the skill to the table in the [README](README.md#skills).

The server reads every folder in `skills` when it starts, and refuses to start when one breaks the format.

## Before you open a pull request

```bash
npm run check
```

It runs the type check, the linter, the formatting check and the tests. CI runs the same on every pull request. `npm run format` fixes the formatting.

Keep each commit to one logical change, and never commit `.env` or real company data.

By taking part, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
