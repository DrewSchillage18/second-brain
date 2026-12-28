---
status: saved
source: https://youtu.be/oYPrhYiPaMY
uploaded: 2026-12-09
created: 2026-12-28
tags: [video, ai-agents, podcast, obsidian, memory, test-run]
---

# Build a 1-Person Business with AI Agents

- **Source:** https://youtu.be/oYPrhYiPaMY (YouTube, Greg Isenberg, Startup Ideas Podcast)
- **Video date:** 2026-12-09 (uploaded)
- **Length:** 39:56 (2396 s), 1280×720
- **Captions:** the caption request was rate-limited, so the transcript was made on the Mac with the local model (`small.en`). It has 850 segments. Expect small word errors. The guest's name is spelled "Kenshi" in the transcript, though some lines have it as "Kenchi".
- **Tags:** #ai-agents #podcast #obsidian #memory #test-run

## Summary
Greg Isenberg interviews Kenshi, a friend in Vancouver. Kenshi says his company reached an $80M run rate in about seven months with three people and a set of AI agents. They work as "departments" that run in the cloud. Each department has skills, memory, a self-improvement loop from feedback, scheduled jobs, and a configurable model. Memory is Markdown files kept in Git, indexed by a small local embedding model into Postgres. Each department has its own Slack channel and each task gets its own thread. He says the model bill is about $1,700 a day. He also says the app work is about narrative chat for women, and that distribution is mostly paid ads.

## Main points
1. Departments start semi-manual. The team reviews every step at first, and the department gets better with feedback. Launch and spend still need a human.
2. Feedback works when you say why something is wrong and the principle behind it, not just what to change.
3. Each department has: skills, memory, a self-improvement loop, scheduled jobs, and a model.
4. Memory has three kinds of Markdown file: important facts loaded every run, a log of what was done, and lessons and rules from past mistakes.
5. New departments come from an interview in Slack. The agent asks about the identity, tasks, data sources, guardrails, and success metrics, then spawns the department.
6. Infrastructure: Slack is the interface. A dispatcher checks Slack every 10 seconds and gives each task to a free cloud worker. Render and AWS host the workers.
7. Taste and domain knowledge are what the agents can't supply. His app's audience is women, and the case is that underserved markets matter.
8. Distribution is mostly paid ads. He recommends studying competitors' ads in the Meta Ad Library, then using judges modeled on your customer to rate new ads.

## Key moments
- 00:00: The headline claim: $0 to $80M run rate with three people.
- 05:05: Autonomy: departments are "creative directors" for agents, moving from semi-manual to automatic over time.
- 07:20: Feedback tip: explain why, and give the higher-level principle.
- 08:08: The departments' primitives (skills, memory, self-improvement loop, model, scheduled jobs).
- 09:06: The three Markdown memory types.
- 11:51: Creating a new department by interview.
- 15:45: The memory repo they copied (G-Brain by Gary Tan), and why Markdown and Obsidian-style notes suited them.
- 20:24: Slack, the dispatcher, and cloud workers.
- 22:53: The cost: about $1,700 a day, which the speaker equates to about 60 full-time staff.
- 25:02: "Taste, judgment, and domain knowledge" as the one thing the tools don't provide.
- 28:00 to 29:30: The app case, with the Sensor Tower check of revenue.
- 33:23: Distribution.
- 37:50 to 39:13: The Meta Ad Library advice.

## Next step
**Try it.** The memory setup (facts, a log, and lessons, kept as Markdown and searched by an index) is close to how this vault is already organized. A small test would cost nothing. One line, using a note or two from this vault, would show whether it helps.

