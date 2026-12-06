# Data-model interview notes (2026-11-11)

Answers in the user's words where possible. Used to draft docs/data-model.md.

## Q1 Main things
- Member, Plan, Author (from user's table). Other things (checklists, ticks, templates, coach links) not yet confirmed.

## Q2 Details
- Member: ID, First name, Last name, Email, Username, Password, Picture, Friends
- Plan: ID, Title, Goal, Start date, End date, Duration, Intervals (weekly), Weekly target, End target, Daily targets (no coffees/calories/exercise), Cost, Tolerance, Bonus/Deficit (Christmas eat more/spend more or holidays), Reward, Success/Failure, Support buddy, On/off track
- Author: First name, Last name, Date created, Cost
- Intervals "could be both a number or text"

## Q3 Authors
- C, a mix: most authors are members, some are outside authors.
- "authors could sell them plans or give for free, or give a taster for free"

## Q4 Plans, pricing, marketplace
- "An author might have different plans, so they might give a full plan away free, build a following or star rating and then sell or paid subscription to other plans."
- "Members can generate their own plans or buy a plan or subscribe to a paid plan, as no free plan meets their [need]."
- "The app could become a plan trading place, used to build, or simply a way for a user to keep on track of their own goals"
- Taster = a whole free plan (GUESS: please check)

## Q5 Copies
- B: member gets their own copy; when the author improves the original, the member is told and can choose to update.

## Q6 Never duplicated (all confirmed)
- Member email; username; plan title per author; buying/subscribing to the same plan twice while held; star rating per member per plan (can be changed); friendship between the same two members.

## Q7 Required / optional
- Marketplace plans can have no dates; "once a member 'commits' a plan it needs dates".
- OPTIONAL: Picture, Friends, Reward, Support buddy, Bonus/Deficit, Cost.
- Everything else on the list is required.

## Q8 On/off track and Success/Failure
- C: "The app works out a colour and a result, but the member or their support buddy can change it, e.g. 'I was ill that week, don't count it'"
- "they also have the option to be rebaseline when they off track by x weeks"
- Who sets x, and the allowed values: not answered (GUESS: please check)
- Fixed list Green/Amber/Red and Success/Failure: not answered (GUESS: please check)

## Q9 Author deletes a plan in use
- C: "The author can't delete it while it's in use. They can only hide it from the marketplace so no new members can get it. They can delete it fully once no one is using it."
- Reason: "A plan needs to be honored for as long as a person has ongoing targets to be targeted, members can get prompts that a plan will cancel after 3 months of inactivity, they can then rebaseline the plan, or an author can decide not to allow the renewal"

## Review comment on Author Cost
- "Cost-payment plan should be yearly subscription, build as many of your own plans or checklists as you want or use app library of plans as much as possible. Alternatively you can buy a plan as a once off, with a reducing scale one plan will be dearer per plan, than buying five"
- Password stored scrambled: confirmed.

## Follow-up: author subscriptions vs yearly subscription
- "an author can sell a plan where they are selling 'check-in' with it, or a personal trainer is using it or language teacher to track progress, they are using the app as a progress plan rather, alternatively someone can 'trade' a plan and give a description why this is a paid for plan"
