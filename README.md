# Tzu-Yang Tseng (Alan)

**AI Product Builder**  
Interested in AI Product Manager, Technical Product Manager and Product Manager roles.

I helped a service business launch a LINE booking system. I’m also building Haven, a relationship app where both partners decide what an AI may share. I graduated in economics from National Cheng Kung University. I use interviews and AI-assisted development to turn product decisions into acceptance tests.

## Four product decisions

1. **[LINE booking and maintenance](https://tzuyangtseng.vercel.app/en/#line-booking) · [預約與維保](https://tzuyangtseng.vercel.app/zh/#line-booking) · Paid client project, live**  
   If the service history fails to load, customers still need to see their booking. I helped define the first release, checked five LINE menu routes in staging and supported the launch.
2. **[Haven](https://somber-tamarillo-df3.notion.site/Haven-AI-native-Product-Portfolio-3d8ad9856018811b96ffe8e33a7d48ef) · Founder, in development**  
   What if one partner edits a response on another device? I defined acceptance criteria for the exact text and recipient. A change requires fresh consent. Either partner can stop the shared AI reading. I also designed tests for subscriber access when new purchases are paused.
3. **[The last four emails](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/en/) · [最後四封信](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/review/) · AI evaluation simulation**  
   A filter has already missed four invitations. Reviewers can read 100 of 104 alerts. If the limit is five misses, how many invitations can the last four alerts contain? Try the ranking exercise before revealing the answer.
4. **[One click. Why two books?](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/parcels/en/) · [只按一次，為什麼來了兩本書？](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/parcels/) · Python simulation**  
   An order times out. Compare a lookup, a retry with the same ID and a retry with a new ID. The [Python implementation](./labs/parcels/orders.py) and [test guide](./labs/parcels/) show when a second order appears. [繁體中文說明](./labs/parcels/README.zh-Hant.md)

[All selected work](https://tzuyangtseng.vercel.app/en/#work) · [精選作品](https://tzuyangtseng.vercel.app/zh/#work) · [LinkedIn](https://www.linkedin.com/in/tzu-yang-tseng-947052212/)

## More interactive work

- **Interactive films · 3 min 11 sec** — [Six decisions in AI and product design](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/films/en/) · [六部短片，六個選擇](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/films/). Pause before the answer, then try the exercise.
- **Writing / knowledge work:** [Insightful Reading](https://tzuyangtseng.vercel.app/reading/en/) · [Interactive collection](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/read/en/) / [互動選集](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/read/) · [Two seats, one waitlist](./labs/two-seats/) ([繁體中文](./labs/two-seats/README.zh-Hant.md))
- **AI evaluation lab:** [Eleven alerts, one invitation](./labs/inbox/) ([繁體中文](./labs/inbox/README.zh-Hant.md)) · [Interactive inbox](https://insightful-reading-jam.alan-tseng-0113.chatgpt.site/inbox/en/)
- **Product decision exercise:** [Would you ship either model?](./labs/inbox/release.md) · [兩個模型，該上線哪一個？](./labs/inbox/release.zh-Hant.md)

## Selected implementation evidence

I use these projects to explore how API, storage and messaging decisions affect product behavior. [Browse the technical project map](./PROJECTS.md).

| Project | Signal | Useful for evaluating |
| --- | --- | --- |
| [`Alan-Zeng-Git-Hub`](https://github.com/Alan011337/Alan-Zeng-Git-Hub) | navigation · evidence boundaries | product vs. implementation vs. learning provenance |
| [`chirpy`](https://github.com/Alan011337/chirpy) | Go API · PostgreSQL · auth · webhooks | backend/API constraints, persistence, request flows |
| [`build_an_ai_agent`](https://github.com/Alan011337/build_an_ai_agent) | Python · function calling · tool dispatch | agent loops, tool schemas, bounded execution |
| [`Build_a_Blog_Aggregator_in_Go`](https://github.com/Alan011337/Build_a_Blog_Aggregator_in_Go) | Go · PostgreSQL · RSS ingestion | persistence, state, recurring ingestion |
| [`Build_a_Static_Site_Generator`](https://github.com/Alan011337/Build_a_Static_Site_Generator) | Python · transformation pipeline · tests | source-of-truth, derived artifacts, repeatable builds, failure localization |

Supporting systems evidence:
- [`learn-pub-sub-starter`](https://github.com/Alan011337/learn-pub-sub-starter) — Go + RabbitMQ; useful for asynchronous messaging, routing, delivery-risk and idempotency discussion.
- [`learn-file-storage-s3-golang-starter`](https://github.com/Alan011337/learn-file-storage-s3-golang-starter) — Go + S3 + CloudFront; useful for storage, media lifecycle, permissions, caching and delivery discussion.

Both are course forks. The repositories above document my implementation practice.

## Technical foundations

Python · SQL · Git · Linux · Go · HTTP · PostgreSQL · backend fundamentals · Docker · RabbitMQ · S3 / CloudFront · RAG · AI Agents · MCP · LangChain / LangGraph

The goal is technical legibility: understand constraints, interfaces, data flow, failure modes, and trade-offs well enough to make better product decisions and collaborate precisely with engineering and AI systems.

## Product & problem-solving evidence

Beyond software learning, my work includes:

- digitizing operations for a ~250-person university course, saving ~6–8 hours per grading cycle;
- leading a 10+ person basketball team to 3 tournament awards while building role, feedback, and training systems;
- facilitating 6 cohorts / ~36 career-exploration sessions;
- running a small sales experiment that sold ~40 secondhand books in ~3 hours for ~NT$8,000 revenue.

## How I work

**Discover → Decide → Build → Improve**

1. Clarify the user problem and constraints.
2. Scope the smallest useful solution and prioritize.
3. Translate product intent into flows, requirements, Acceptance Criteria, and Test Cases.
4. Use AI-assisted development to shorten the distance from idea to testable software.
5. Review evidence, feedback, failures, and trade-offs to decide the next iteration.

## Where I fit in a team

I work with product and engineering teams to turn user needs into testable requirements.

I can contribute by:

- turning fuzzy problems into scoped product decisions and executable requirements;
- making ownership, Acceptance Criteria, Test Cases, edge cases, and release risks explicit;
- discussing APIs, persistence, authentication, agents, messaging, storage, and failure modes precisely enough to improve product-engineering decisions;
- using AI-assisted development to create or inspect testable implementation artifacts quickly;
- translating implementation constraints back into product trade-offs, QA priorities, and user-facing risk.

## Learning

- Non-credit coursework on Coursera — IBM, *Machine Learning with Python* (Dec 2026) · University of Colorado Boulder, *Network Systems: Principles in Practice Specialization* (Nov 2026).
- Harvard CS50x, CS50P
- freeCodeCamp Python Developer & Relational Database Developer Certifications
- IBM RAG and Agentic AI series: RAG, vector databases, AI Agents, MCP, LangChain, LangGraph, CrewAI, AutoGen, BeeAI, multimodal generative AI
- Boot.dev coursework/projects across Python, Go, HTTP, SQL, Git, Linux, Docker, C memory management, AI Agent, backend development, RabbitMQ Pub/Sub, and S3 / CloudFront
- University of Colorado Boulder: Essential Linear Algebra for Data Science; Algorithms for Searching, Sorting, and Indexing

## Contact

- **LinkedIn:** https://www.linkedin.com/in/tzu-yang-tseng-947052212/
- **Email:** alanzeng705@gmail.com
- **Writing:** https://tzuyangtseng.vercel.app/reading/zh/