## What I checked
- **Not checked:** the $80M run rate (the speaker cites Sensor Tower's chart), the $1,700 a day cost, the "about 60 full-time employees" comparison, the G-Brain repo and its author, the Render and AWS details, and the description of Meta's Ad Library.
- **Checked on screen:** the cost slide shows "$1,690 a day" and the chart is labeled "$0 → $80M run rate in 7 months." Both are the speaker's own slides, not outside checks.

## Frames kept
- `frames/t_028.jpg` (13:38): the "Anatomy of an agent department" slide, which lists the parts.
- `frames/t_046.jpg` (22:44): the "$1,690 a day" model-cost slide and the headcount comparison.
- `frames/t_050.jpg` (24:45): the "$0 → $80M run rate" slide with the Sensor Tower check. The check itself is discussed around 29:00.

The other 76 frames were read and not saved. They are mainly the speakers and the slides for memory, interviews, and Slack.

## Report (transcript and timeline)

# Build a 1-Person Business with AI Agents

> **Evidence bundle** -- frames + narration captured by `/watch-video`. 
> Add your analysis above or below this block; do not edit the timeline below.

## Source

- **URL:** <https://www.youtube.com/watch?v=oYPrhYiPaMY>
- **Title:** Build a 1-Person Business with AI Agents
- **Uploader:** Greg Isenberg
- **Source:** youtube
- **Uploaded:** 2026-12-09
- **File:** `Build_a_1-Person_Business_with_AI_Agents.mp4`
- **Duration:** 2396.1s (1280×720)
- **Audio:** aac @ 44100 Hz, mean volume -20.0 dB
- **Language:** en (p=1)

## Timeline

### 00:00

> Can we talk about that there's entrepreneurs that are going from zero to $80 million in revenue with just three employees, AI agents are doing everything

### 00:09

> and they're doing it in eight months? That's like the state of the world we are in right now. Yes, it's not everyone, but there are people who are doing it. So the question is how?

### 00:18

> And by the way, the example I'm using is a friend of mine. His name's Kenshi. He lives in Vancouver. He didn't raise venture capital money to do it. He doesn't live in Silicon Valley.

### 00:27

> And I had him on the pod because I think that it's important for you to learn how to do this too. In this episode, he's going to break down the primitives

### 00:35

> for actually doing this sort of thing. AI native departments that run your SEO, that run your ads, that can create thousands of ads every single month

### 00:45

> that customer service that deals with tons of customer service, all AI agents. He explains it. He explains the journey he's been on.

### 00:54

> This is an incredible episode. No one is sharing this content on the internet. I think this is the first time he's done a podcast where he explains it. So you're getting it first on the Startup Ideas Podcast.

### 01:05

> This gets 5,000 likes, comments, and subscribes. I'm going to include some more tips and ideas for creating AI native departments. Enjoy the episode and let's get into it.

### 01:23

> I begged Kenshi to come on. He agreed to share some sauce. This guy went zero to $80 million run rate

### 01:31

> in seven months with three people and a fleet of AI agents. Kenshi, by the end of this episode, what are people going to learn? Well, I think there's a lot of attention being given

### 01:44

> to how to be a native, an AI native company. A lot of folks are making it more complex than it needs to be. And so by the end of this episode,

### 01:53

> I'm going to take you all through how we set up this company to run in an AI native fashion, how we set up our virtual departments

### 02:02

> and our fleet of agents, how we structure it, how we make decisions with it, and how we use that to get the outcomes

### 02:10

> that we've described in terms of our growth rate. And so by the end of this, hopefully there'll be some inspiration or raw material that you can use

### 02:18

> to take this and copy our structure and be able to do it yourself. Or just feed it to an agent and go and just copy it, right? I think what I hope to get out of this episode

### 02:30

> is you've done something remarkable that few people have done. You've created AI departments. You've gone from zero to $80 million in seven months.

### 02:40

> You have three people on your team. You don't live in Silicon Valley. You live in Vancouver. I want to inspire people to do the same,

### 02:51

> but I also want them to have some of the core primitives so that they can go and do it themselves. So thanks, Kenshi, for committing

### 03:01

> to hooking up the audience, bringing them inside the kimono. Let's get into it. But yeah, let's take a look. So our fleet is basically me and two buddies.

### 03:15

> Every morning we have a daily sync and we talk about what we want to do and we just brainstorm and our agents build it all for us.

### 03:24

> So our factory is effectively nine virtual departments. They all run on cloud servers.

### 03:32

> So we talk to it through Slack, just like we would a human coworker. And yeah, to give you a quick overview,

### 03:41

> the one that's really cool is we have an agent whose only job is to build new departments. So this one, and we call it Agent New Agent,

### 03:51

> it interviews us right to spec. At the end of that, a new agent department is spawned and that gets its own Slack channel

### 04:00

> and we get invited to that Slack channel. Right now we have customer support, product performance,

### 04:08

> which basically analyzes our product metrics. We have creative ops, which makes and tests ad creatives. Right now, this one is generating about 3,000 ads a month.

### 04:19

> We have chat QA, which it's kind of like product quality. We have marketing ops, which runs our marketing campaigns,

### 04:28

> UGC ops, which runs our UGC campaigns manages those influencers. We have SEO ops, which also writes our SEO,

### 04:37

> does our app store engine optimization as well. And then we have a new department called LLM ops, which monitors all our LLM providers to make sure

### 04:46

> that we still have the right quality and cost and P50 and P90 latency. How much of this is autonomous versus semi-autonomous?

### 04:57

> Because I think the conversation a lot of us are having is like it would be the dream to have something completely autonomous.

### 05:05

> But where do you see the role of, yeah, so how do you see that? In the beginning, every department starts out

### 05:14

> almost semi-manual. There are like tons of human gates. And I'll talk about this a bit later, but we have a self-improvement loop.

### 05:22

> So with feedback in the self-improvement loop, they slowly get better. But in the beginning, everything sucks and you have to check everything. An example would be for creative ops,

### 05:32

> I had to manually review every idea and then from idea, I had to review the ad script and I had to review the generated ad assets and then review the final ad.

### 05:42

> And at this point, it's now everything is automated except for go or no go, launch the campaign.

### 05:50

> Customer support is completely automated at this point. Product performance is completely automated, but it varies by department. Depending on how much trust we have in the department.

### 06:01

> Cool, yeah, it's almost like you can plot it on a X and Y axis around how much trust versus how much autonomy you wanna give it.

### 06:11

> And different departments might be plotted differently on that graph. And I think as, it's sort of like we're kind of,

### 06:22

> we're like these creative directors for agent departments now. Like that's the role of us as entrepreneurs. And I think it's important to think about

### 06:30

> where each department sits on that X, Y axis. Totally, and so right now,

### 06:41

> a lot of our departments are pretty much automated except for instances where they're publishing outside the company or they're going to spend money.

### 06:50

> And even then, at some point, you might increase the budget that they could spend autonomously without human input. So in the beginning, after we set up the structure,

### 07:02

> we ran it and all of the tasks, like the outcomes were terrible, really, really bad. To the point where I'm like, oh man,

### 07:10

> was this like, why did we even decide to do this? But we just kept giving it feedback.

### 07:20

> And it's important that you give good feedback. Don't tell it what's wrong and what to do, tell it why it's wrong

### 07:29

> and the higher level principles that are important to you in order to achieve good outcomes. Kind of like how you would manage a real employee. And then by about the sixth time

### 07:39

> or the sixth iteration, the work starts to look passable. And then by the 20th iteration, it's better than what you could do in narrow tasks.

### 07:49

> So an example would be customer service. At my previous company, we had a team of 15 to 20 customer support agents and we prided ourselves

### 07:58

> on being really good at customer support. Our agent virtual department for customer support is now better than my previous company,

### 08:07

> you know, completely autonomously. Yeah, so these are the departments and the way that we can improve after giving feedback

### 08:16

> is we kind of just had a set of primitives that we give each agent department. So each agent department has skills.

### 08:26

> It has memory, a self-improvement loop, a configurable model. Some models are better at writing, for example. We've been using Gemini Neon or Argon

### 08:35

> instead of like, you know, Clod and then scheduled jobs. So, you know, you can configure like repeatable tasks or loops that it will do.

### 08:44

> And within that anatomy of an agent department, we have memory. And so this is how, you know, with feedback, we can get better and better results over time.

### 08:56

> Effectively, it's like each department has thousands of markdown files that we store in Git. And, you know, the markdown files come in three categories.

### 09:06

> You know, one, like what are the important facts that must be loaded on each run? Two, a log book of what we already did

### 09:15

> so it understands like the history and state of things. And three, lessons and rules. You know, like when did I do something that was wrong

### 09:25

> and like what was the feedback and like what did I learn from that? And we have a small like local embedding model that embeds those into a Postgres database

### 09:34

> so it could search it. And then it keeps the context small with every request or task that we do. So, you know, like before every decision or task,

### 09:43

> it asks, you know, what do I know about this? And it loads some subset of those three types of markdown files. Yeah, it's so interesting because like if you go back a side even, you know,

### 09:55

> I think so many of us are trying to, we're kind of overwhelmed around this whole concept of an agent department.

### 10:03

> And we think that there's so much we need to do, but at the core of it, it's really just this. Yeah, totally.

### 10:12

> I feel like if you just give your agent some way to improve itself with feedback, eventually, you know,

### 10:21

> and the models are getting better every day, like you'll just get there. I remember when we first launched this, it was really, really bad in terms of its task execution

### 10:33

> until all of a sudden, it seems like it wasn't. Exactly, and I think like if anyone, if you take one thing away from this podcast,

### 10:42

> I know we're still recording it, but like to me, this is probably one of the biggest things to take away. If you wanna create an agent department,

### 10:52

> first of all, why create an agent department? Because you wanna end up creating something like Kenchi's created, you know? Zero to 80 million, small team scaled quick.

### 11:01

> And we should talk about like your product later too, and like other opportunities that you see. But I think like, okay, so we understand the why

### 11:11

> and the what is this. And I think the question a lot of people have now would have is like, okay, how do I actually create skills?

### 11:20

> You talked a little bit about memory. How do I create self improvement? How do I create scheduled jobs? You talked about the models you like, the Google models. Talk about why you like the Google models.

### 11:30

> By the end of this podcast, I want people to leave with some semblance of how to actually do these things. Yeah, one thing that's like really interesting

### 11:41

> with respect to the creation of new agents or departments is sometimes, at least I know for me, like I don't always know exactly what I want.

### 11:51

> And so our creation process starts with an interview. And this was inspired by Cloud Code

### 11:59

> where they started having like the interview loop for things, and this like totally has helped us create brand new departments

### 12:08

> with like as little overlap as possible, you know? And how it works is like you go into the Slack channel called New Agent and you just say, I wanna create like an agent to do X.

### 12:19

> And you describe the job. And then it will like try to figure out whether or not it should extend an existing department or it's determined to be like a new department.

### 12:29

> And then it really tries to understand like what you want and what tools it needs and what its responsibilities are and what good outcomes are.

### 12:37

> So we basically use it to help us write the spec for each new department. And it asks for like the identity and mission, its responsibility is like the concrete tasks

### 12:48

> that it does, the data sources, like what tools and dependencies will this need? How do I make decisions? What guard rails like do I need to have?

### 12:57

> Like, you know, like, oh, can this go straight to customers or should it be a draft or whatnot? You know, like how,

### 13:07

> what kind of scope of task should I be approaching in Slack? What are the things I need to do on a schedule in terms of my loops, you know,

### 13:17

> success metrics and self-improvement? There's basically nine categories that it covers. And by then, you know, at the end of that,

### 13:25

![13:25](frames/t_028.jpg)

> you get a Slack channel and you get invited to that channel and now you have a new department ready to go.

### 13:34

![13:34](frames/t_028.jpg)

> And the cool thing is, you know, each department has its own sort of memory and its own department brain,

### 13:43

![13:43](frames/t_028.jpg)

> but because it's on the cloud, it's all shared. So it's a giant company brain. So departments can talk to each other and they are now. So for example, our marketing creative department

### 13:52

![13:52](frames/t_028.jpg)

> constantly talks to customer support and our creative ops department to understand how to make better marketing campaigns.

### 14:01

> Sometimes they argue, which is like one of the things that we had to resolve where, you know, they're basically looking at different sources of information

### 14:09

> and we have to come in and say like, okay, no, this is the authoritative source of information that you should all follow. But yeah, like it helps that they can also share

### 14:19

> and collaborate with each other. One of the things that you mentioned was like, like, how do you create something like this? You know, like I'm almost like,

### 14:27

> if you have to admit, it's like not very hard. It's, you know, I would say like you could take something like this structure, you know, it's very lightweight.

### 14:37

> Take a structure with the design of vertical agents, memory, a self-improvement lap loop and, you know, connect it with the ability to interface with Slack

### 14:45

> or anything with threads. And for us, that was the right user experience. We just wanted to be able to talk to our agents like we would a human coworker and we like messaging.

### 14:56

> And you could just tell like Clod or Codex or Antic gravity about the structure and it will build it. And you can point to that repos that you like for inspiration. So for example, for memory, we used G-Brain by Gary Tan.

### 15:08

> And we just said, here's the link to the repo, like based on my requirements, like what should we take in from this repo? And you can do this with like many open source projects

### 15:17

> and, you know, you can have something like this up and running in half a day.

### 15:25

> So G-Brain is, people love G-Brain and memory is just such a important part

### 15:34

> of the whole puzzle. For folks who don't know what G-Brain is, can you talk about your experience with G-Brain? And did you look at any other either open source stuff

### 15:45

> or non open source stuff when you were evaluating memory providers? Yeah, so G-Brain, and just for context, here's our memory.

### 15:56

> G-Brain was like very aesthetically pleasing to us because our agents were already writing

### 16:04

> tons and tons of Markdown files. And a lot of the meta back in the day was people using Obsidian over Markdown files.

### 16:14

> And, you know, we did look at a few other repositories. I don't recall off the top of my head what they were, but the general question we wanted to answer was,

### 16:23

> okay, these agents are writing down a lot of information. What is the best way to recall pertinent bits of information

### 16:32

> or memory when we need it for a given task at hand? And G-Brain was like, I think it was just like really public at the time. And so, you know, we said, okay, like,

### 16:42

> take a look at this repo. This is the problem we're trying to solve, which was recall over many Markdown files. And I'm positive it probably looked at other repos

### 16:52

> in its research process, but it was basically me just talking to Claude at the time and thinking like, I want to build this. Just here's the structure I have in my head

### 17:02

> and here are some repos I think that are doing cool things. Just go build it. I will caveat that with like, you know, my background is in computer science

### 17:12

> and so are my co-founders. So there was a lot of back and forth on design decisions from like an engineering perspective.

### 17:20

> And I think my background there did help. But in general, like my big takeaway with, you know, like models today as it comes to engineering

### 17:30

> is they'll tend to like scope creep or overcomplicate things. So it was basically me saying like build this and then like some variant of like,

### 17:39

> how do you make it simpler and better? Like, you know, like 20 times over. Okay, even simpler and better. Which, you know, sounds like kind of dumb,

### 17:48

> but it worked for us. And do you think if you're non-technical, maybe you're a product manager, you're a marketer, do you think you could, you know,

### 17:59

> implement something like a G-brain or is it really require some engineering background to get the most out of it?

### 18:08

> I don't think so. I think like someone could take a look at this podcast episode and take a look at some of the structure that we've talked about with respect to the anatomy of a virtual department,

### 18:19

> how to create new departments and the memory, and then like point their agent at that, at the structure, as well as like, you know, some repo that they think has good memory

### 18:30

> and it'll get something up and running. That's pretty good. Yeah, I agree. And I think a lot of people, they see things like G-brain

### 18:39

> or they hear things like memory and it feels very complicated. It feels very engineering forward. So if you're non-technical, you tend,

### 18:47

> I've noticed just from friends, like they sort of miss the memory piece of the puzzle and it just, you know, it doesn't work without memory.

### 18:58

> Like you're not gonna be able to create a sustainable agent department if you don't have core memory, like a very good memory because the whole idea here is you wanna make something

### 19:09

> that gets better over time, that compounds over time and something that doesn't hallucinate, right?

### 19:17

> If you're dealing with customer service, for example, you can have no memory or short memory. Totally. That's exactly the point, you know?

### 19:27

> And I think from the very beginning when it first started off as vibe coding, you know, everyone was thinking about how to manage context and memory, right?

### 19:37

> For the exact reason that you described. How does, you know, how does my framework get better over time? And I think that underlying models

### 19:47

> are improving at such a fast pace that we find that we're stripping away more and more of the frameworks to help manage the memory

### 19:55

> because, you know, something simple will just work. And it's, you know, moving more toward organizational design.

### 20:05

> Like how do I work with the agents and how do I make sure that they have the appropriate information for the task on top of this self-improvement loop in order to get the outcomes that you want?

### 20:16

> Kenchi, can you talk more about how, how kind of Slack coordinates with the agents in the cloud and the company brain?

### 20:24

> Walk me through it. Yeah. So at the very top, you know, it's myself and my two co-founders.

### 20:32

> And this is basically where we ask our agents to, you know, do something or review or do analysis. And this is where we do all approvals.

### 20:41

> And then we have Slack, which is, you know, as you know, the one channel per agent and one thread per task to keep the context tight. And that goes to our cloud servers and our company brain.

### 20:53

> And, you know, to go into a little bit more detail, if I have one message, you know, I'll put a message into Slack

### 21:03

> and we have a dispatcher that checks Slack every 10 seconds. And we have a pool of workers. So we have like, you know, X amount of cloud workers,

### 21:13

> each all replicated environments of our agents. And once it finds a free slot, it assigns it. That free slot will assign the worker the task

### 21:25

> and then it executes from there. So why is this important? And why did we put it on the cloud? It's always on, you know, the agents can work overnight.

### 21:34

> We don't have to worry about our laptops falling asleep and it's multiplayer. So there's multiple inputs for feedback. We have a set of redundant workers that can take on a task.

### 21:46

> So our workloads can scale up to like hundreds of agents if we need it to. Every agent and department has its own setup script.

### 21:58

> That's in a Git repo. So every worker is identical. And yeah, we do a Git work tree per task

### 22:06

> so we can work in parallel. So this allows us to do, you know, this allows us founders to like really expand

### 22:15

> the breadth of tasks that we're doing with our ADHD brains and just like have like, okay, let's do this. Now what about that? Now what about that? And then like the cloud workers just take on all the tasks

### 22:25

> for us, like a swarm of them. And, you know, there's obviously a lot of options in terms of cloud, like which cloud providers do you use?

### 22:34

![22:34](frames/t_046.jpg)

> Well, we use a combination of like Render and AWS. Like Render is an easy to set up one.

### 22:44

![22:44](frames/t_046.jpg)

> But if you want more control, you can set up your own like AWS cloud servers as well. Cool. What else should we cover? What do we got here?

### 22:53

![22:53](frames/t_046.jpg)

> Costs right now are, you know, to give an example. So we're using Frontier models. So we're using, you know, GPT Astra.

### 23:02

> We're using Neon and Argon. And we're using, you know, Opus 5.5 and Fable. Some combination of all Frontier models.

### 23:10

> And it costs us about $1,700 a day to run this set of virtual departments. You know, and that's about like three

### 23:19

> entry-level full-time employees fully loaded, right? If you include like healthcare, time off and the rest. But you know, by our estimate, that's about the equivalent

### 23:27

> of like 60 full-time, almost 60 full-time employees that we're running for about $1,700 a day. And so like incredible leverage. Yeah.

### 23:36

> I mean, I think that's the other part of it is like, it all comes down to like, what's the return on investment? You know, and that's the way to think about this.

### 23:45

> Like, you know, I wouldn't recommend to people to spend $1,700 a day on an agent department when they're making $17 a day in revenue.

### 23:56

> But as you scale, you know, you're scaling. Well, you're doing, you know, especially if you're not going to do a thousand ads a day initially.

### 24:05

> You're not going to do a thousand customer support requests a day initially, right? So that's the beauty of this model, is it scales as requests come in.

### 24:14

> Yeah, like this is like, you know, for a company that's doing like north of $80 million run rate.

### 24:22

> Yeah. And that's because we have to use the API, right? But like, you know, you could get by, especially in the beginning when you're just starting

### 24:30

![24:30](frames/t_050.jpg)

> with like your ultra subscription. Yeah, yeah. And could you talk more about like what your app is

### 24:40

![24:40](frames/t_050.jpg)

> and maybe just some opportunities that you see? Like obviously, you know, you don't have time to do everything.

### 24:51

![24:51](frames/t_050.jpg)

> But if you can spin up a fleet of AI agents, like what opportunities do you think people could do? Yeah, so I think like one of the key takeaways

### 25:02

> that I think is important for people to understand is that, you know, these tools are just an amplifier for you.

### 25:11

> AI is really good at like micro optimization and execution and hill climbing. But they still need sort of a source of creative entropy.

### 25:20

> And that comes from like your taste and judgment and deep domain expertise. And I think that's a good segue into, you know,

### 25:29

> like my background. My previous company was a mobile games company. And our top grossing games were games for women.

### 25:39

> So like, you know, our best game was 70% women. And so I've been building games for women for over 13 years.

### 25:48

> And I, you know, my insight there or my into that niche is that it's not really a niche. It's probably the largest underserved consumer market

### 25:58

> out there. And I think a lot of people like, you know, are rightfully skeptical of like, you know, this product when they see it on the surface.

### 26:08

> Because like they think they look at it and they go, oh, this is AI porn. Or like, you know, this is like, this is something for gooners. And it doesn't help that the first generation

### 26:17

> of these products actually were explicitly not safe work products, you know, and they all that taken down from the app store.

### 26:26

> But there's a whole new generation of products where like, you know, people are building these apps, which are basically narrative games for women

### 26:34

> that are completely safe work and that they're tapping into like a huge market. And so what is a narrative game for women? So a narrative game for women is a game like, you know,

### 26:44

> like to give you a couple of examples of hits in the app store is like episodes or choices or even love and deep space, which is like behemoth of an app right now.

### 26:53

> But how it works is like there's typically a male protagonist or a character that you're involved in a story with. So say like the European heir that was banished

### 27:02

> from his family for falling in love with the commoner. A lot of them are like romance coded or book talk coded or what ad coded, but they're typically like,

### 27:11

> choose your own adventure. Like, oh, like here are your three choices. Like, what do you do next? And this is like very, very popular.

### 27:21

> And then so when AI first started becoming popular, I thought, okay, like, how could this apply to this type of game? So those like branching storylines in narrative games,

### 27:32

> they typically required like huge, huge teams of writers. So an example would be some of the top games in this category would have like a team

### 27:40

> of between 300 to 1000 writers working full time to generate content. It was clear like when this first came out that I was like, okay, we could build these branching storylines with AI

### 27:50

> without like a massive team of writers and huge like costs. But then when you think about it some more, it's like, well, it doesn't even have to be

### 27:59

> like a branching storyline. They could be freeform back and forth conversation because it's so flexible and because it's basically infinite content. And so Hey is basically like,

### 28:12

> it presents as like a Tinder like swipe app where you're swiping left or right to chat with different fictional characters. And then as you chat with them,

### 28:22

> they reveal more secrets and lore and part of their storyline to you. And yeah, it's very fanfic, very Wattpad coded.

### 28:33

> So the demographic is like women 24 and above, but our number one ICP is like, we call it the caretaker.

### 28:42

> It's the mom who like probably like in her early thirties who's just put the kids to bed and she has half an hour free time. And instead of watching Netflix,

### 28:52

> she'll like chat with her characters on this. And yeah, and then I guess there was some skepticism

### 29:00

> over the run rate. So I, you know, sensor tower is like the de facto way to verify this.

### 29:08

> It's like the only mobile intelligence platform that's accurate. And so this is worldwide revenue over the last 30 days. So it's lagging and it's net revenue.

### 29:18

> So it counts revenue after Apple's 30% cut. And so if you look over the last 30 days, right now it's early December that lines up

### 29:26

> to about 70 million gross run rate, which is basically sort of like the numbers that we're talking about.

### 29:34

> Okay, so that's a long winded way of like, okay, what can people build today? I think like if you have, again, like, you know, this is not, these tools are not a panacea, you know,

### 29:45

> you can't just go and be like, make me a million dollars, make no mistakes and expect it to work, right? Not yet at least, right? You still need to have like deep domain knowledge

### 29:56

> or some insight or something that, you know, that entrepreneurial magic. You have to have some strong opinionated belief

### 30:06

> of where you think you can win. And it will just amplify your capabilities. And I think, I think like that's like the key thing

### 30:14

> right now. So, you know, you asked like, where can I apply this? I'll be like, well, what are you really good at? What are you really good at that sets you apart from other entrepreneurs?

### 30:24

> And just throw it at that. Yeah, I would say, you know, when I hear, when I was listening to your story, two insights I had. One is you built something that you, you know,

### 30:37

> you deeply understood, even though you're not a female, you deeply understood that audience because you've worked so closely in that audience.

### 30:46

> You understand their pain points and stuff like that. You've been building digital products and with digital products through analytics, you can really just see like, oh, hey,

### 30:55

> if I turn this button from red to green, it increases conversion rate 20%. And you sort of like clock that in your own internal memory, right?

### 31:04

> So you over so many years have built this digital knowledge of how to create products

### 31:12

> that your ICP would love. So for people listening, the question is like, what is that audience for you? And you used a really good word, which is underserved.

### 31:23

> Like you ideally want to build something for an underserved audience. For example, on the podcast before I've shared that I think older adults are a criminally underserved

### 31:33

> audience with respect to digital products. A lot of people build things for Gen Z, a lot of people build things for Gen Alpha,

### 31:41

> but with respect to older adults, they, you know, people just, for whatever reason, don't build, don't build as many product for them.

### 31:51

> And in fact, you can actually, when you, this is just like a quick side tangent, when you build, because I hope someone listens to this

### 31:59

> and it's like, I'm going to go build agent departments for older adults and a mobile product for older adults. When you speak to older adults, they actually don't want products with, you know,

### 32:08

> positioning around gray hair and I'm old, and it's like my last leg. They feel young and they actually, you know,

### 32:17

> they don't, they want products for them, but they don't want it to be like, oh, this is just a bunch of old people. So that was number one. And number two, AI unlocked a new type of product

### 32:31

> that didn't exist before. You were not able to create hay five years ago at the quality of the product that it is today

### 32:40

> for a lot of different reasons. So I think that's something that people need to think about when they're building their startup idea

### 32:48

> is what has AI unlocked that was not possible 12 months ago?

### 32:56

> And, you know, those, it's funny because like it's just really those two things, like underserved audience that you understand intimately,

### 33:06

> what has AI unlocked? Go build a AI agent department to go and serve them, build a product that people love. And then I guess the last thing,

### 33:15

> which we haven't covered, is distribution. And maybe we can end on that.

### 33:23

> How did you all think about, you know, distribution? I know that you had a department on that, but, you know, a lot of people talk about startup ideas.

### 33:33

> A lot of people talk about products. I'm one of those people. One of the most important things is actually getting people to that product. How did you do it?

### 33:42

> And what sort of takeaways do you have for people? Yeah, so like I came from Mobile Games,

### 33:50

> which is one of the bloodiest red oceans when it comes to distribution.

### 33:58

> And so like everything that we do is basically performance UA. You know, we do pay that.

### 34:08

> And, you know, if you take a look at our departments, like a large portion of our departments is dedicated to distribution.

### 34:16

> This one, you know, again, is basically just from our background in mobile gaming, right? We just run a lot of ads

### 34:24

> and we know how to evaluate the performance of those ads with respect to return on ad spent. And then, you know, and then frankly,

### 34:35

> because this was a new product, maybe a novel product for the audience that we were targeting, the ROAS was really good. And so we could just crank up the ad spent.

### 34:43

> I think like one thing that's really interesting is the agents or the models know enough about distribution

### 34:54

> to kind of get you started, right? But like you still have to, you know, and so it can set up all the structure. It can manage campaigns for you.

### 35:02

> But, you know, at the end of the day, like you still have to be able to provide creative insight in terms of what kind of ads will speak to your audience.

### 35:11

> And so like, you know, to give you an example is, you know, in mobile gaming, a top grossing studio will test, will create and test upwards

### 35:21

> of three to 5,000 video ad creatives a month.

### 35:26

> And so the point I'm trying to make is like, you still need to have like an eye for how to do distribution and how to make good creatives and good ads.

### 35:37

> But then, you know, when you're scaling, if you're trying to test and create like three to 5,000 creatives a month, like months, like, you know,

### 35:46

> those top grossing studios have like whole buildings of people who are just making ads all day. And so this is where like a small studio can play on the level of a top grossing studio.

### 35:56

> You know, for reference, with three people, you know, we are launching about 3,000 creatives a month. And that is something that we could not analyze,

### 36:06

> evaluate, test, or even create, you know, unless, you know, you were like a 500 person studio before. I'm not sure if that answers your question.

### 36:15

> It does, it does. I would just say the only thing I'd add to that is even if you're not as good as you, for example, like if someone listening to this is like,

### 36:23

> well, this dude is like insanely good at marketing, therefore he was able to look at ads and be like, this is good and this is bad.

### 36:34

> How am I, the listener, going to be able to do that? And my answer to that person is, well, one thing you could do is point your agent

### 36:44

> at episodes of the podcast, episodes of podcasts that I've done, other people have done, content, books around these sorts of topics,

### 36:54

> the best mobile game marketers, the best e-com marketers, old school books on like, like David Ogilvy,

### 37:05

> tenants of marketing. There's some fundamentals of marketing that just does not change. And that's something you can do.

### 37:13

> And the second thing you can do is building loops around finding ads in other niches

### 37:27

> or your own niche and having, you know, basically creating a loop where you're creating an ad

### 37:36

> in that similar style and rating that based on some eval and saying if it's bad and sort of like productizing

### 37:50

> the CMO in that loop is something that you can do to get started. Yeah, here's what I would do if like a friend took me out

### 37:58

> for coffee and was like, Kenshi, like, how should I start with distribution? I would say exactly what you mentioned. A lot of people, they run their ads on Meta.

### 38:07

> And Meta has something called the Meta ad library where you can search up different categories, different niches down to specific products and see some subset of ads that they're running.

### 38:17

> And I would say, find your niche and your top competitors and go look up all their ads and find other categories

### 38:26

> that you think are similar and look up their ads and then feed those ads to your agent and be like, why do these ads work? And how can I create them?

### 38:35

> And exactly like you said, have like maybe like a panel of judges that are supposed to represent your ICP. So I think understanding your core ICP

### 38:44

> is also really important and have those judges model the mind of your core ICP and like rate all the ads and then use that as like, you know,

### 38:54

> you kind of like mix them all in a cauldron and be like, okay, now create better ads. And then those ads, those first versions of ads will suck but you can test them and give feedback

### 39:03

> and they'll eventually get better. But yeah, just look at like your competitors or adjacent categories, meta ad libraries and that'll be like more than enough inspiration

### 39:13

> to get started. Kenchi, I appreciate you. This has been, this is getting my wheels turning. Thanks for coming on here, sharing the sauce.

### 39:22

> Is there anything you wanna leave people with? I hope like, I hope people just like realize like how simple this can all be, you know? It's point your cloud at something

### 39:32

> and add the self-improvement loop and you know, it'll amplify whatever you do. Appreciate you Kenchi, I'll include links where you can follow Kenchi in the description.

### 39:42

> It's where I found him, fellow Canadian, love to see it. Hope you come back on again. Hope this was helpful for folks

### 39:51

> and I'll see you next time. Thanks, Greg.

---
_Generated by `/watch-video` skill — frames + faster-whisper transcript._