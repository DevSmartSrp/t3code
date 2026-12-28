# SRP case study on t3code — unofficial fork

> **Unofficial.** This is a fork of [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
> made solely as a case study for the **SRP — Smart Repository Protocol**,
> created by **Marcus Frossard Teixeira**
> ([github.com/DevSmartSrp/smart-repository-protocol](https://github.com/DevSmartSrp/smart-repository-protocol)).
> It is not affiliated with or endorsed by T3 Tools, Inc., it does not use
> T3 Code branding beyond truthful plain-text attribution, and it changes
> **no source code**: it only adds a `.srp/` knowledge layer and this file.
> T3 Code source remains under its MIT license; the SRP material added here
> follows the SRP licenses (specification/documentation CC BY 4.0,
> schemas/validator Apache-2.0, authorship credit required).

## The question

T3 Code is the control plane for coding agents: it runs Claude Code, Codex
and other agents on your machine, with desktop/web/mobile clients, a
worktree per thread, checkpoints, permission modes and MCP access for
outside agents. It already governs *execution* remarkably well — scoped
sessions where delegation only narrows, per-RPC authorization, honest
provider capabilities, retained events that must stay decodable across
upgrades.

What no repository declares today, in machine-readable form, is the other
half: **what this repository promised, to whom, what is still unknown, and
what requires human approval before it changes.** That knowledge lives in
prose (`AGENTS.md`), chat history and maintainers' heads. An agent reads
the code and guesses the rest.

SRP is a protocol for that layer: every repository also becomes a
structured knowledge unit — canonical identity, declared contracts with
consumers, knowledge with provenance and confidence, formal unknowns with
an owner and a resolution condition, and System Changes that declare
impact before a break reaches production. Three principles: *discovering
is not authorizing*, *one single truth* (the owner declares, consumers
cite), and *prove before expanding*.

## What this fork adds

Only `.srp/` plus this file, built **from the public documentation alone**
(README, `CONTRIBUTING.md`, `docs/internals/01_architecture.md`,
`03_providers.md`, `04_environment-auth.md`, permission modes and outside
agents docs, read on 2026-12-28). No t3code code was executed to produce
it, and every record says so.

- `.srp/manifest.yaml` — one manifest, repository identity, capabilities,
  and build/test commands declared as explicit `unknown` (not verified,
  never invented).
- `.srp/identity/` — six components with stable identities: server,
  contracts, client-runtime, provider adapters, clients, outside agents.
- `.srp/contracts/` — four declared contracts with provider and consumers:
  the client↔server wire contract (`packages/contracts`), provider
  capabilities, retained events, and external MCP access. Compatibility is
  declared `unknown` in all four: from outside, nobody can honestly claim
  more, and the protocol makes that a formal unknown instead of a guess.
- `.srp/knowledge/` — five rules with provenance and confidence, e.g.
  "authentication does not authorize a method" and "declare only
  capabilities the provider actually supports" — SRP principles the T3
  codebase already practices, now citable by an agent before it edits.
- `.srp/agent-contract.yaml` — what an agent may read, propose and change
  without approval, what requires a human, and what is never allowed,
  mapped onto T3's own permission modes (Supervised / Auto-accept edits /
  Auto / Full access). Full access does not erase `requires_human_approval`:
  discovering is not authorizing.
- `.srp/changes/` — one **hypothetical** System Change (adding an optional
  field to a retained event), showing the declaration SRP requires —
  affected contracts, consumers, compatibility with persisted history,
  rollback — before the change, not after the break.
- `.srp/discovery.json` — how another agent or repository discovers this
  structure, with authorization explicitly required.

Identities use the provisional authority `srp.example.org`: they are local
to this study. Canonical identity is only born with a real authority — if
the project ever adopted SRP, the owners would mint identities under their
own authority and these would be replaced, never reused.

## Validation

Validated with the SRP reference validator (structural check of the
implemented subset — not an official conformance seal, and not proof of
real-world operation):

```text
$ srp validate .
"ok": true
19 files checked, 0 errors, 6 warnings
```

All six warnings are the explicit unknowns working as designed: two
unverified commands and four contracts whose compatibility an outsider
cannot claim. A protocol whose thesis is honest structured knowledge
should surface its own unknowns first.

## What this proves — and what it does not

It proves the SRP repository profile can describe a large, real,
fast-moving monorepo (24k+ commits at reading time) from its public
documentation, that the description validates mechanically, and that the
layer complements rather than duplicates what T3 Code already does: T3
governs execution, SRP governs repository knowledge.

It does **not** prove SRP in operation: no agent has yet worked this
repository under the protocol, no System Change has been communicated to
real consumers, and the overlay was inferred from docs, not declared by
the owners. SRP v0.1.0 is a foundational draft; its local/simulated base
is proven, real operation is not. This fork is one step of that proof,
done in public, with the scoreboard visible.

## Why a fork and not a pull request

The project's `CONTRIBUTING.md` is explicit: external PRs are for bug
fixes, feature and architecture proposals belong in Ideas discussions, and
forks under MIT with their own branding are welcome. This study respects
that boundary. If the maintainers ever want a native "repository contract
preflight" — the server reading a project's declared contracts and
unknowns when a thread opens — that is their call to make, with this fork
as evidence of what the layer would contain.
