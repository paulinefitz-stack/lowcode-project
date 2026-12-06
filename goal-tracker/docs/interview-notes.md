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

## Open questions session (2026-12-06)

### Q10 reason: member can't close account while others depend on them
- "if someone has a paid subscription and is actively using a plan, that is the plan is being used within the last 90 days, the plan must be available for those subscribers to finish their plan. A plan can be removed if no one is using it and people are given two notifications"

### Who gets the money from plan sales
- "a share, the author gets 80% and the app gets 20%, the idea is check in plans will cost more as the author is doing ongoing work"

### Added rule: closing a plan and 90 days of inactivity
- "an author can give 90 days notice that a plan is cancelling to allowing them to get out the plan, no new subscribers to that plan will be allowed from that point. If a plan has been inactive for 90 days it can be cancelled. Subscribers need to be aware of that also, that 90 days of inactivity will deem a plan inactive, your activity today is yours, you can choose to continue to pay, otherwise the subscription to the plan will cease, but if the plan is still available you can reactive with your previous data"
- Confirmed: "this rule is what I want to apply rule lets an author close a plan that people are using, as long as they give 90 days' notice, the app should give reminders at 90 days, 60 days, 15 days, 5 days and 1 day to closing."

### Cancelling a subscription
- "Subscribers can terminate within their billing cycle, so if i started on feb 5th and have paid up until mar 5th, I can cancel anything before mar 5th including on the date. I would like users to be given ability to cancel exactly at last minute of their subscription, so i signed up at 14:59 on Feb 5th, I have until 14:58:59 on Mar 5th"

### Q3 trainers (part answer) and app summary
- "yes a member can stop a trainer seeing their progress but this isn't advisable."
- "The idea is the app will have a paid subscription to multiple plans, the ability to create your own private plans from scratch or from plan templates, the ability to keep personal plans private or shared with nominated contacts or put up for wider sale, and specific plan premium option where say you pay 50 per month to see a dedicated training plan for your paid personal trainer, you can pay to only see this plan or you can see it through your own app for 20% discount"
- Still to answer: which of see progress / add check-ins / change targets / override colour / rebaseline a trainer can do.
- Trainer permissions: "yes do all of these, these would be for more expensive type plans, where you are effectively buying consultation, analysis, monitoring, motivation. Or could be use for charity or public sector organizations' for health and wellbeing or even for HR monitoring against a performance improvement plan, work training plan etc. This would be more a desktop version of the application"

### Q4 Rebaselining
- "no limit on how many times a plan can be baselined, things happen life changes, rebaselining should be seen as mostly positive we are meeting to where you are right now, not where you think, hope, wish you were. You can use app default settings as over 20% off target, you can put your own, and your coach/adviser can set, off track is heat mapped so the more off track the "harsher" the colour. it runs light orange to burning red with fire type logo/image/emoji"
- Heat map bands: "say 1-5% of track is slightly slightly orange mostly green and that mixes continues up to 20% off track which is orange, 20%-40% bring you through orange to red, 40%-60% and over 60% off track bring you to fire."
- Over target: "Also over target can be issue such as too much weight lost, too many miles ran or too much time spent studying. The app is to help achieve something meaningful and sustainable, there needs to be checks around over target as well - what is cost of over target?"

### Q5 Over target and who controls targets
- "I would like scales to be customizable but generally 40% off target is red, moving to fire at 60% off target. I would like check in points again customisable but kicking in from 15% over target, and I like the blue suggestion. targets are customisable the member sets them, the app sets them for common plans like couch to 5k and beginner fitness level, and some plans will be controlled by coach/adviser and you can comment but can't change and you can't rebaseline yourself"

### Q6 Pricing
- "yeah pricing I need to work through but for now the pricing is 10 euro per month, or 100 for year for libraby of plans and making your own plan. I think other plans which are bought on ad hoc individual basis could be priced as anything the coach/adviser wants. Currently I am thinking the the seller can off bundle deals, or the app may offer bundle deals on time to time but these will be set at the time"

### Q7 Where the app runs
- "i am doing this for a course but would like to see if I could get funding in the next year for it, what do you recommend"
- Chose: local for now, designed so it can go online later; add online-only parts (organisation logins, consent records, payment records) to the data model, marked for later.

### Q8 Checklists
- Repeating: daily, weekly, or any schedule the member picks ("as described").
- Shared lists: "Both for this anyone can tick any item and items can be specific to particular people, for example 'Dad packs the passports'"
- How ticks count: "For C, can apply as required" (side by side, combined, or its own target).

### Q9 Comments
- "yes to all of these": friends, nominated contacts, support buddy, trainer/coach and organisation staff can comment; on the whole plan, a week, a day's entry or a checklist; the member can delete or hide comments on their own plan; people can reply.

### Q10 Paying authors
- "ideally straight for payment, refunds would only be issued when an error arises but if the author has received money for something they didn't or shouldn't have provided they need to refund any payments. An author needs to sign up to the app, that is the only way to get paid"

### Guesses round (6 Dec)
- 1, 2: yes. "members can collaborate on a plan and decide on sales divisions between return so a plan could have multiple authors with an agreed division of sales."
- 3 & 4: "a support buddy can be given guest access but only sees and can comment on that plan, they could do this without signing up, they can comment but can't rebaseline or set new targets"
- 5: yes
- a (guest buddy and colour): "a guest buddy can comment but not over ride it, or maybe you can buy additional credits for the a buddy to over-right anything but this is chargeable pause for now"

