# Data model: Goal & Plan Tracker

> **Note:** your template from `docs/data-model.md` wasn't available (it isn't in the
> `lowcode-project` repo on `main` or `goal-tracker`), so this draft uses the headings
> from your interview instructions. Send me the template and I'll move everything into it.
>
> Anything marked **(GUESS: please check)** is something you didn't tell me.
> Words in brackets explain database terms.

Drafted from the interview on 11 November 2026.

## What the app is

**Your summary (6 Dec), in your words:**
> "the app will have a paid subscription to multiple plans, the ability to create your own
> private plans from scratch or from plan templates, the ability to keep personal plans
> private or shared with nominated contacts or put up for wider sale, and specific plan
> premium option where say you pay 50 per month to see a dedicated training plan for your
> paid personal trainer, you can pay to only see this plan or you can see it through your
> own app for 20% discount"

Members plan and track their own goals. They can write their own plans, use a free plan,
buy one, or subscribe to one. Authors can give plans away to build a following and star
ratings, then sell other plans. The app can be a plan marketplace, a place to build plans,
or simply a personal goal tracker.

## Use cases

What people could use the app for (your list, Oct to Dec 2026):

**Personal goals**
- Fitness and training, e.g. marathon training, Couch to 5K, beginner fitness
- Dieting and weight loss, including eating plans
- Learning a language
- Study, e.g. completing a syllabus
- Saving, e.g. saving for a house deposit
- Wellbeing

**Groups and events**
- College projects
- Groups planning a weekend away
- Weddings
- Checklists, e.g. holiday packing or shared family trips

**Coaching and paid plans**
- Personal trainers and language teachers tracking a client's progress (premium plans with
  check-ins)

**Organisations** (desktop version)
- HR performance improvement plans
- Work training plans
- Health and wellbeing programmes run by charities or public sector organisations
- Daily care plans

Care plans, wellbeing and HR plans can hold sensitive personal information, so they will
need the consent records and careful sharing rules in the online version (section 16).

---

## The things the app keeps information about

### 1. Member
A person who signs up.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member ID | Yes (the app gives it) | Yes | A number |
| First name | Yes | No | Text |
| Last name | Yes | No | Text |
| Email | Yes | **Yes**: no two members share an email | A valid email address |
| Username | Yes | **Yes**: no two members share a username | Text |
| Password | Yes | No | Stored scrambled, never as typed |
| Picture | Optional | No | An image |
| Friends | Optional | See Friendship | Other members |
| Date joined | Yes (the app sets it) (GUESS: please check) | No | A date |

### 2. Author
Whoever wrote a plan. **A mix:** most authors are members, but some are outside authors
who never sign up.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Author ID | Yes (the app gives it) | Yes | A number |
| First name | Yes | No | Text |
| Last name | Yes | No | Text |
| Date created | Yes (the app sets it) | No | A date |
| Linked member | Optional: blank for outside authors. **Required for an author to be paid**: in your words, "An author needs to sign up to the app, that is the only way to get paid" | Yes: one author record per member (confirmed 6 Dec) | A member |

