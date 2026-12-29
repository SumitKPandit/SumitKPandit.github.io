---
title: "How to Measure AI Coding Productivity on an Engineering Team"
description: "Learn how to measure AI coding productivity with ticket throughput and bug reports. A practical scorecard for engineering managers comparing two periods."
date: 2026-12-29
layout: layouts/post.njk
permalink: /blog/measure-ai-coding-productivity/
ogType: article
---

If someone asked me whether AI made my team more productive, I’d look in two places: the ticket board and the bug tracker.

I’d want to see **more tickets reach a final state and fewer bug tickets get created in the same length of time**. The business wants features it can put in front of customers and a product that stays stable as we change it. Those two numbers give me somewhere to start.

In [my post about AI giving my team a bigger queue](/blog/ai-didnt-give-my-team-time-back/), I wrote about how AI helped my team produce more work and how that work showed up again in review and rework. That left me with a practical question: **how do I tell whether the whole team got more productive?**

## 1. Count the tickets the team actually resolved

When I say more tickets should move across the board, I mean they should reach a final state. **Done** counts. So do **Closed as Duplicate**, **Won’t Fix**, and **Cancelled**.

That second part matters to me. If a developer investigates a ticket and finds that the product already does what the ticket asks for, that’s a useful outcome. The same goes for finding that the work is already captured in another ticket, or concluding that the proposed change would make the product worse. The team spent time investigating and came back with a decision it can act on.

I’d count that even if most of the increase in closures came from duplicates or cancellations. Knowing the product and the codebase well enough to avoid unnecessary changes is part of good engineering. Every change we avoid for a good reason is one less thing the team has to review, test, and maintain.

I’d still show the breakdown. If I’m talking to leadership, I want to be able to say how much work we completed and how much we resolved by deciding it didn’t need to be done. Both are useful. They tell the business different things.

## 2. Count bugs before and after release

The second number I’d look at is how many bug tickets were created. I’d include **bugs we caught before release** and **bugs reported after release**, and I’d keep those counts separate.

The split matters. If we catch more bugs before release and fewer make it to customers, that could mean our review and testing are doing a better job. If the number of bugs reported after release goes up, I want to understand what got through and why. The total alone can hide both stories.

I also want the quality checks to stay consistent between periods. If we test less thoroughly in the second period, fewer bug tickets don’t tell me much about whether the product got better.

## A simple AI coding productivity scorecard

I’d start with a table the team can fill in from its existing ticket tracker. Here’s an example using made-up numbers:

| What I’d measure | Before | After |
| --- | ---: | ---: |
| Tickets marked Done | 24 | 26 |
| Tickets closed as duplicate, won’t fix, or cancelled | 6 | 12 |
| **Total tickets resolved** | **30** | **38** |
| Bug tickets created before release | 7 | 5 |
| Bug tickets created after release | 4 | 2 |
| **Total bug tickets created** | **11** | **7** |

Before I compare the columns, I’d check four things: **the length of the period, the number of developers, the hours they worked, and the quality checks each piece of work had to pass**. Two sprints can look equal on the calendar even if half the team was on leave during one of them. And if one period was mostly small fixes while the other included a migration, I’d say so before drawing a conclusion.

In this example, the team resolved eight more tickets and saw four fewer bugs. Six of those extra resolutions came from work the team investigated and decided it didn’t need to do. I’d call that a good result and explain where the gain came from. I’d also want to see whether it holds over another comparable period before giving AI the credit.

## What if throughput goes up and bugs go up too?

I’d pick a few bugs and trace each one back to the original ticket. Was the expected behavior clear before anyone started? Did the implementation miss something the spec covered? Did the review check the behavior that mattered?

Sometimes the problem starts with the functional specification. Product, the developer, and the reviewer can all read the same ticket and come away with different ideas of what the feature should do. The implementation can look right to the person who built it and still turn into a bug when someone uses it.

If that’s what I find, I’d work on making the expected behavior explicit, adding acceptance criteria for the cases that matter, and resolving open questions before development starts. If the spec was clear, I’d look at the quality of the implementation and what we missed in review.

That’s why I’d look at a few actual bugs before changing the process. The count tells me where to look. Tracing the bugs tells me what to fix.

The result I want is simple: **the team reaches more useful conclusions in the time it has, and the product gets more stable as we change it.** If I can see both on the board, I have a much better answer when someone asks whether AI is helping.