- Buddy credits: "so the buddy can comment but not over ride anything, but buddy credits can allow a friend to comment, say 100 buddy credit would be supplied each month with your subscription but not carried over, you can buy more if needed"
- Use cases: "also potential use is college projects, groups planning weekend away, weddings etc can you log that is the use case, as well as HR performance, training, dieting, checklists, saving for deposit, well being, daily care plans etc, can these all be logged in the use case"
- b (nominated contacts vs buddy): "yeah I think a nominated contact and a buddy are the same thing but with their access rights, a nominated contact is outside the app, they use your credits to comment, they are guests of the application not members. A buddy is also a paid member, they can comment and suggest changes, re-baseslines, you could allow them to be a co-author, for the paid 'super' or you are paying someone to support you through a plan"
- c (co-authors): "yes, co-authors have to both agree to the sales split. a co-author could be bought in along the way and for them to be a co-author they need to agree the split, you can be a co-author and have 0%-99.99% of the sales split. In organizations that would buy a corporate plan with licenses this model might be different as no revenue os being generated it's more plans are being hosted here"
- Guess 8 (duration): "could be days or weeks"
- Guesses 6-14: "6. yes, 7yes but i might need to come back to it for 9 star ratings can be 4.3 etc 10.correct, 11.yes, 12yes 13.yes, 14. there will be a subscription per month to use the app, then after that plans are free, one-off sale add-ons or paid premium plans with check-ins/updates by someone or something (like AI)"
- 9: "yes I think a part star would be useful."
- 14 follow-up: "a member will get some sort of discount on extra functionality for premium plans, compared to just a nominated contact following a plan, they both will still need to buy the plan"
- 15: "yes a reason is to help the person themselves, chest infection couldn't work/run/excercise, savings off track due to car issues, it's a support comment, use a helpful term like this if possible."
- 15 name: "for 15 I like the term life note, good suggestion"
- 16a: "it can be both, but a check in would be better to say it was reviewed and helpful notes if possible."
- 16b: "yes that is absolutely necessary"
- 17-25: "17. yes, 18.yes for now but keep under review, 19 yes, 20. yes, 21. yes, 22. is there a better term that former member, also can comments be added an an option to star ratings 23. can you clarify for me, 24. yes , 25. yes"
- 22: "i LIKE Verified past user, and ratings under 3 need a comments so the author knows what went wrong"
- 23: "Thinking, so a member can sell their plan for free if they wish and give ownership of it to the app library, they are still credited as the author and can build a profile but they don't receive any money for it, but they can still update it but the app holds the right to it, and can over write their changes, they can still receive reviews on the app for their plan and use it as a way to build their brand. Can you add for future reference a discount for clubs such as running clubs. , also a club could use the app platform to" (message cut off)
- Pricing models: "so for the running club example, or anyone or organisation really, a pricing model could sit outside for one off plan, so a running club buys that options for 30 days or 5 years or whatever and its a price per use model, 100 users to access plan is X, so the author pays the cost of the user to access, and another option could be author uploads plan for free and users buy to access it, so for a personal trainer with individual plans for individual poeple they are a app member and check in etc. For a running club, they buy to hosty the plan and members to access it and get advice, there could be different tiers of advice/credits. LaSTLY an autgor creates a plan for free and members pay to access and the level of access is again tiered"
- 23: "yes remove author" (Cost removed from Author)
- Free plans: "for free, it is only free to members in section 2"
- Pricing review, app subscription: "10 euro per month, access to all plans in library, build you can build unlimited apps and plans for yuorself, 100 buddy credits for nominated contacts so they can comment on your plan, unused credits don't carry over, and you can buy more. You can cancel up to the last second of your billing cycle. a fellow app members doesn't use their credits to comment and can make suggestions for base line etc"
- "1. yes, 2 unlimted plans and checklists and 3. only people you invite can make changes to the app, outside the app they are nominated contacts and use your buddy credits and can comment only, an invited fellow app member can make comments, make suggested changes and won't use up your buddy credits"
- Non-members: "non members can't access plans unless someone else is paying for it, either the author or themselves"
- "1. they pay a set app price per plan, 2. members get 20% discount on one off plans also"
- "personal trainer can be removed it's not needed"
- Host pays: "they are only paying for hosted plan, also it might be worth looking at a points systems so people giving plans for free can get points for people using them, points can be redeemed for merch or ther things"
- Corporate vs host pays: "kinda same thing but clubs would be small where as corporations would be massive, also corporations might get access to the app as a benefit for employees who used the corporate side of the app"
- "bundles could be for members and non members"
- Hosting split: "no split, the pay the app an upfront cost for hosting and no sales are generated, or they can host for free but users pay to access the plan, this is where the tiers of access come in such as comments only, rebaseline suggestions or full premium monitored access on individual plans"
- Tier sales on plans hosted for free use the 80/20 split: "actually yes"

## Status (6 Dec 16:45)
- All open questions and guesses 1-25 answered; pricing models reviewed one by one.
- Remaining smaller guesses are marked (GUESS: please check) in data-model.md.