### 3. Plan (the author's original)
A plan as the author wrote it. This is what appears in the marketplace. A member's own
plan is a Plan where the member is also the author (confirmed 6 Dec).

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Plan ID | Yes (the app gives it) | Yes | A number |
| Authors | Yes | No | **One or more** authors (see section 3a) |
| Title | Yes | **Yes, per author**: one author can't have two plans with the same title; different authors can | Text |
| Goal | Yes | No | Text |
| Duration | Yes | No | A number plus a unit: **days or weeks** (confirmed 6 Dec) |
| Intervals (weekly) | Yes | No | **A number or text**, e.g. "4" or "every Monday" |
| Weekly target | Yes | No | A number |
| End target | Yes | No | A number |
| Daily targets | Yes | No | e.g. no coffees, calories, exercise |
| Tolerance | Yes | No | How far off still counts as on track |
| Price type | Yes | No | Fixed list (confirmed 6 Dec): **Free** (free **to members only**. Non-members can't access any plan unless **someone pays for it: the author, e.g. through a hosting licence, or the non-member themselves**, at a **set app price per plan**) **/ One-off sale (add-on) / Premium** (paid, with check-ins or updates by a person, e.g. a personal trainer, **or something such as AI**). All on top of the app subscription |
| Why it's paid | **Required for paid plans** (confirmed 6 Dec: "absolutely necessary") | No | The author's description of why this plan is worth paying for |
| Cost | Optional | No | An amount in euro, or blank if free |
| Bonus/Deficit | Optional | No | e.g. eat or spend more at Christmas or on holiday |
| Reward | Optional | No | Text |
| Start date / End date | **Optional on the original**: each member picks their own | No | Dates |
| Who can see it | Yes | No | Fixed list: **Private** (only the member) / **Shared with nominated contacts** / **For sale** (in the marketplace) |
| Owned by | Yes | No | **The authors** / **The app library**. An author can **give a plan to the app library for free** (added 6 Dec): they stay credited as the author, keep building their profile and getting reviews, and can still update it, but they get **no money**, the **app holds the rights**, and the app **can overwrite their changes** |
| Who pays | Yes (added 6 Dec) | No | Fixed list: **Users pay to access** (the author uploads it, members buy access, with tiers) / **Host pays per user** (a club, organisation or author buys access for a set number of users for a set time, see section 12c) |
| Shown in marketplace | Yes, for plans for sale | No | Fixed list: **Listed / Hidden** |
| Targets controlled by | Yes | No | Fixed list: **Member** (sets their own) / **App** (for common plans, e.g. Couch to 5K, beginner fitness) / **Coach or adviser**. On coach-controlled plans the member **can comment but can't change targets or rebaseline** |
| Made from template | Optional | No | The plan it was copied from, if the member started from a template rather than from scratch |
| Allow renewal | Yes | No | Yes / No. The author can refuse renewal |
| Closing date | Optional | No | Set when the author gives **90 days' notice** that the plan is closing. From that date no new members can subscribe |
| Version number | Yes (the app sets it) | No | Goes up each time the author improves the plan |
| Date created | Yes (the app sets it) | No | A date |

### 3a. Plan author (added 6 Dec)
Members can collaborate on a plan. A plan can have **several authors**, who agree how
sales are divided between them. In your words: "members can collaborate on a plan and
decide on sales divisions between return so a plan could have multiple authors with an
agreed division of sales".

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Plan | Yes | Yes: each author once per plan | A plan |
| Author | Yes | (as above) | An author |
| Share of sales | Yes | No | A percentage of the authors' 80%, from **0% to 99.99%** for any one co-author. All the authors on a plan add up to 100% |
| Agreed at | Yes (the app sets it) | No | Date and time **every author agreed** the split |
| Joined at | Yes (the app sets it) | No | Date and time. A co-author can be **brought in along the way**, but only becomes a co-author once the split is agreed |

**Rules** (6 Dec), in your words: "co-authors have to both agree to the sales split. a
co-author could be bought in along the way and for them to be a co-author they need to
agree the split, you can be a co-author and have 0%-99.99% of the sales split."

### 4. Member's plan (a member's own copy)
When a member **commits** to a plan, they get their own copy. When the author improves
the original, the member is told and can choose to update.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Copy ID | Yes (the app gives it) | Yes | A number |
| Member | Yes | No | A member |
| Original plan | Yes | **Yes, while active**: a member can't hold the same plan twice | A plan |
| Version copied | Yes (the app sets it) | No | The original's version number at the time |
| Update available | Yes (the app sets it) | No | Yes / No |
| Start date | **Yes, once committed** | No | A date |
| End date | **Yes, once committed** | No | A date, after the start date |
| Support buddy | Optional | No | **A paid member.** Can comment, **suggest** changes and rebaselines, and can be made a co-author. Used for premium ("super") plans, or when you pay someone to support you through a plan |
| Last activity date | Yes (the app sets it) | No | Used for the 3-month inactivity reminder |
| Status | Yes | No | Fixed list: Active / Inactive (no activity for 90 days; can be reactivated if the plan is still available) / Cancelled / Finished (confirmed 6 Dec) |
| Result | Set at the end date | No | Fixed list: **Success / Failure** (confirmed 6 Dec). The app works it out; the member or buddy can change it |

### 5. Weekly result
One row (one line of information) per week of a member's plan.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | **Yes**: one result per week per plan (confirmed 6 Dec; may revisit) | A member's plan |
| Week starting | Yes | (as above) | A date |
| Target | Yes | No | A number |
| Actual | Optional until logged | No | A number |
| Colour worked out | Yes (the app sets it) | No | **Green** = on track or ahead. Off track is a **heat map**: the further off target, the "harsher" the colour, running from **light orange to burning red**, with a fire logo or emoji at the worst end. Replaces October's Amber (up to 25% off) / Red (more than 25% off). Bands below |
| How far off | Yes (the app sets it) | No | A percentage off target; this decides the heat-map shade |

**Heat-map bands** (your rule, 6 Dec):

| How far off target | Colour |
|---|---|
| 0% (on or within target) | Green |
| 1–5% | Mostly green, slightly orange |
| 5–20% | Blends gradually from green into orange |
| 20% | Orange |
| 20–40% | Orange through to red |
| 40% | Red |
| 40–60% | Red moving towards fire |
| Over 60% | Fire (fire logo, image or emoji) |

**Over target is also a problem** (your rule, 6 Dec). In your words: "over target can be
issue such as too much weight lost, too many miles ran or too much time spent studying. The
app is to help achieve something meaningful and sustainable, there needs to be checks
around over target as well". This replaces October's rule that beating a target always
counts as met.

- **Over target has its own blue scale**, getting deeper the further over, so it never looks
  like a failure.
- **Check-in points kick in from 15% over target** by default.

**Both scales are customisable** (6 Dec). The defaults above are the app's; the member, or a
coach or adviser, can change them. In your words: "I would like scales to be customizable
but generally 40% off target is red, moving to fire at 60% off target. I would like check
in points again customisable but kicking in from 15% over target, and I like the blue
suggestion."
| Colour changed to | Optional | No | A colour from the same scale, set by the member or trainer |
| Life note | Required if the colour was changed (confirmed 6 Dec) | No | A supportive note on what happened, to help the person themselves, e.g. "chest infection, couldn't run" or "savings off track due to car repairs" |
| Changed by | Required if the colour was changed | No | The member or their trainer. **A support buddy can suggest a change**; the member decides (confirmed 6 Dec). **A nominated contact can only comment** |

### 6. Progress entry (GUESS: please check)
What a member did on a given day, e.g. ran 5 miles. The weekly actual is worked out
from these. We didn't discuss this, but the app needs it to work out the colours.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | Yes: one entry per day per target (confirmed 6 Dec; may revisit) | A member's plan |
| Date | Yes | (as above) | Not in the future (confirmed 6 Dec) |
| Value | Yes | No | A number, or ticked yes/no for daily targets (GUESS: please check) |

### 7. Rebaseline
A reset of a member's plan when they are off track by a set number of weeks. The original
is kept for comparison.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | No | A member's plan |
| Date | Yes (the app sets it) | No | A date |
| New end date / new targets | Yes | No | Dates and numbers |
| Life note | Yes (confirmed 6 Dec) | No | A supportive note on what happened and why the plan is being reset |
| Off-track threshold | Yes | No | How far off target before a rebaseline is offered. **App default: more than 20% off target.** The member can set their own, and their coach or adviser can set it too. On coach-controlled plans **the coach's number wins**; on other plans **the member's own number wins** over the app default (confirmed 6 Dec) |
| Changed by | Yes (the app sets it) | No | The member or their trainer. **A support buddy can suggest a rebaseline**; the member decides (confirmed 6 Dec) |

**No limit** on how many times a plan can be rebaselined. In your words: "no limit on how
many times a plan can be baselined, things happen life changes, rebaselining should be seen
as mostly positive we are meeting to where you are right now, not where you think, hope,
wish you were."

### 8. Purchase / Subscription
A record that a member got a plan, whether free, bought or subscribed.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | **Yes**: a member can't buy or subscribe to the same plan twice while they already have it | A member |
| Plan | Yes | (as above) | A plan |
| Type | Yes | No | Free / One-off sale (add-on) / Premium |
| Bought by | Yes | No | A **member** (with an app subscription) or a **nominated contact** following the plan without being a member. **Both have to buy the plan**; members get **20% off premium plans and one-off add-ons** (confirmed 6 Dec) |
| How it's accessed | Yes for premium plans | No | **This plan only** (pay just for this plan, e.g. €50 a month for your personal trainer's plan) / **Through my app subscription** (see it in your own app at **20% off**) |
| Started at | Yes (the app sets it) | No | **Date and time**, to the second, e.g. 5 Feb 14:59:00 |
| Paid until | Yes for ongoing paid plans | No | **Date and time**: one second before the same time a billing cycle later, e.g. 5 Mar 14:58:59. Billing cycle is monthly (GUESS: please check) |
| Cancelled at | Optional | No | Date and time. Allowed any time up to and including the "paid until" moment |
| Bundle | Optional | No | The bundle deal this was bought under, if any (see section 12b) |
| Date | Yes (the app sets it) | No | A date |
| Active | Yes | No | Yes / No |
| Amount paid | Yes for paid plans | No | An amount in euro |
| Author's share | Yes (the app sets it) | No | **80%** of the amount paid |
| App's share | Yes (the app sets it) | No | **20%** of the amount paid |

