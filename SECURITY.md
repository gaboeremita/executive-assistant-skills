# Security Policy

## Supported versions

Only the latest commit on `main` is maintained.

## Reporting a vulnerability

**Do not open a public issue for a vulnerability.** [Report it privately on GitHub](https://github.com/gaboeremita/executive-assistant-skills/security/advisories/new).

Include what you can of the following:

- What the problem is, and what someone could do with it
- The steps to reproduce it
- The skill, guide or file it affects
- A fix, if you have one in mind

You will get an answer within 72 hours, and a status within 7 days. The problem is made public after there is a fix, with credit to you if you want it.

## Scope

In scope:

- The server gives access to files outside `skills` and `shared`
- A request can stop the server or run code in it
- An instruction in a skill or guide leads an agent to change, delete or expose data

Out of scope:

- Problems in the agent, its model or the database it uses
- A server that its owner opened to other computers without protection of their own

## Using the skills safely

- **Give the agent read-only access to the company's data.** The skills only need to read.
- **Keep the server on your own computer.** It has no token, and by default it only answers the computer it runs on. `HOST` changes that, so protect it yourself when you set it.
- **Read a skill before you install it,** also the ones here. An agent follows what it says.
