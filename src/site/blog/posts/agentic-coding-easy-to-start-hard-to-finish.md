---
title: "Agentic coding is easy to start, hard to finish"
description: "Herdwright is a Claude Code and OpenCode orchestrator that takes each task through planning, build, QA and review — so finishing is checked, not assumed."
date: 2026-12-13
layout: layouts/post.njk
permalink: /blog/agentic-coding-easy-to-start-hard-to-finish/
ogType: article
---

In my last post I wrote that [AI didn’t give my team time back](https://sumitkpandit.com/blog/ai-didnt-give-my-team-time-back/). It gave us a bigger queue. Output got cheap, intent stayed vague, and the bottleneck moved to review and rework.

Starting an agent takes seconds; finishing the work is still the hard part.

Herdwright started with a documentation problem. A new product team was onboarding onto a 20-year-old application at work, most not there from the beginning, with little documentation. I wanted everything written down — every feature, edge case and rule, and the business logic behind it, how and why — for product people and their agents.

One agent could not hold 20 years of application reliably, in depth. Several in parallel became tab-hopping, all tracked in my head. What I wanted was a coordinator watching the workers, so a human talks to one person only.

I took that problem home and worked on a solution there. Back at work it solved the documentation problem, and as I ran into more kinds of issues I kept improving it — which is how it became the open-source project I now use for personal and team work both.

It began as Zed — neutral, short, resonant — until open-sourcing ran into a popular tool already called Zed. Filtering out taken names gave me Herdwright: a herd is a group of tasks, a wright a skilled craftsman.

Herdwright is a [Claude Code](https://claude.com/claude-code) and [OpenCode](https://opencode.ai) orchestrator. You talk to one coordinator, which records each request as a task for worker sessions in [herdr](https://herdr.dev), each with a brief and its own git worktree — hand off a task, get back work tested and reviewed. The site is [hw.sumitkpandit.com](https://hw.sumitkpandit.com/), the code on [GitHub](https://github.com/SumitKPandit/Herdwright).

## The bottleneck moved again

I have spent eleven years building software, and the last few leading technical direction and moving into engineering management. I [wrote earlier](https://sumitkpandit.com/blog/why-i-write-about-engineering-leadership/) about the practical middle of the AI age, and what changes when you are accountable for a team, a deadline, and a customer.

The first draft is rarely the problem now. The failures are familiar: a thin brief, a wrong assumption, review landing back on you late, a question waiting, an agent finished and nobody noticing. Those are coordination problems — the part I used to do invisibly, one terminal at a time.

## A normal day with it

This is now my daily flow. I dump the day’s tasks into Herdwright. It creates a task of each, prioritises them, and I can override the order.

Planning runs under one strict instruction: assume nothing. It asks me anything it is not supposed to call itself, and where several ways differ in outcome, it asks how I want it done. Planning ends with a plan to read — approval on or off, as set up. Read the detailed plan, not just the coordinator’s summary: the summary is for steering, the plan is where a wrong assumption shows in time.

A build session then writes the code. Review and QA run in parallel, by sessions that did not write it, and that round can repeat up to three times. If still not done, it escalates to me: split that part into a separate task, or run a fourth round. My call.

## Questions before code, answers in your words

A worker’s question reaches you once; your answer reaches the worker in your words. No paraphrase from memory, and a busy worker is not interrupted mid-step — it reads the answer when it next checks. This is the “grill me” idea from my last post, made into a system.

## Nobody grades their own homework

Review and QA start only when the build’s plan is complete, side by side, run by sessions that did not write the code. Review looks for maintainability; QA works like an end user, from outside: an API checked with curl, a web app in a browser.

Nothing merges without clean QA and review from those sessions; the author’s own verdict never counts. Only the build session may change code — if QA fixes its own findings, it becomes a second author. Workers cannot post outward without a human approving the exact text, and the coordinator only runs git reads in your repositories. `bin/hw start` shows a live, local-only board.

## The honest part

Herdwright is built to interrogate vagueness in planning, not to work around it. A vague first message is the normal starting point, not a vague output: it asks the questions — and keeps asking where an answer changes the outcome — until the idea becomes a specific plan that can be built and checked. And process has a cost — for a one-line change, plan, build, QA and review is ceremony.

What changes is structural, and I would rather describe it that way than quote a productivity number I cannot stand behind. Parallel workers run bounded by the token allowance and session limit you set; several can share one repository, each in its own worktree, without colliding. Review and QA run in parallel by default. The finished-and-unnoticed gap closes — a finished worker is brought back in front of you, and while one task waits on your answer the others keep moving. My attention moves to questions only I can answer — right problem, acceptable risk, “done” as agreed?

## A checklist before I hand over a task

- Can I state the outcome in one sentence, including what “done” means?
- Have I written what I *don’t* want — out of scope, constraints, non-goals?
- Does the worker have the context it needs, or will it guess?
- What should it ask before writing code?
- Who — which session, with what evidence — will QA it and review it?

## Who this is for, and trying it

Herdwright is for people juggling many tasks at once: team leads and engineering managers who are not individual contributors working one task at a time, anyone above that role, architects — people who care about quality but cannot touch every line themselves. One agent gets a goal; agents plus a coordinator get a vision, carried through many tasks.

There is no demo video, and I do not think one should be required. [hw.sumitkpandit.com](https://hw.sumitkpandit.com/) is the front door, with download instructions when you are convinced. It is open source under the Apache License 2.0; one runtime is enough, and no model is shipped with it.

Clone it, read the documentation, follow the three-step setup — install dependencies, start Herdwright, see for yourself — and tell me what you find. Adding more agents did not finish our work; it made finishing a discipline again. If you are leading a team through the same shift, I would like to compare notes.