**Cancelling a subscription** (added 6 Dec), in your words:
> "Subscribers can terminate within their billing cycle, so if i started on feb 5th and have
> paid up until mar 5th, I can cancel anything before mar 5th including on the date. I would
> like users to be given ability to cancel exactly at last minute of their subscription, so
> i signed up at 14:59 on Feb 5th, I have until 14:58:59 on Mar 5th"

Your rule: plan sales are shared, **80% to the author and 20% to the app**. Plans with
check-ins cost more, because the author is doing ongoing work. The same split applies to
both kinds of paid plan (confirmed 6 Dec, **to keep under review**).

### 9. Star rating
| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | **Yes**: one rating per member per plan; it can be changed later | A member |
| Plan | Yes | (as above) | A plan |
| Stars | Yes | No | 1 to 5, and members **can give part stars**, e.g. 3.5. Averages show as decimals, e.g. **4.3** (confirmed 6 Dec). Steps of half a star (GUESS: please check) |
| Review | **Required for ratings under 3 stars**, optional otherwise (confirmed 6 Dec) | No | A written comment, so the author knows what went wrong |

### 10. Friendship
| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member A and Member B | Yes | **Yes**: the same two members can only be friends once | Two different members |
| Status | Yes | No | Pending / Accepted (confirmed 6 Dec) |

