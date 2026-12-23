<p align="center">
  <img src="docs/assets/readme/logo.svg" alt="Baton Herdr logo: a conductor raising a baton in front of a crowd" width="220">
</p>

<h1 align="center">baton-herdr</h1>

<p align="center">
  Queue the work. Walk away.
</p>

<p align="center">
  <a href="https://www.agensi.io/r/SELMANZDEMIR?to=/skills/baton-never-lose-a-claude-code-task-to-usage-limits"><img src="https://img.shields.io/badge/Get%20it%20on-Agensi-2563eb" alt="Get it on Agensi"></a>
  <a href="https://github.com/selorito/baton-herdr/actions/workflows/ci.yml"><img src="https://github.com/selorito/baton-herdr/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/selorito/baton-herdr/releases/latest"><img src="https://img.shields.io/github/v/release/selorito/baton-herdr" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-BUSL--1.1-blue.svg" alt="License: BUSL-1.1"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python 3.12+"></a>
  <a href="Cargo.toml"><img src="https://img.shields.io/badge/rust-1.98%2B-orange.svg" alt="Rust 1.98+"></a>
</p>

**Coding agents that keep working while you are away.** baton runs a queue of coding tasks on
Claude Code, Codex CLI and OpenCode in [herdr](https://github.com/herdrdev/herdr), several at
once, and keeps them moving: when an agent hits its usage limit, crashes or stalls, baton
resumes the task or hands it to another agent, and tells you on Telegram.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/handoff-dark.webp">
  <img alt="An example run on three lanes. Claude Code starts the task at 13:10 and hits its usage limit at 14:02. baton passes the task to Codex, which is told what was already done and finishes at 14:31. Claude Code stays limited until 16:30; OpenCode is free, next in line" src="docs/assets/readme/handoff-light.webp">
</picture>

| | |
|---|---|
| **Keeps going past limits** | Limits, crashes and stalls are recovered on their own: the same session resumed, the task handed on with what was done, or, with every agent limited, resumed at the first reset. |
| **Work side by side** | Several tasks at once, a project's independent steps in their own git worktrees, merged back. A ten-task queue finishes three times sooner. |
| **Projects from your phone** | "/new a site for my cafe": an agent plans it, you start the plan, the result comes back with a link and a screenshot. |
| **Ask in your own words** | "why is t-42 stuck?", "build me a…": a model on your machine reads it; answers come from the log, work starts only from a button. |
| **Spends the right budget** | Agents chosen by what each has left; routine steps on a cheaper model, moved up when they fail. |
| **Safe to leave alone** | Risky commands ask you first, secrets are masked, and every decision is in an event log with its reason. |

> **License:** source-available from 1.5.0 (BUSL-1.1). Production use needs a
> [commercial license](LICENSE-COMMERCIAL.md); see [Licensing](#licensing).

> **Easiest way to run it:** get the [baton skill on Agensi](https://www.agensi.io/r/SELMANZDEMIR?to=/skills/baton-never-lose-a-claude-code-task-to-usage-limits).
> Your coding agent installs baton with checked downloads, runs `baton doctor` and fixes what
> it finds, connects the Telegram bot, and queues, cancels and retargets tasks for you.
> Updates included, and buying it keeps baton maintained.

## See it run

![baton running a task on the real Claude Code, with the approval asked and given on Telegram](docs/assets/baton-demo.gif)

A real run: Claude Code adds a function and its test, baton asks on Telegram before the
tests run, and the task completes. Sped-up parts are marked in the picture.

The full demo video (39 s): https://youtu.be/n8ng7doyO1A

![baton handing a task from Claude Code to Codex in herdr](docs/assets/demo.gif)

Simulated agents; reproduce with `just demo`.

<!-- Real run, recorded on a phone: Telegram notices for a hand-off and a finished task.
     Add it as docs/assets/telegram.gif (or .mp4 linked from here) when it exists. -->

## Why

Subscription coding agents stop when their usage window runs out, and a long task left
unattended stops with them. Moving the task by hand means noticing it first, then telling
the next agent what was done.

Other herdr tools cover parts of this:
- [claude-auto-retry-herdr](https://github.com/kil9/claude-auto-retry-herdr) waits for
  Claude's reset and retries the same session;
- [herdr-codex-handoff](https://github.com/TeXmeijin/herdr-codex-handoff) continues a task
  in a new Codex pane when you press a key;
- [herdr-supervisor](https://github.com/hao1939/herdr-supervisor) has an LLM agent decide
  how to help workers reach their goals.

baton does the recovery across agents on its own. Its decisions are plain, tested code,
and each one is recorded with its reason in an event log.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/recovery-dark.webp">
  <img alt="What baton does when an agent stops. Usage limit with another agent free: the next agent takes over. Every agent limited: wait for the first reset, then resume the same session. Crash: resume the same session, twice per task, then ask you. Stall, nothing moving for 15 minutes: resume the same session. A question or a risky command: ask on Telegram and hold the task" src="docs/assets/readme/recovery-light.webp">
</picture>

## Quickstart

On Linux, WSL or macOS (Windows without WSL: `install.ps1`, beta), with the agents you want
installed and signed in to once by you:

```bash
curl -fsSLO https://raw.githubusercontent.com/selorito/baton-herdr/v1.5.1/install.sh
bash install.sh     # uv, herdr (checksum checked) and baton; asks before each step
```

Every system, step by step: [docs/INSTALL.md](docs/INSTALL.md).

`baton setup` walks through the rest:
- downloads `baton-detect` if it is missing;
- installs herdr's integrations for the agents it finds;
- writes the config with those agents and your time zone;
- sets up Telegram (it finds your chat once you write to the bot);
- writes the policy;
- installs and starts the service.

It keeps what exists, so it is safe to run again. Then:

```bash
baton task add "power function" -C ~/src/calc -i "Add power(a, b) to calc.py with a test."
```

`baton status` shows the board, `herdr --session baton` shows the agents at work, and
`baton doctor` says what is missing and how to fix it. Setting up a lab or a team:
[docs/kurulum.md](docs/kurulum.md) (Turkish). More detail: [Install](#install),
[Operate](#operate).

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/how-dark.webp">
  <img alt="You ask from Telegram or the terminal. batond, one Python process, holds the queue, budget, recovery and policy. It writes each decision to an append-only SQLite event log, then types into the agents' panes in herdr. baton-detect, in Rust, reads each screen and reports the state back to batond" src="docs/assets/readme/how-light.webp">
</picture>

batond is one Python process. It opens panes in herdr and types into them through herdr's
socket API, the way you would. It reads each agent's screen to know what the agent is
doing:
- working;
- waiting for a decision;
- limited until a given time;
- gone.

Every observation and decision is appended to an event log first, then acted on.
Afterwards, the log answers "why did this task move to Codex at 14:02?".

On a usage limit, the task goes to the next available agent, with a note that earlier work
is in the directory. If every agent is limited, it waits for the first reset and resumes the
same session. A crash or a stall resumes the agent's own session, twice per task by default.

**[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** follows one task from `task add` to the
done notice, with the file and function behind each step.

## Results

`just bench` runs baton's own loop, scheduler, detection and recovery against simulated
agents, on simulated time. It uses 50 one-task worlds per scenario and seed 1
([full results](bench/results/2026-10-17.md); the model and its limits are in
[bench/README.md](bench/README.md)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/results-dark.webp">
  <img alt="Benchmark on simulated agents, 50 runs of each case; finished without a person and median time back to work. Usage limit: 100 %, 6.0 s. Crash: 86 %, 4.7 s. Hang: 100 %, 14.5 min. Both agents limited in turn: 100 %, 11.6 min. Every agent limited: 100 %, 26 min. Slow answer: 100 %, no false alarm. A ten-task queue takes 2 h 22 min one task at a time and 47 min with the default two sessions per agent" src="docs/assets/readme/results-light.webp">
</picture>

<details>
<summary>The full table, and what the figures mean</summary>

| Scenario | Done without a person | Stop → work goes on (median) | Steps redone per stop |
|---|---:|---:|---:|
| Usage limit mid-task, another agent free | 100 % | 6.0 s | 1.00 |
| Crash, 1–3 times | 86 % (the rest: a third crash, sent to you by policy) | 4.7 s | 1.00 |
| Hang (screen says "working", nothing moves) | 100 % | 14.5 min (was 53 min) | 1.00 |
| Hang, usage not collected | 100 % | 29.5 min | 1.00 |
| Long response (5–10 min, still screen, not a hang) | 100 %, no false alarm | – | – |
| Both agents hit limits in turn | 100 % | 11.6 min | 0.94 |
| Every agent limited, wait for the reset | 100 % | 26 min (work resumes 35 s after the reset) | 0.50 |

- **Limits** are acted on as soon as herdr reports the screen. baton's own delay is zero in
  the simulation; herdr's is not modelled.
- **A hang** is a working agent whose screen (counters and spinners aside) and recorded
  tokens both stay still for 15 minutes ([ADR 0014](docs/adr/0014-stall-detection.md)).
  That is longer than either agent's own request timeout. Before this rule, only the
  one-hour turn timeout caught hangs ([earlier results](bench/results/2026-10-05.md)).
- **Budget-aware choice**, measured before parallel work
  ([that run](bench/results/2026-10-05-2.md)) on 30 queues of ten tasks with Claude's window 40–80 %
  used:
  - with `claude_window_tokens` set, mid-task limits dropped from 30 to 7, and counted
    tokens fell by 1.9 %;
  - with a 20 % reserve, limits dropped to 0, and tokens fell by 3.5 %;
  - learning the cap from a limit alone changed nothing within one window.

</details>

These are baton's mechanics under a stated model, not measurements of real agents.

## Telegram

1. Create a bot with [@BotFather](https://t.me/BotFather) and put its token in
   `~/.config/baton/.env`: `BATON_TELEGRAM__BOT_TOKEN=...`
2. Send the bot a message. Then open `https://api.telegram.org/bot<token>/getUpdates`:
   - `message.chat.id` is your `chat_id`;
   - `message.from.id` is your `owner_id`.
3. Set both under `[telegram]`, then run `systemctl --user restart baton`.

Each notice starts with the task's title and ends with its id. One that needs you starts
with a label above the title: 🔐 Needs approval, ❓ Needs answer, ❗ Needs you, ⏸ Stalled,
⚠ Stopped, ⛔ All agents limited.


- **Started**: the agent, and why the scheduler chose it.
- **Moved**: from which agent to which, and why. For a usage limit, also when it lifts, in
  your time zone.
- **Needs you / stopped**: the question or the error, with the last lines of the agent's
  screen.
- **Done**: how long the task took, the tokens its attempt used, the files it changed (at
  most five), and the agent's budget left.

Permission prompts carry Approve / Deny buttons. For Claude's prompts other than a shell
command (reading outside the project, for example), Approve picks the choice that allows it
this once, read from the screen when you press it; a choice that would change Claude's
settings for good is never pressed. To answer a question, reply to it; a
message that is not a reply reaches no agent, and the bot says so.

Only what needs you makes a sound: permission prompts, questions, and every agent being
limited. The other notices arrive silently.
`/new <request>` starts a project (below), `/status` lists open tasks and agents, and
`/budget` shows what each agent has left. `/tier <task> economy|premium` sets the tier a
task runs in ([Tiers](#tiers-routine-work-on-a-cheaper-model)). `baton task cancel <task>`
drops a task you no longer want.

Two safeguards:
- Messages from anyone but `owner_id`, or from another chat, are ignored.
- Anything shaped like a secret is masked before it is sent: API keys, tokens, private
  keys, `password=…`, and the bot's own token.

The same actions work from the CLI: `baton approve|deny <task>`,
`baton answer <task> "…"`. Each one applies only to the prompt you were shown, at most
once, and only after baton has verified the pane still hosts that agent session
([ADR 0009](docs/adr/0009-remote-operator-actions.md)).

## Projects from Telegram

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/project-dark.webp">
  <img alt="You send /new with your request. An agent plans at most eight steps. You press Start, or cancel. Agents build, with independent steps side by side and then merged. The finished project comes back on Telegram with a link and a screenshot" src="docs/assets/readme/project-light.webp">
</picture>

```
/new a one-page website for my cafe, with the menu and opening hours
```

1. baton makes `~/dev/baton-projects/<name>-<id>`, a git repository, and asks an agent to
   plan the request. The agent writes the plan only, and may ask you a question first.
2. **📋 Plan ready** comes to Telegram: a summary and at most eight steps, with **Start**
   and **Cancel**. Nothing runs before you press Start.
3. Each step is an ordinary task, run after the one before it. Limits, hand-offs, stalls,
   permission prompts and questions work as for any task.
4. **✅ Project done** comes when the last step has: the files the project changed, a link
   to its page (`index.html` at the top, or in `dist/`, `build/`, `public/`, `site/`), and
   a screenshot of that page.

The link points to a read-only preview batond serves over the projects root. It serves
files only: no listings, nothing hidden (`.git`, `.baton`, `.env`), nothing a link points
to outside the projects. By default it listens on `127.0.0.1`, which a phone cannot reach.
To open links from a phone on your network, set `[projects] preview_host = "0.0.0.0"`:
links then name this machine's address as it is when they are sent, which a router may
change after a restart. Anyone on that network can then read the projects' pages.

Add the projects root to `trusted_dirs` in `policy.yaml`, or agents ask before each test
or build there. `baton doctor` checks this, the preview, and the browser for screenshots.
From the terminal: `baton project new "<request>"`, `baton project start|cancel <plan task>`
([ADR 0016](docs/adr/0016-projects-from-telegram.md)).

## Budget

```
$ baton budget
claude: ~61% left (estimate against [budget] claude_window_tokens) · 5h window 1.2M of ~3.1M tokens, resets ~16:40
codex: 99% left · 5h 0% used · weekly 1% used, resets 23:37

Next task: claude: first in preference order, ~61% left (estimate).
```

- **Codex** reports its own rate-limit windows in its logs.
- **Claude Code** reports its five-hour and weekly windows only to a status line. The
  Claude sessions baton starts get one (`baton-detect statusline`), which shows
  `5h 23% · 7d 54%` and records the figures; your own Claude sessions are not changed
  ([ADR 0015](docs/adr/0015-claude-limits-from-status-line.md)).
- Until a baton session has reported, baton estimates Claude's five-hour window from the
  tokens it recorded. The cap comes from `[budget] claude_window_tokens`, or from the last
  limit baton saw. Estimates are always marked as such.

The scheduler keeps your preference order. An agent with less than `reserve_percent`
(default 10) left goes behind the others. A low budget never stops a task; only a limit the
agent actually hits does. Every choice is logged as `task.agent_chosen`, with its reason
([ADR 0012](docs/adr/0012-remaining-budget.md)).

Limits belong to an account, and the figures above move only once responses are written.
So tasks started side by side would all see the same "12% left". Each running attempt
therefore reserves what it is expected to spend still: the median of its agent's last
finished attempts of the same kind and tier, less what its session has spent. The reserve
is compared with what is left after that, and an agent below it runs one task at a time.
`/budget` and the reason line show it: `62% left, ~41% after 2 running`
([ADR 0019](docs/adr/0019-budget-for-parallel-sessions.md)).

## Tiers: routine work on a cheaper model

Most of a project is routine: a page, a test, a rename. The **economy** tier runs that work
on the same agents with a cheaper model or flags, and moves a task up to **premium** (the
agent's usual model) when the cheap run fails. Without a `[tiers]` section every task is
premium and nothing changes.

```toml
[tiers]
roles = { step = "economy" }      # plan on the usual model, build on the cheaper one
economy_fallback = "premium"      # no agent has an economy profile: "premium" or "wait"

[tiers.economy]
claude = { model = "haiku" }      # a model, flags (args = [...]), or both

[tiers.escalation]                # the defaults
after = 1                         # economy failures before premium
on = ["stalled", "crashed", "failed_start"]
economy_stall_minutes = 10
```

```mermaid
flowchart LR
    T[task] --> K{tier}
    K -->|"its own (/tier, #economy, --tier)"| C
    K -->|"else its kind's ([tiers] roles)"| C
    C[choose_agent<br/>economy: agents with an<br/>economy profile first] --> P[ProviderBackend.profile<br/>agent, tier, kind]
    P --> L["launch: claude --model haiku<br/>attempt.started tier=economy"]
    L --> X{stalled, crashed,<br/>failed to start?}
    X -->|"crash: resume in economy first"| L
    X -->|"after N: task.escalated"| U["same agent, premium,<br/>fresh session + hand-off prompt"]
```

- **Choice.** An economy task goes first to an agent with an economy profile, in your
  preference order. The reason line ends with `Economy: haiku.`, or with `Premium: codex has
  no economy profile.` when it runs premium instead.
- **Moving up.** An economy attempt that stalls, crashes or fails to start counts. A crash
  is resumed in economy first. After `after` of them the task goes on in premium on the
  same agent, in a fresh session, and the notice says **⬆ Moved up to premium on claude**.
  Limits and sign-ins never move a task up: both tiers use the same account.
- **By hand.** `/tier t-… economy|premium` or `baton task tier` apply from the next attempt;
  economy undoes a move up. `/new … #economy` (or `#premium`) and
  `baton project new --tier` set a whole project's tier. `/status` marks `(economy)` and
  `(⬆premium)`.
- **Budget.** Economy shares the agent's account and limits; it spends them more slowly.
  Reservations are learned per tier.

Agents start from a launch profile that a `ProviderBackend` gives for an agent, a tier and
a kind of task. The built-in `DirectBackend` starts the agents as installed. A gateway or a
local model would be another backend, without changes to the scheduler
([ADR 0020](docs/adr/0020-task-tiers-and-provider-backends.md)).

## Ask in your own words

With a model on this machine ([Ollama](https://ollama.com)), the Telegram bot reads plain
messages too ([ADR 0021](docs/adr/0021-natural-language-assistant.md)):

```
you:   t-1a2b3c4d neden takıldı?
baton: Claude 15 dakika boyunca ekranda değişiklik ve token olmadan durdu.
       Kaynak: #4, a-3c88babd

you:   kafem için menülü tek sayfalık bir site yap
baton: 📝 Proje önerisi … Nerede · Ajan (şu an) · Katman      [Başlat] [Düzenle] [İptal]

you:   cancel the cafe task
baton: 🛑 Cancel t-1a2b3c4d "Cafe menu page" (running, claude)?   [Cancel it] [Keep it]
```

- **The model only interprets.** It has no files, shell or herdr. Its answer must fit a
  JSON schema of five intents (small talk, status, a project, a cancel, a change of tier),
  or it is treated as small talk saying it did not understand. Nothing it writes is acted on by itself.
- **Status comes from the log.** A "why" is explained from a digest of the log, citing the
  events it relied on; a citation the digest does not hold is dropped. The digest never
  holds instructions, screens, directories or secrets. A plain question ("t-… ne
  durumda?", "what is running?") is answered by baton itself, at once.
- **Projects come as a card.** **Start** does exactly what `/new` does, once; the plan then
  comes for your approval as usual. **Edit** takes your next message as the change. A
  request missing something gets a question instead.
- **Stop words act at once.** "dur", "iptal", "stop", alone or with "hemen" or
  "hepsini", cancel the work under way without a card, read by baton before the model
  (ADR 0024). With several pieces running, a button for each and one for all.
- **Cancels and tiers come as a card too.** "t-1a2b3c4d'yi iptal et", "cancel the cafe
  task", "t-1a2b3c4d ucuz modelde çalışsın": the card names the task and what will
  happen, and its button does exactly what `/cancel` or `/tier` does. baton, not the
  model, finds the task; a name that fits no open task, or several, gets a question.
- **Work in a directory you name** ("~/src/calc içinde calc.py'ye bölme ekle", or a
  project's id) comes as a card too, with the directory, a title and the instructions;
  **Start** adds one task there, as `baton task add` does. Only a directory inside the
  policy's `trusted_dirs`, or a project baton made, is offered; anything else is refused
  with the reason. baton never creates, moves or deletes a directory for it.
- **One message at a time**, within `timeout_seconds`; Telegram shows "typing…".
  Answers in the language you write in.

```toml
[assistant]
backend = "ollama"
model = "qwen3.5:4b"   # ollama pull qwen3.5:4b
```

Measured on a 15 GB laptop without a GPU (`docs/devlog/2026-10-22-assistant-on-ollama.md`):
12 of 12 test messages read right; about 10 s a model answer; `qwen3.5:4b` holds 3.8 GB
while loaded, a 9B model 6.7 GB. Without `[assistant]` the bot answers plain messages as
before. `baton doctor` checks Ollama and the model.

## Policy

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/policy-dark.webp">
  <img alt="Who answers a permission prompt. baton, anywhere: commands that only read, such as ls, cat and git status. baton, in folders you trust: tests and builds, such as pytest and make. You, on Telegram: rm, git push, --force, curl, sudo and anything no rule matches. A chained command is split and its strictest part wins" src="docs/assets/readme/policy-light.webp">
</picture>

Agents ask before running shell commands. baton answers the harmless ones itself and sends
you the rest ([ADR 0013](docs/adr/0013-permission-policy.md)).

- **Allowed** by default: only commands that read (`ls`, `cat`, `grep`, `git status`,
  `git diff`, …).
- **Allowed only in your `trusted_dirs`**: tests and builds (`pytest`, `cargo test`,
  `npm test`, `make`, …). They run the project's own code, which can do anything, so
  whether to trust it is your call, made once per repository. Elsewhere they ask.
- **Asked** by default:
  - deleting (`rm`), pushing (`git push`), forcing (`--force`);
  - history rewrites, migrations, `sudo`;
  - downloads (`curl`, `wget`, package installs, `git clone`);
  - anything no rule matches.
- **Your rules and `trusted_dirs`** go in `~/.config/baton/policy.yaml`
  ([example](policy.example.yaml)). Rules are tried first and may `allow`, `ask` or
  `deny` by shell pattern or regex, per agent.

A command is split where the shell would split it, and the strictest part wins, so
`pytest && git push` asks. These always ask:
- command substitution;
- redirection to a file;
- anything baton cannot read with certainty.

```
$ baton policy check "pytest -q" --dir ~/src/other
ask: pytest -q: runs the project's own code (tests, builds), so it is allowed only in trusted_dirs, and /home/you/src/other is not one
```

Each decision is logged as `attempt.permission_decided`, with the rule and the reason.
Upgrading from 0.1, where every prompt came to you: `baton doctor` warns until a
`policy.yaml` exists, and `[policy] enabled = false` restores the old behaviour. In v1 the
policy reads Claude Code's Bash prompts and Codex's command approvals (a command that fits
on one line). File edits, wrapped Codex commands and OpenCode prompts still come to you.

## Limitations and terms

- **One machine.** Linux and WSL1 are supported; WSL2, macOS and native Windows are beta
  ([support matrix](docs/INSTALL.md)). Tasks run side by side, two sessions per agent by default
  (ADR 0017), but never two in one directory.
- **Screen reading.** baton reads agents' screens. A new agent version can change a screen
  baton relies on; the rules are tested against recorded screens in `fixtures/`, so a
  change shows up as a failing test once recorded, not before.
- **Hangs** take 15 minutes to catch (30 without usage collection): long enough not to
  mistake a slow response for one.
- **Claude's budget** is Claude's own figure only from the sessions baton starts, as of
  their last response; before the first one it is an estimate. Codex's is its own figure.
- **baton-detect must run.** Without it, batond keeps herdr's working and blocked states but
  finishes and hands off nothing until it is back. `baton doctor` checks it.
- **Codex updates itself.** herdr calls Codex idle from its window title, even before
  Codex has drawn its screen and while its update chooser is open
  ([herdr#4811](https://github.com/herdrdev/herdr/issues/4811)). baton waits for Codex's
  composer before typing and answers the chooser with Skip. Codex also updates its own
  background server: when that runs a newer version than the `codex` command, `codex`
  stops at start-up until the command is updated too (`npm install -g @openai/codex`), and
  baton sees each attempt crash.
- **Telegram** was tested live with a phone (2026-10-06) against fake agents: buttons,
  replies, hand-off, stall, `/status`, `/budget`, sounds, and updates from anyone but
  `owner_id` ignored. Real agents' screens were not part of that run.
- **Projects** run side by side only the steps their plan marks as independent; a merge that
  conflicts costs a merge task. A plan is only as good as the agent that wrote it. Eight steps
  at most keeps it reviewable on a phone.

baton drives the official, unmodified agent CLIs in a terminal, and never touches their
credentials ([ADR 0005](docs/adr/0005-automation-boundaries.md)). It does not rotate
accounts or evade limits: it waits for them or moves on. Your use of each agent is still
governed by its vendor's terms; read them before you let baton run unattended:
[Anthropic](https://code.claude.com/docs/en/legal-and-compliance),
[OpenAI](https://openai.com/policies/row-terms-of-use/). Notes and sources:
[docs/research/agents.md](docs/research/agents.md).

## Roadmap

- **Next:**
  - record Codex 0.160's working screen, so baton tells its idle without herdr's help.
- **After v1:** Gemini CLI; a web panel and REST API, each with its own ADR.

Details: [docs/ROADMAP.md](docs/ROADMAP.md).

## Engineering notes

- **Event sourcing.** The SQLite log is append-only, enforced by the database. The board,
  the budget and a re-attach after a restart are all folded from it:
  - [ADR 0002](docs/adr/0002-event-log-as-source-of-truth.md);
  - `core/projection.py`;
  - the restart tests in `tests/integration/test_slice0.py`.
- **Pure decisions, thin runner.** Turn steps, recovery plans, agent choice and the policy
  are functions over data, tested as tables (`scheduler/turn.py`, `recovery/policy.py`,
  `budget/choice.py`, `policy/rules.py`). Import contracts keep `core/` free of I/O
  ([pyproject.toml](pyproject.toml), `lint-imports` in CI).
- **Strangler migration to Rust**
  ([ADR 0011](docs/adr/0011-baton-detect-in-rust.md)). The screen classifier was
  rewritten in Rust behind the same JSON contract (`schemas/`).
  - A parity test held it equal to the Python one on 1,949 screens.
  - Then batond ran both in `shadow` mode on real tasks with Claude Code and Codex,
    logging any disagreement. There was none.
  - Then the Python rules were removed.
  - Look-around rules run with a backtracking limit, and a test feeds them hostile
    screens.
- **Golden and mutation tests.**
  - [`test_classify_golden.py`](tests/integration/test_classify_golden.py) checks the
    binary's answers on 1,949 screens against
    [`tests/golden/classify.jsonl`](tests/golden/classify.jsonl). The screens are:
    - every recorded capture under every host state;
    - reset times around DST changes in seven zones;
    - edge cases.

    The answers were pinned while the Python and Rust classifiers agreed on all of them.
  - The same file deletes or loosens each rule in turn (19 mutants, loaded with
    `classify --rules`). Each one must change some answer, so no rule goes untested.
- **Evidence before rules.** Every detection rule cites a recorded screen in
  [fixtures/](fixtures/), captured with a masking tool and audited for paths, emails and
  keys in CI.
- **Reproducible benchmark.** The real loop runs on simulated time, so the same seed gives
  the same report ([bench/](bench/README.md)).
- **Decisions on record:** [ADRs 0001–0025](docs/adr/README.md). Examples:
  - automation boundaries ([0005](docs/adr/0005-automation-boundaries.md));
  - attempt identity vs. location ([0006](docs/adr/0006-attempt-identity-and-location.md));
  - remote actions ([0009](docs/adr/0009-remote-operator-actions.md));
  - Rust for reasons other than speed ([0011](docs/adr/0011-baton-detect-in-rust.md));
  - budget as a preference, not a gate ([0012](docs/adr/0012-remaining-budget.md));
  - the permission policy ([0013](docs/adr/0013-permission-policy.md)).

## Install

You need (every system step by step: [docs/INSTALL.md](docs/INSTALL.md)):
- Linux, macOS, Windows with WSL2, WSL1 where virtualization is off (see [WSL1](#wsl1)
  below), or native Windows (beta, ADR 0025);
- [uv](https://docs.astral.sh/uv/);
- [herdr](https://github.com/herdrdev/herdr) 0.9.1 or later;
- the agents you want to use (Claude Code, Codex CLI, OpenCode), each signed in once by
  you.

`baton-detect`, the Rust helper, comes either from a release or from source:

```bash
# From the release of your baton version (no Rust toolchain needed): baton setup
# downloads the one for this system and checks it against the release's SHA256SUMS.
baton setup

# Or from source:
cargo install --path crates/baton-detect --locked
```

baton itself installs with `uv tool install .` from a checkout, or from the wheel attached
to a release (`uv tool install ./baton_herdr-*.whl`). `baton setup` does every step below
for you; by hand they are:

```bash
herdr integration install claude      # and codex / opencode: baton needs the session ids
herdr integration install codex       # these integrations report
mkdir -p ~/.config/baton && cp baton.example.toml ~/.config/baton/baton.toml
baton doctor
```

### WSL1

herdr cannot see a pane's processes on WSL1, so baton reads them itself
(`[herdr] process_detection = "auto"`), and the database uses SQLite's rollback journal
instead of WAL (ADR 0022). Neither needs a setting; `baton doctor` says so on a `wsl1` line.

WSL1 has no systemd, and it ends every process of the distribution when the last
`wsl.exe` attached to it exits, so batond must run under a `wsl.exe` that stays. There,
`baton service install` (and `baton setup`) writes `~/.local/bin/baton-wsl1-start`, which
runs the herdr server and batond and restarts each after it exits, and prints the
PowerShell command that registers the Windows scheduled task `baton` to run it: at boot
and at logon, signed in or not, with no time limit, restarted every minute after a
failure. baton never runs Windows commands itself; paste that command into PowerShell as
administrator.

- `baton service status` shows whether the script is installed and whether herdr's
  server and batond run;
- the logs are in `~/.local/state/baton/` (`daemon.log`, `herdr-server.log`,
  `wsl1-start.log`);
- `baton service uninstall` removes the script and prints the command that removes the
  task.

Edit `~/.config/baton/baton.toml`. At least set `[scheduler] agents` (in order of
preference) and `timezone`, because agents print limit reset times in local time. baton
reads `./baton.toml` if there is one, otherwise `~/.config/baton/baton.toml`;
`BATON_CONFIG` overrides both. Secrets go in `~/.config/baton/.env` (see `.env.example`).

`baton doctor` checks:
- the config and the database;
- herdr and its integrations;
- the agents on `PATH`;
- `baton-detect`, the policy file, the time zone and Telegram.

It says how to fix what is missing.

## Operate

- **Service:** `baton service install` writes two systemd user units:
  - `baton-herdr.service` runs a herdr server in the `baton` session;
  - `baton.service` runs `baton daemon` against it.

  Enable them with `systemctl --user enable --now baton.service` and
  `loginctl enable-linger "$USER"`. `baton service status` says what is installed and
  running; `baton service uninstall` stops and removes the units. On WSL1 a Windows
  scheduled task runs a start script instead ([WSL1](#wsl1)).
- **Foreground:** start `herdr --session baton server &` from a plain terminal, not from
  inside an agent, then `baton daemon`.
- **Watch:**
  - `herdr --session baton` shows the agents;
  - `journalctl --user -u baton -f` shows batond's log;
  - `baton status` shows the board.
- **Data:** the event log is at `~/.local/share/baton/baton.db` (`[database] path`).
- **Screen classifier:** `baton-detect classify` (`[detector] binary`). If it stops
  answering, batond logs "detector unavailable" and retries every minute.
- **Upgrade:** `git pull && uv tool install --force . && cargo install --path
  crates/baton-detect --locked && systemctl --user restart baton`.
- **Stop:** `systemctl --user stop baton baton-herdr`.

## Development

You need [uv](https://docs.astral.sh/uv/), a stable Rust toolchain and
[just](https://just.systems/).

```bash
uv sync          # .venv with Python 3.12 and all dependencies
just check       # what CI runs: lint, types, import contracts, Python and Rust tests, fixture audit
just bench       # the benchmark → bench/results/<date>.md
just demo        # record docs/assets/demo.gif: a throwaway herdr, fake agents, real batond
just smoke       # optional: live test against an installed herdr, in a throwaway session
```

`just smoke` never touches a herdr session you have open, starts no agent, and is not part
of CI.

- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).
- Contributors: [CONTRIBUTORS.md](CONTRIBUTORS.md).
- Guidelines for coding agents: [CLAUDE.md](CLAUDE.md).
- Changes: [CHANGELOG.md](CHANGELOG.md).

## Licensing

From version 1.5.0, baton is source-available under the
[Business Source License 1.1](LICENSE): you may read, copy, modify and test the code, but
not use it in production. Production use needs the
[commercial license](LICENSE-COMMERCIAL.md), which you can buy on
[Agensi](https://www.agensi.io/r/SELMANZDEMIR). Each version becomes Apache-2.0 four years
after it is published.

baton 1.4.0 and earlier stay under [Apache-2.0](https://github.com/selorito/baton-herdr/blob/v1.4.0/LICENSE).
The files in `fixtures/herdr/` are herdr's, under its own Apache-2.0 license.
