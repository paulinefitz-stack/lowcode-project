# Data model: Goal & Plan Tracker

> **Note:** your template from `docs/data-model.md` wasn't available (it isn't in the
> `lowcode-project` repo on `main` or `goal-tracker`), so this draft uses the headings
> from your interview instructions. Send me the template and I'll move everything into it.
>
> Anything marked **(GUESS: please check)** is something you didn't tell me.
> Words in brackets explain database terms.

Drafted from the interview on 11 November 2026.

## What the app is

Members plan and track their own goals. They can write their own plans, use a free plan,
buy one, or subscribe to one. Authors can give plans away to build a following and star
ratings, then sell other plans. The app can be a plan marketplace, a place to build plans,
or simply a personal goal tracker.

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
| Linked member | Optional: blank for outside authors | Yes: one author record per member (GUESS: please check) | A member |
| Cost | Optional | No | Your meaning: a member pays a **yearly subscription** to build as many of their own plans or checklists as they want, and to use the app's library of plans as much as they like. Or they can **buy a plan as a one-off**, on a reducing scale: buying one plan costs more per plan than buying five. See sections 8 and 12. (GUESS: please check: this is a member's cost, so should it move off Author?) |

### 3. Plan (the author's original)
A plan as the author wrote it. This is what appears in the marketplace. A member's own
plan is a Plan where the member is also the author (GUESS: please check).

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Plan ID | Yes (the app gives it) | Yes | A number |
| Author | Yes | No | An author |
| Title | Yes | **Yes, per author**: one author can't have two plans with the same title; different authors can | Text |
| Goal | Yes | No | Text |
| Duration | Yes | No | e.g. number of weeks (GUESS: please check) |
| Intervals (weekly) | Yes | No | **A number or text**, e.g. "4" or "every Monday" |
| Weekly target | Yes | No | A number |
| End target | Yes | No | A number |
| Daily targets | Yes | No | e.g. no coffees, calories, exercise |
| Tolerance | Yes | No | How far off still counts as on track |
| Price type | Yes (GUESS: please check) | No | Fixed list: **Free / One-off sale ("traded" plan) / Paid with check-ins** (GUESS: please check: names). "Paid with check-ins" is an ongoing paid plan where the author, e.g. a personal trainer or language teacher, checks in on the member and tracks their progress |
| Why it's paid | Required for paid plans (GUESS: please check) | No | The author's description of why this plan is worth paying for |
| Cost | Optional | No | An amount in euro, or blank if free |
| Bonus/Deficit | Optional | No | e.g. eat or spend more at Christmas or on holiday |
| Reward | Optional | No | Text |
| Start date / End date | **Optional on the original**: each member picks their own | No | Dates |
| Shown in marketplace | Yes | No | Fixed list: **Listed / Hidden** |
| Allow renewal | Yes | No | Yes / No. The author can refuse renewal |
| Version number | Yes (the app sets it) | No | Goes up each time the author improves the plan |
| Date created | Yes (the app sets it) | No | A date |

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
| Support buddy | Optional | No | Another member (GUESS: please check: must they be a friend?) |
| Last activity date | Yes (the app sets it) | No | Used for the 3-month inactivity reminder |
| Status | Yes | No | Fixed list: Active / Cancelled / Finished (GUESS: please check) |
| Result | Set at the end date | No | Fixed list: **Success / Failure** (GUESS: please check). The app works it out; the member or buddy can change it |

### 5. Weekly result
One row (one line of information) per week of a member's plan.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | **Yes**: one result per week per plan (GUESS: please check) | A member's plan |
| Week starting | Yes | (as above) | A date |
| Target | Yes | No | A number |
| Actual | Optional until logged | No | A number |
| Colour worked out | Yes (the app sets it) | No | Fixed list: **Green / Amber / Red** (GUESS: please check). Green = on track or ahead; Amber = up to 25% off; Red = more than 25% off |
| Colour changed to | Optional | No | Green / Amber / Red, set by the member or support buddy |
| Reason for change | Required if the colour was changed (GUESS: please check) | No | e.g. "I was ill that week, don't count it" |
| Changed by | Required if the colour was changed | No | The member or their support buddy |

### 6. Progress entry (GUESS: please check)
What a member did on a given day, e.g. ran 5 miles. The weekly actual is worked out
from these. We didn't discuss this, but the app needs it to work out the colours.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | Yes: one entry per day per target (GUESS: please check) | A member's plan |
| Date | Yes | (as above) | Not in the future (GUESS: please check) |
| Value | Yes | No | A number, or ticked yes/no for daily targets (GUESS: please check) |

### 7. Rebaseline
A reset of a member's plan when they are off track by a set number of weeks. The original
is kept for comparison.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | No | A member's plan |
| Date | Yes (the app sets it) | No | A date |
| New end date / new targets | Yes | No | Dates and numbers |
| Reason | Yes (GUESS: please check) | No | Text |
| Weeks off track before it's offered | Yes | No | **Who sets this number, and its limits, weren't discussed** (GUESS: please check) |

### 8. Purchase / Subscription
A record that a member got a plan, whether free, bought or subscribed.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | **Yes**: a member can't buy or subscribe to the same plan twice while they already have it | A member |
| Plan | Yes | (as above) | A plan |
| Type | Yes | No | Free / One-off sale / Paid with check-ins |
| Plans bought together | Yes, for one-off purchases | No | A number. The price per plan goes down the more plans are bought together, e.g. one plan costs more per plan than five. The price bands aren't set yet (GUESS: please check) |
| Date | Yes (the app sets it) | No | A date |
| Active | Yes | No | Yes / No |