### 11. Following (confirmed 6 Dec)
You mentioned authors building a following. This would record which members follow
which authors.

### 11b. Nominated contact (a guest) (added 6 Dec)
Someone **outside the app** that a member shares a plan with, e.g. a friend or family
member. They are **guests, not members**, and don't sign up. They can **see and comment**
on that plan, and each comment uses the member's **buddy credits** (section 11d). They
can't override anything, rebaseline or set targets.

In your words: "a nominated contact and a buddy are the same thing but with their access
rights, a nominated contact is outside the app, they use your credits to comment, they
are guests of the application not members."

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Contact ID | Yes (the app gives it) | Yes | A number |
| Name | Yes | No | Text |
| Email | Yes (GUESS: please check) | No | Where their access link is sent |
| Member's plan | Yes | Yes: the same person once per plan | The plan shared with them |
| Can do | Yes (the app sets it) | No | **See and comment only**, using the member's buddy credits |
| Date shared | Yes (the app sets it) | No | Date and time |
| Access ends | Optional | No | Date and time, or when the member removes them (GUESS: please check) |

**Support buddy vs nominated contact** (6 Dec):

| | Nominated contact | Support buddy |
|---|---|---|
| Signs up? | No, a guest | Yes, **a paid member** |
| See the plan | Yes | Yes |
| Comment | Yes, using the member's buddy credits | Yes |
| Suggest changes and rebaselines | No | **Yes** |
| Can be made a co-author | No | **Yes** |

In your words: "A buddy is also a paid member, they can comment and suggest changes,
re-baseslines, you could allow them to be a co-author, for the paid "super" or you are
paying someone to support you through a plan".

### 11d. Buddy credits (added 6 Dec)
Credits that let a **nominated contact** (a guest) **comment** on a member's plan. They
don't let anyone override anything. In your words: "the buddy can comment but not over ride anything, but
buddy credits can allow a friend to comment, say 100 buddy credit would be supplied each
month with your subscription but not carried over, you can buy more if needed".

- **100 credits a month** come with the app subscription.
- Unused credits **don't carry over** to the next month.
- Members can **buy more** if they need them.
- One comment uses one credit (confirmed 6 Dec).
- **Invited fellow app members don't use credits.** Only members **you invite** can comment and **suggest changes and rebaselines** on your plan (confirmed 6 Dec).

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | No | The member whose credits these are |
| Month | Yes | Yes: one monthly allowance per member per month | A month |
| Included | Yes (the app sets it) | No | 100 with the subscription |
| Bought | Optional | No | Extra credits bought that month, with the payment |
| Used | Yes (the app sets it) | No | A number. Resets each month |

### 12. App subscription (Yearly subscription)
A member pays to build as many of their own plans and checklists as they want, and to use
the app's library of plans as much as they like. **Current pricing (6 Dec): €10 a month or
€100 a year** (both confirmed 6 Dec), covering the whole plan library and **unlimited plans
and checklists** of your own. Pricing is still being worked through.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | Yes: one active subscription per member (confirmed 6 Dec) | A member |
| Start date | Yes | No | A date |
| Billing | Yes | No | Fixed list: **Monthly (€10) / Yearly (€100)** |
| Renewal date | Yes (the app sets it) | No | One month or one year after the start, to the second (see Cancelling a subscription) |
| Amount | Yes | No | An amount in euro (GUESS: please check) |
| Active | Yes | No | Yes / No |

### 12b. Bundle deal (added 6 Dec)
A deal on several plans bought together. **Sellers (coaches or advisers) can offer bundles,
and the app may run its own bundles from time to time**, with prices set at the time.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Offered by | Yes | No | A seller (author, coach or adviser) or the app |
| Plans included | Yes | No | Two or more plans |
| Price | Yes | No | An amount in euro, set by whoever offers it |
| Available from / until | Yes (confirmed 6 Dec) | No | Dates |
| Who can buy | Yes | No | **Members and non-members** (confirmed 6 Dec) |

**Individual plans** bought one at a time are priced at whatever the coach or adviser
wants.

### 12c. Hosting licence (added 6 Dec)
A club, organisation, or anyone, **buys a plan for its people** for a set time, priced
**per user**, e.g. "100 users for 30 days costs X". The host pays the cost of their users'
access. Example: a running club hosts a plan so its members can use it and get advice.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Host | Yes | No | A member, club or organisation (GUESS: please check: clubs as a kind of organisation?) |
| Plan | Yes | No | A plan |
| Number of users | Yes | No | A number, e.g. 100 |
| Starts / Ends | Yes | No | Dates: any length, e.g. 30 days or 5 years |
| Price | Yes | No | Price per user, times the number of users (GUESS: please check) |
| Tier | Yes | No | The level of advice or credits included (see Access tier) |
| Sales split | No | No | **None.** The host pays the app an **upfront cost for hosting**, and no sales are generated (confirmed 6 Dec) |
| What users get | Yes | No | **The hosted plan only** (confirmed 6 Dec). They don't get member features, such as discounts, buddy credits or building their own plans |

