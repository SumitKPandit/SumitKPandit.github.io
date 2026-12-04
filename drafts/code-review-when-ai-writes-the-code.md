---
title: "Code review when AI writes the code"
description: "AI makes the first draft cheap. The review is where the judgment lives. A practical checklist for reviewing machine-written changes without lowering the bar."
date: 2026-12-04
layout: layouts/post.njk
draft: true
---
Code review was already the hardest part of shipping software. AI did not make it easier. It made the first draft cheaper, which means the review is now where most of the judgment lives.

That is not a reason to panic. It is a reason to be deliberate.

## What actually changes

When a person writes a change, the diff carries a trail of intent. You can ask why a line exists and get an answer grounded in the problem. When a model writes the change, the diff can look just as plausible while the reasoning is borrowed, incomplete, or simply wrong.

The volume goes up too. A tool can produce three approaches before lunch. The temptation is to review the output as if it were a finished thought. It is not. It is a candidate.

The reviewer's job shifts from checking whether the author can write the code to checking whether anyone can defend it.

## A checklist that has helped

**1. Start with the intent, not the diff.** What problem is this solving? What is explicitly out of scope? If the author cannot state the intent in two sentences, stop. The diff is not ready.

**2. Ask for the smallest change.** AI is very good at adding. A good review pushes back on unnecessary abstraction, new dependencies, and "while we're here" refactors. Small changes are easier to reason about and easier to revert.

**3. Read the tests first.** Do they describe the behavior, or do they describe the implementation? Would they fail without the change? A test that passes before and after is not proof of anything.

**4. Check the blast radius.** What else touches this code? Are there migrations, feature flags, permissions, or external calls? Models are optimistic about side effects. The reviewer has to be the pessimist.

**5. Look for confident nonsense.** The most dangerous output is not obviously broken. It is plausible code that handles the happy path and quietly mishandles the edge case. Check error handling, empty states, retries, timeouts, and authorization.

**6. Require an explanation.** The author should be able to walk through the change without the tool open. Not every line, but the shape: why this approach, what trade-off it accepts, what could break. If nobody can explain it, nobody owns it.

**7. Keep the review about the code.** "The AI wrote it" is not a finding. "This query is unbounded" is. Review the artifact, not the origin.

## What does not change

Ownership does not change. A human merges the change; a human is accountable for it. Standards do not change either. The team's conventions, security requirements, and testing bar apply to every change, regardless of how it was produced.

Kindness does not change. The review is still a conversation between people. The goal is to improve the change and help the author grow, not to win the argument or perform vigilance.

## The bar goes up, not down

When code is cheap to produce, the scarce skill is knowing what is correct, secure, and maintainable. That is the skill review is for. AI can help us see more options. It cannot decide which option we can live with.

The teams that do this well will not be the ones with the most generated code. They will be the ones with the clearest standards and the discipline to enforce them.
