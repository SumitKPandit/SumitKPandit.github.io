---
title: "AI Didn’t Give My Team Time Back. It Gave Us a Bigger Queue."
description: "AI made my team faster, but not freer. The trap: output gets cheap, intent stays vague, and the bottleneck moves to review and rework."
date: 2026-12-07
layout: layouts/post.njk
permalink: /blog/ai-didnt-give-my-team-time-back/
ogType: article
---
I build small tools and workflows for my team to make our work more consistent in the age of AI. Recently, I picked up what felt like a simple one.

Our product folks are mostly new. Nobody has been around long enough to know why every product decision was made. So I thought: I’ll build a helper agent for product. Give it a well-crafted instruction, point it at our repos and how they’re deployed, and let it read the application code so it can tell product the actual state of the system.

One prompt. Clear problem. Should’ve been quick.

It wasn’t.

The moment I started building, the engineer brain kicked in. I wanted it to be efficient. I wanted it to be accurate. So the agent needed a script to clone repos locally. Then a schedule to keep them updated. Then GitHub API keys for those scripts. Then handling for the cases where things drift. What started as “a good instruction for an agent” turned into a much more complex piece of engineering.

I’m still working on it, trying to get an MVP out so I can test the idea early. That’s the trap in one story.

## The illusion of “one more prompt”

Working with AI gives you a dangerous feeling: that you’re always one prompt away from the finish line.

It feels like you can type a request and move a needle. But output rarely matches intent on the first try, because humans are not good at expressing intent as precisely as technical systems need. This has always been true. It’s the reason product and engineering go back and forth so many times before a requirement is actually clear.

The difference now is the speed of the loop. You see an output, you notice what you forgot to specify, and you write another prompt. Then another. I’ve personally worked 12+ hours chasing something because the finish line always felt one prompt away.

The cost isn’t just time. It’s that you end up with many projects started and waiting to be finished. AI makes starting cheap. It doesn’t make finishing automatic.

## What this looks like on a team

I see the same pattern at team level.

Before AI, my team would deliver a solid score of tickets per sprint. Now we’re moving 75+ tickets across the board. Features that used to take a month are being built and shipped in a couple of days. On paper, that sounds like the dream.

In practice, the work has changed shape.

- **Code review has multiplied.** There’s simply more code moving, faster.
- **A lot of that review is also being handled by AI.** I now see devs hoping the other dev’s AI is thorough enough to catch the misses of their own AI. That’s a strange place for an engineering team to be.
- **Devs feel more detached from the codebase than ever.** When you didn’t write it line by line, you don’t own it the same way.
- **Leadership expectations have gone up to an unrealistic level.** Roadmaps and timelines are being built arbitrarily, and deadlines are pushed top down. The assumption is: AI makes it fast, so why not faster?
- **The quality of requirements hasn’t improved at all.** Forget being “agent ready.” Most tickets still arrive with the same gaps they always had.

So the bottleneck didn’t disappear. It moved.

Earlier, time went into building. Now it goes into the back and forth — between product and engineering, and between developer and AI coding agent. That’s where the extra hours are getting sucked in.

## The real problem: we’re bad at saying what we want

The core issue isn’t the model. It’s us.

Humans struggle to say what they want, and what they don’t want, accurately upfront. We usually only discover the missing detail when we see the wrong output. That was manageable when building was slow, because the slow pace forced more thinking before work began. When generation becomes instant, the missing thinking shows up as rework.

This is why I don’t buy the idea that AI simply “gives time back.” It gives capacity back. What happens to that capacity depends on the system around it. If your requirements are vague, your deadlines are arbitrary, and your review process is thin, AI just helps you produce confusion faster.

## What I’m trying as an engineering manager

I don’t have a clean fix. But I’m shifting effort to one place: closing the intent gap before the work starts.

A few things I’ve built and put in place:

- **A “grill me” skill for the team.** Inspired by the grill-me style of questioning, it pushes the agent to ask developers all the important questions upfront. The goal is to move the burden of disclosure from the dev to the agent — make the agent responsible for pulling out what it needs before it starts.
- **Automated Jira readiness checks.** We’ve built agents that check whether a ticket is actually ready for development.
- **A personal agent that reviews planned tickets.** When we plan for the next sprint, I run an agent over the tickets and post open questions directly on them if something is unclear.

All of this is the same bet: spend more effort getting the requirement fully fleshed out, and fill the communication gap between humans and agents as much as possible. If the back and forth is inevitable, I’d rather have it before the code gets written than after five “one more prompt” loops.

## The honest part

None of this has solved it. I still catch myself in the same loop. My team still does. The tools help, but the pull of “just one more prompt” is strong because sometimes it really is just one more prompt.

The difference I’m aiming for is simple: fewer half-started things, fewer surprise rewrites, and more decisions made before the agent starts typing.

AI didn’t make our team slower. It made us faster at producing work that isn’t finished thinking. The job now is to finish the thinking first.

## A checklist I’m using before we let an agent build

- Can we state the outcome in one sentence, including what “done” means?
- Have we written what we *don’t* want (out of scope, constraints, non-goals)?
- Does the agent have the context it needs (repos, systems, current behavior), or is it guessing?
- What questions should the agent answer before writing code?
- Who will review the output, and for what (correctness, security, codebase fit) — not just “LGTM”?
- Is the deadline based on the real size of the problem, or on the hope that AI will make it instant?