### 12d. Access tier (added 6 Dec)
Paid plans can have **levels of access**, e.g. more advice, check-ins or credits at
higher tiers. This applies both when users pay to access a plan and when a host buys
access for its people.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Plan | Yes | Yes: each tier name once per plan | A plan |
| Tier name | Yes | (as above) | Text, e.g. Basic / Plus / Premium (GUESS: please check) |
| What's included | Yes | No | e.g. **comments only**, **rebaseline suggestions**, or **full premium monitored access on individual plans** (your examples, 6 Dec) |
| Price | Yes | No | An amount in euro |

**The pricing models you described** (6 Dec), in your words:
> "a pricing model could sit outside for one off plan, so a running club buys that options
> for 30 days or 5 years or whatever and its a price per use model, 100 users to access plan
> is X, so the author pays the cost of the user to access, and another option could be
> author uploads plan for free and users buy to access it, so for a personal trainer with
> individual plans for individual poeple they are a app member and check in etc. For a
> running club, they buy to hosty the plan and members to access it and get advice, there
> could be different tiers of advice/credits. LaSTLY an autgor creates a plan for free and
> members pay to access and the level of access is again tiered"

1. **Host pays per user:** a club or organisation buys access for its people for a set time.
   They pay the app an **upfront hosting cost**, with **no sales split**.
   **Or they host for free, and users pay to access** the plan at a tier they choose. Those
   tier sales **use the usual 80/20 split** (confirmed 6 Dec).
   In your words: "no split, the pay the app an upfront cost for hosting and no sales are
   generated, or they can host for free but users pay to access the plan, this is where
   the tiers of access come in such as comments only, rebaseline suggestions or full
   premium monitored access on individual plans".
2. **Users pay to access (tiered):** an author creates a plan for free, and members pay for
   the level of access they want.

(A separate "personal trainer" model was removed on 6 Dec as not needed. Trainers use
premium plans.)

### 13. Check-in (GUESS: please check)
When an author sells a plan **with check-ins**, they use the app as a progress plan for
their client, e.g. a personal trainer or language teacher tracking a member's progress.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | No | A member's plan bought as "Paid with check-ins" |
| Given by | Yes | No | **A person** (the author, or a trainer or teacher they name) **or something such as AI** |
| Date | Yes (the app sets it) | No | A date |
| Reviewed | Yes | No | Always recorded: the check-in shows the plan **was reviewed** |
| Notes | Optional, but encouraged (confirmed 6 Dec) | No | Helpful notes, e.g. feedback or advice. The app should prompt for them |

**The member can stop the trainer seeing their progress**, though the app should advise
against it. In your words: "yes a member can stop a trainer seeing their progress but this
isn't advisable".

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Trainer can see progress | Yes | No | Yes / No. The member can switch this off; the app shows a warning that this isn't advisable |

**What a trainer can do** (confirmed 6 Dec): on premium plans with check-ins, the trainer can
**see progress**, **add check-ins**, **change targets**, **override the colour** and
**rebaseline the plan**. In your words: "yes do all of these, these would be for more
expensive type plans, where you are effectively buying consultation, analysis, monitoring,
motivation."

So the trainer can change the colour and rebaseline, as well as the member.

### 13a. Comment (added 6 Dec)
Feedback on a member's progress. People can reply, so comments form a conversation.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Comment ID | Yes (the app gives it) | Yes | A number |
| Written by | Yes | No | A friend, nominated contact, support buddy, trainer or coach, or organisation staff member |
| About | Yes | No | One of: **the whole plan / one week / one day's entry / a checklist** |
| Reply to | Optional | No | Another comment, if this is a reply |
| Text | Yes | No | Up to 1,000 characters (confirmed 6 Dec) |
| Written at | Yes (the app sets it) | No | Date and time |
| Hidden | Yes | No | Yes / No. The member can hide comments on their own plan |
| Deleted | Optional | No | The member can delete comments on their own plan |

**On coach-controlled and organisation plans** (e.g. a performance improvement plan), the
member **can't delete the coach's comments**, so a record is kept. They can only hide them
from their own view (confirmed 6 Dec).