### 9. Star rating
| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | **Yes**: one rating per member per plan; it can be changed later | A member |
| Plan | Yes | (as above) | A plan |
| Stars | Yes | No | 1 to 5 (GUESS: please check) |

### 10. Friendship
| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member A and Member B | Yes | **Yes**: the same two members can only be friends once | Two different members |
| Status | Yes | No | Pending / Accepted (GUESS: please check: carried over from October, where friends both had to accept) |

### 11. Following (GUESS: please check)
You mentioned authors building a following. This would record which members follow
which authors.

### 12. Yearly subscription
A member pays once a year to build as many of their own plans and checklists as they want,
and to use the app's library of plans as much as they like.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member | Yes | Yes: one active yearly subscription per member (GUESS: please check) | A member |
| Start date | Yes | No | A date |
| Renewal date | Yes (the app sets it) | No | One year after the start date |
| Amount | Yes | No | An amount in euro (GUESS: please check) |
| Active | Yes | No | Yes / No |

### 13. Check-in (GUESS: please check)
When an author sells a plan **with check-ins**, they use the app as a progress plan for
their client, e.g. a personal trainer or language teacher tracking a member's progress.

| Detail | Required? | Never duplicated? | Allowed values / limits |
|---|---|---|---|
| Member's plan | Yes | No | A member's plan bought as "Paid with check-ins" |
| Author | Yes | No | The plan's author (or a trainer or teacher they name) (GUESS: please check) |
| Date | Yes (the app sets it) | No | A date |
| Notes | Yes (GUESS: please check) | No | Text, e.g. feedback or advice |

What the author can see or change in the member's plan wasn't discussed (GUESS: please
check). For now, they can **see** the member's progress and add check-ins.

---

## How the things connect

- One **author** writes many **plans**. Each plan has exactly one author.
- An **author** may be linked to one **member**, or to none for outside authors.
- One **member** can commit to many plans. Each commitment creates one **member's plan**
  (their own copy) of one original **plan**.
- One **member's plan** has many **weekly results**, many **progress entries**, and can
  have many **rebaselines**.
- A **member's plan** can have one **support buddy**, who is another member.
- A **member** has many **purchases/subscriptions**. Each one is for one **plan**.
- A **member** can give one **star rating** to each plan.
- **Friendships** link two members.
- **Members** can follow **authors** (GUESS: please check).
- An **author** selling a plan with check-ins adds many **check-ins** to each member's plan they look after, and can see that member's progress.
- A **member** can have one active **yearly subscription** at a time (GUESS: please check).

## Delete rules

**When an author deletes a plan that members are using**

Rule: the author can't delete a plan while it's in use. They can only **hide** it from
the marketplace so no new members can get it. They can delete it fully once no one is
using it.

Your reason, in your words:
> "A plan needs to be honored for as long as a person has ongoing targets to be targeted,
> members can get prompts that a plan will cancel after 3 months of inactivity, they can
> then rebaseline the plan, or an author can decide not to allow the renewal"

**When a member deletes their account**

Rule: they can't delete their account while others depend on them. If people are using
their plans, or they have an active paid subscription, they must wait or hand the plan
over first. Their account is only closed after that.

Your reason, in your words:
> *(Not given yet: please add.)*

**Not discussed (GUESS: please check)**
- Once a member's account is closed, their own copies, progress, weekly results and
  friendships are deleted with it. Their star ratings stay but are shown as "Former member".
- Deleting a member's plan (their copy) also deletes its weekly results, progress entries
  and rebaselines.
- "Hand the plan over" means giving the plan to another author. How this works wasn't discussed.

## Diagram

```mermaid
erDiagram
    MEMBER ||--o| AUTHOR : "may also be"
    AUTHOR ||--o{ PLAN : writes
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
        number cost "optional, meaning to check"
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
        text reason_for_change
    }
    PROGRESS_ENTRY {
        date entry_date
        number value
    }
    REBASELINE {
        date rebaseline_date
        date new_end_date
        text reason
    }
    PURCHASE {
        text type
        number plans_bought_together
        date purchase_date
        text active
    }
    RATING {
        number stars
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
3. **Price type as a fixed list** (Free / One-off sale / Paid with check-ins), based on
   your marketplace answer.
4. **The taster is a whole free plan**, not a free part of a paid plan.
5. **Progress entries** (daily logging) were added so the app can work out the colours.
6. **Green / Amber / Red** and **Success / Failure** as the only allowed values.
7. **A reason is required** when a colour is changed or a plan is rebaselined.
8. **Status of a member's plan** (Active / Cancelled / Finished), for the 3-month
   inactivity rule.
9. **Star ratings are 1 to 5.**
10. **Friendship status** (Pending / Accepted), carried over from October.
11. **Following** as its own thing.
12. **Date joined** added to Member.
13. **What gets deleted once an account is closed**, and that ratings stay as "Former member".
14. **Author Cost** kept where you listed it, filled in with your meaning, although it now reads as a member's cost.
15. **Yearly subscription as its own thing**, with one active subscription per member, and **plans bought together** added to Purchase for the reducing price scale.
16. **Check-ins as their own thing**, with the author able to see the member's progress, and **"Why it's paid" required** on paid plans.

## Not covered yet

- **Checklists** (one-off, repeating, reusable templates, shared lists, and ticks counting
  towards % achieved). You chose these in your first answers, but they aren't in your
  table, so they're left out of this draft.
- **Coaches:** partly covered by check-ins. Still open: can an author or trainer change a member's targets, and can the member stop them seeing their progress?
- **Comments** on progress.
- **Payments:** how money is taken and paid to authors.
- **Who gets the money** from one-off plan sales: the author, the app, or a share of both?
- **Running online or on your own computer.** Anyone can sign up, but in October the app
  was local only.