### 13b. Checklist (added 6 Dec)
A list to tick off. It can stand alone (e.g. holiday packing) or be part of a plan (e.g. the
meals in an eating plan). Kinds: **one-off**, **repeating**, **reusable template** and
**shared**.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Checklist ID | Yes (the app gives it) | Yes | A number |
| Owner | Yes | No | A member |
| Title | Yes | No | Text |
| Part of plan | Optional | No | A member's plan, or blank for a standalone list |
| Kind | Yes | No | Fixed list: **One-off / Repeating / Reusable template / Shared** |
| Repeats | Required for repeating lists | No | **Daily / Weekly / A schedule the member picks** (e.g. Mondays and Thursdays) |
| Who can see it | Yes | No | Private / Shared with nominated contacts / For sale, as for plans (GUESS: please check) |
| How ticks count | Required if part of a plan | No | Chosen as required: **Side by side** with the plan's targets / **Combined** into one figure, with the author setting how much each counts / **Its own target** (e.g. tick 18 of 21 meals a week), with its own colour on the heat map |
| Weighting | Required if combined | No | A percentage (GUESS: please check) |
| Target ticks | Required if it's its own target | No | A number per period |

### 13c. Checklist item

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Checklist | Yes | No | A checklist |
| Text | Yes | No | e.g. "Passport" |
| Order | Yes | No | Position in the list |
| Assigned to | Optional | No | A person on a shared list, e.g. "Dad packs the passports". **If blank, anyone sharing the list can tick it** |

### 13d. Tick
A record that an item was done. Repeating lists start fresh each period, and the old ticks
are kept for progress.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Checklist item | Yes | Yes: one tick per item per period (confirmed 6 Dec; may revisit) | A checklist item |
| Period | Yes for repeating lists | (as above) | The day, week or scheduled date it counts for |
| Ticked by | Yes | No | A member |
| Ticked at | Yes (the app sets it) | No | Date and time |

---

## For the online version (designed now, not built yet)

**Decision (6 Dec):** the app runs **locally for now**, for the course, and is designed so
it can go online later, e.g. if funding comes through. The sections below are only needed
online. They're here so the design won't need reworking later. All of them are first
drafts (GUESS: please check).

### 14. Organisation
A charity, public sector body or employer using the app for its people, e.g. health and
wellbeing, a performance improvement plan or a work training plan. Uses the desktop version.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Organisation ID | Yes (the app gives it) | Yes | A number |
| Name | Yes | Yes | Text |
| Type | Yes | No | Fixed list: Charity / Public sector / Employer / **Club** (e.g. a running club) / Other |
| Contact email | Yes | No | A valid email address |
| Licences | Yes | No | How many people the organisation's **corporate plan** covers |
| Date joined | Yes (the app sets it) | No | A date |

Organisations **buy a corporate plan with licences**. Their plans are hosted in the app
rather than sold, so **no sales split or author payouts** apply. In your words: "In
organizations that would buy a corporate plan with licenses this model might be different
as no revenue os being generated it's more plans are being hosted here". How corporate
pricing works wasn't discussed (GUESS: please check).

**Corporate licence vs hosting licence** (6 Dec): they're much the same thing (a host pays
for its people), but **clubs are small and corporations are massive**. Corporations might
also give employees who use the corporate side **full access to the app as an employee
benefit**. In your words: "kinda same thing but clubs would be small where as
corporations would be massive, also corporations might get access to the app as a benefit
for employees who used the corporate side of the app".

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| App access as a benefit | Optional | No | Yes / No. If yes, the organisation's people also get a full app subscription while the licence lasts |

### 15. Organisation role
Links a member to an organisation, and says what they can do there.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Organisation | Yes | Yes: one role per member per organisation | An organisation |
| Member | Yes | (as above) | A member |
| Role | Yes | No | Fixed list: **Admin / Coach or adviser / Participant** |
| Active | Yes | No | Yes / No |

### 16. Consent record
GDPR proof of what a member agreed to, and when. Needed because the app can hold health
and HR monitoring information, and shares progress with trainers and contacts.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | No | A member |
| What was agreed | Yes | No | Fixed list, e.g. Terms of use / Privacy notice / Share progress with trainer / Share with organisation / Marketing emails |
| Version | Yes | No | Which version of the wording they agreed to |
| Given at | Yes (the app sets it) | No | Date and time |
| Withdrawn at | Optional | No | Date and time. Members can withdraw consent at any time |

### 17. Payment record
Each payment taken or paid out. The card details themselves would be held by a payment
provider (e.g. Stripe), **never in this database**.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Payment ID | Yes (the app gives it) | Yes | A number |
| Member | Yes | No | Who paid |
| For | Yes | No | An app subscription, a plan purchase or a bundle |
| Amount | Yes | No | An amount in euro |
| Author's share / App's share | Yes for plan sales | No | 80% / 20% of the amount |
| Paid at | Yes (the app sets it) | No | Date and time |
| Status | Yes | No | Fixed list: Paid / Failed / Refunded |
| Provider reference | Yes | Yes | The payment provider's reference for this payment |

### 18. Payout (added 6 Dec)
The author's 80% share, sent to them.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Author | Yes | No | An author who has signed up (a linked member) |
| Payment | Yes | Yes: one payout per author per payment | The payment it came from |
| Amount | Yes | No | This author's agreed share of the 80% (one payout per author on a shared plan) |
| Paid out at | Yes (the app sets it) | No | Date and time: **straight after each sale** |
| Status | Yes | No | Fixed list: Paid / Failed / Refunded by author |

**Refunds** (your rule, 6 Dec): refunds are only given when an error happens. If an
author has been paid for something they didn't or shouldn't have provided, they must pay
it back. In your words: "refunds would only be issued when an error arises but if the
author has received money for something they didn't or shouldn't have provided they need
to refund any payments." How the money is recovered from the author wasn't discussed
(GUESS: please check).

---

## How the things connect

- One **author** writes many **plans**. Each plan has exactly one author.
- An **author** may be linked to one **member**, or to none for outside authors.
- One **member** can commit to many plans. Each commitment creates one **member's plan**
  (their own copy) of one original **plan**.
- One **member's plan** has many **weekly results**, many **progress entries**, and can
  have many **rebaselines**.
- A **member's plan** can have one **support buddy** (a paid member) and many **nominated contacts** (guests who see and comment, using the member's buddy credits).
- A **plan** can have several **authors**, with an agreed split of sales.
- A **member** has many **purchases/subscriptions**. Each one is for one **plan**.
- A **member** can give one **star rating** to each plan.
- **Friendships** link two members.
- A **member's plan** has many **comments**, and a comment can have many **replies**.
- A **member** owns many **checklists**. A checklist can belong to a **member's plan** or stand alone. It has many **items**, and each item has many **ticks**.
- **Members** can follow **authors**.
- *(Online version)* An **organisation** has many **members** through **organisation roles**. A **member** has many **consent records** and **payment records**.
- An **author** selling a plan with check-ins adds many **check-ins** to each member's plan they look after, and can see that member's progress.
- A **member** can have one active **app subscription** at a time.

## Delete rules

**When an author deletes a plan that members are using**

Rule: the author can't delete a plan while it's in use. They can only **hide** it from
the marketplace so no new members can get it. They can delete it fully once no one is
using it.

Your reason, in your words:
> "A plan needs to be honored for as long as a person has ongoing targets to be targeted,
> members can get prompts that a plan will cancel after 3 months of inactivity, they can
> then rebaseline the plan, or an author can decide not to allow the renewal"

**When an author closes a plan, or a plan goes inactive** (added 6 Dec)

Your rules, in your words:
> "an author can give 90 days notice that a plan is cancelling to allowing them to get out
> the plan, no new subscribers to that plan will be allowed from that point. If a plan has
> been inactive for 90 days it can be cancelled. Subscribers need to be aware of that also,
> that 90 days of inactivity will deem a plan inactive, your activity today is yours, you
> can choose to continue to pay, otherwise the subscription to the plan will cease, but if
> the plan is still available you can reactive with your previous data"

This means:
- An author can give **90 days' notice** that a plan is closing. From that point **no new
  members** can subscribe, and current members have the 90 days to finish.
- A plan with **no activity for 90 days** can be cancelled.
- Subscribers are told that **90 days without activity** makes their plan inactive.
- **A member's progress belongs to them.** When their plan goes inactive they can keep
  paying; otherwise their subscription stops, but their progress is kept.
- If the plan is still available, they can **reactivate it and carry on with their old
  progress**.
- **Confirmed:** the 90 days' notice is the one exception to "a plan can't be deleted while
  it's in use". An author can close a plan people are using, as long as they give 90 days'
  notice.
- The app sends members **reminders at 90, 60, 15, 5 and 1 day(s)** before the closing date.

**When a member deletes their account**

Rule: they can't delete their account while others depend on them. If people are using
their plans, or they have an active paid subscription, they must wait or hand the plan
over first. Their account is only closed after that.

Your reason, in your words:
> "if someone has a paid subscription and is actively using a plan, that is the plan is
> being used within the last 90 days, the plan must be available for those subscribers to
> finish their plan. A plan can be removed if no one is using it and people are given two
> notifications"

This means:
- **"Actively using"** = the plan has been used in the last **90 days**.
- Before a plan is removed, its users get **two notifications**. When they are sent, and
  how far apart, wasn't discussed (GUESS: please check).

**Not discussed (GUESS: please check)**
- Once a member's account is closed, their own copies, progress, weekly results and
  friendships are deleted with it. Their star ratings and reviews stay, shown as "Verified past user" (confirmed 6 Dec).
- Deleting a member's plan (their copy) also deletes its weekly results, progress entries
  and rebaselines.
- "Hand the plan over" means giving the plan to another author. How this works wasn't discussed.

## Diagram

```mermaid
erDiagram
    MEMBER ||--o| AUTHOR : "may also be"
    AUTHOR ||--o{ PLAN_AUTHOR : "co-writes"
    PLAN ||--o{ PLAN_AUTHOR : "written by"
    MEMBERS_PLAN ||--o{ NOMINATED_CONTACT : "shared with"
    MEMBER ||--o{ MEMBERS_PLAN : commits
    PLAN ||--o{ MEMBERS_PLAN : "copied into"
    MEMBERS_PLAN ||--o{ WEEKLY_RESULT : has
    MEMBERS_PLAN ||--o{ PROGRESS_ENTRY : has
    MEMBERS_PLAN ||--o{ REBASELINE : has
    MEMBER |o--o{ MEMBERS_PLAN : "support buddy for"
    MEMBER ||--o{ PURCHASE : makes
    PLAN ||--o{ PURCHASE : "bought as"
    MEMBER ||--o{ RATING : gives
    PLAN ||--o{ RATING : receives
    MEMBER ||--o{ FRIENDSHIP : "is in"
    MEMBER ||--o{ FOLLOWING : follows
    AUTHOR ||--o{ FOLLOWING : "followed by"
    MEMBER ||--o{ YEARLY_SUBSCRIPTION : pays
    MEMBERS_PLAN ||--o{ CHECK_IN : has
    AUTHOR ||--o{ CHECK_IN : writes

    MEMBER {
        number member_id
        text first_name
        text last_name
        text email "never duplicated"
        text username "never duplicated"
        text password
        image picture "optional"
    }
    AUTHOR {
        number author_id
        text first_name
        text last_name
        date date_created
    }
    PLAN {
        number plan_id
        text title "never duplicated per author"
        text goal
        text duration
        text intervals "number or text"
        number weekly_target
        number end_target
        text daily_targets
        text tolerance
        text price_type
        text why_its_paid "required for paid plans"
        number cost "optional"
        text bonus_deficit "optional"
        text reward "optional"
        text shown_in_marketplace "Listed or Hidden"
        text allow_renewal
        number version
    }
    MEMBERS_PLAN {
        number copy_id
        number version_copied
        date start_date "required once committed"
        date end_date "required once committed"
        date last_activity
        text status
        text result "Success or Failure"
    }
    WEEKLY_RESULT {
        date week_starting
        number target
        number actual
        text colour_worked_out
        text colour_changed_to "optional"
        text life_note
    }
    PROGRESS_ENTRY {
        date entry_date
        number value
    }
    REBASELINE {
        date rebaseline_date
        date new_end_date
        text life_note
    }
    PURCHASE {
        text type
        text bundle "optional"
        date purchase_date
        text active
    }
    RATING {
        number stars
        text review "required under 3 stars"
    }
    FRIENDSHIP {
        text status
    }
    CHECK_IN {
        date check_in_date
        text notes
    }
    YEARLY_SUBSCRIPTION {
        date start_date
        date renewal_date
        number amount
        text active
    }
```

## Decisions I made that you didn't specify

1. **Two kinds of plan record:** the author's original **Plan** and the **Member's plan**
   (their own copy). This follows from your choice B (members get their own copy and are
   offered updates), but the split is mine.
2. **A member's own plan is a Plan they authored**, so members who write plans are also
   authors.
3. **Price type as a fixed list** (Free / One-off sale (add-on) / Premium), confirmed 6 Dec.
4. **The taster is a whole free plan**, not a free part of a paid plan.
5. **Progress entries** (daily logging) were added so the app can work out the colours.
6. **Success / Failure** as the only allowed results. (Green / Amber / Red was replaced on 6 Dec by your green plus heat-map scale.)
7. **A reason is required** when a colour is changed or a plan is rebaselined.
8. **Status of a member's plan** (Active / Cancelled / Finished), for the 3-month
   inactivity rule.
9. **Star ratings are 1 to 5**, with averages shown as decimals (confirmed 6 Dec).
10. **Friendship status** (Pending / Accepted), carried over from October.
11. **Following** as its own thing.
12. **Date joined** added to Member.
13. **What gets deleted once an account is closed**, and that ratings stay as "Verified past user".
14. **Author Cost removed** (confirmed 6 Dec): prices live on the Plan, Access tier, Hosting licence, App subscription and Purchase.
15. **App subscription as its own thing**, with one active subscription per member. (The reducing price scale was replaced on 6 Dec by bundle deals.)
16. **Check-ins as their own thing**, with the author able to see the member's progress, and **"Why it's paid" required** on paid plans.

## Not covered yet

- **Club discounts (for future reference, 6 Dec):** a discount for clubs, e.g. running clubs.
- **Points for free plans (idea, 6 Dec):** authors who give plans away for free earn **points when people use them**, and can redeem points for merch or other things. In your words: "it might be worth looking at a points systems so people giving plans for free can get points for people using them, points can be redeemed for merch or ther things".

- **Organisations (new, 6 Dec):** in your words, premium plans "could be use for charity or
  public sector organizations' for health and wellbeing or even for HR monitoring against a
  performance improvement plan, work training plan etc. This would be more a desktop
  version of the application". This probably needs an **Organisation** with its staff or
  members and its trainers or managers. A first draft is in sections 14 to 16 (online
  version). Health and HR monitoring data is sensitive under GDPR, so who can see what will
  matter here.
- **Payments:** first drafts are in sections 17 and 18 (online version).
