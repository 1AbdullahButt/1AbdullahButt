<p align="center">
  <img src="assets/header.svg" width="100%" alt="Hi, I'm Abdullah. I find bugs in AI tools that companies rely on, and fix them. Open to remote AI Product Engineer roles.">
</p>

<p align="center">
  <a href="https://abdullahbutt.vercel.app"><img src="https://img.shields.io/badge/Website-abdullahbutt.vercel.app-0969da?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://www.linkedin.com/in/mabdullahbutt/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://www.upwork.com/freelancers/~012d3c980359c6c47d"><img src="https://img.shields.io/badge/Upwork-Hire_me-14A800?style=for-the-badge&logo=upwork&logoColor=white" alt="Upwork"></a>
  <a href="https://github.com/search?q=author%3A1AbdullahButt+is%3Apr+is%3Amerged+-user%3A1AbdullahButt&type=pullrequests"><img src="https://img.shields.io/badge/Merged_fixes-See_all-8250df?style=for-the-badge&logo=github&logoColor=white" alt="All my merged fixes"></a>
</p>

<p align="center"><b>Follow me here</b> to see what I fix next</p>

### In plain English

- **Companies like Microsoft, Google and NVIDIA publish the code behind their AI tools** so that anyone can improve it. I find bugs in that code and fix them. When the company accepts a fix, everyone who uses the tool gets it.
- **I also build AI products myself:** apps you can talk to, an assistant that answers WhatsApp messages, and a tool that reads invoices.
- **I come from fintech operations**, so I build for real business problems. Before this I made integrations that saved staff hours every workday.

<p align="center"><img src="assets/stats.svg" width="100%" alt="92 fixes merged upstream, 63 open-source projects, 250+ code reviews given, 13 merged at Microsoft"></p>

<p align="center"><img src="assets/activity.svg" width="100%" alt="My GitHub contributions per day over the last 12 weeks"></p>

### How a fix gets made

<p align="center"><img src="assets/how.svg" width="100%" alt="1 Spot a bug in a popular AI tool. 2 Prove it with a test that fails. 3 Fix it and watch the test pass. 4 The maintainers merge it, so every user gets the fix."></p>

<details>
<summary><b>For engineers: what goes into each fix</b></summary>

<br>

- **Reproduced first**, usually in a clean Docker container pinned to the project's own versions.
- **A regression test that fails on the original code** and passes with the fix. Every merged PR has one.
- **Small diffs that follow the house rules**, such as changesets, changelog fragments, conventional commits, DCO sign-off or a CLA. All commits are signed.
- **Reviews lead with the verdict** and say what I ran. They give `file:line` suggestions I've checked against the code. I've reviewed in google/adk-python, langchain, haystack, microsoft/agent-framework and voice AI projects such as pipecat, livekit/agents and speechbrain.

</details>

---

### Recent fixes upstream

| Project | What was wrong, in plain words |
|---|---|
| [pipecat-ai/pipecat#6999](https://github.com/pipecat-ai/pipecat/pull/6999) | A voice-agent framework ran a filter on messages it was supposed to pass straight through |
| [collabora/WhisperLive#576](https://github.com/collabora/WhisperLive/pull/576) | Live captions kept showing an old, half-finished sentence after it was complete |
| [NVIDIA/ccluster#306](https://github.com/NVIDIA/ccluster/pull/306) | Saving cluster login details silently dropped a TLS security setting |
| [google/adk-go#2342](https://github.com/google/adk-go/pull/2342) | Logs could cut a character in half and print garbled text |
| [grafana/grafana#136705](https://github.com/grafana/grafana/pull/136705) | Dashboard filters stopped working after a page reload |
| [a2aproject/a2a-python#1460](https://github.com/a2aproject/a2a-python/pull/1460) | When an agent produced no output, a streaming request now fails with a clear error |
| [tauri-apps/tauri#16521](https://github.com/tauri-apps/tauri/pull/16521) | The upgrade command rejected a valid project setting inherited from the workspace |
| [shaka-project/shaka-player#10937](https://github.com/shaka-project/shaka-player/pull/10937) | Encrypted live video stopped playing once the stream ran long enough |

Also: 7 merged in [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer/pulls?q=is%3Apr+author%3A1AbdullahButt+is%3Amerged), 6 in [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt/pulls?q=is%3Apr+author%3A1AbdullahButt+is%3Amerged), and [more](https://github.com/search?q=author%3A1AbdullahButt+is%3Apr+is%3Amerged+-user%3A1AbdullahButt&type=pullrequests).

<details>
<summary><b>Latest merged fixes</b> (updated daily)</summary>

<!-- latest-merged:start -->
| Merged | Project | Fix |
|---|---|---|
| 2026-12-04 | [confident-ai/deepeval#3748](https://github.com/confident-ai/deepeval/pull/3748) | fix(classifiers): detect "no X" absence labels for classifier names ending in "ss" |
| 2026-12-04 | [comet-ml/opik#9758](https://github.com/comet-ml/opik/pull/9758) | [issue-9757] [SDK] fix: keep booleans and numbers distinct in scan select() equality |
| 2026-12-04 | [deepset-ai/haystack#13752](https://github.com/deepset-ai/haystack/pull/13752) | fix: keep statements that share a line in one PythonCodeSplitter chunk |
| 2026-12-04 | [katspaugh/wavesurfer.js#4459](https://github.com/katspaugh/wavesurfer.js/pull/4459) | fix(Renderer): keep an explicit barGap of 0 |
| 2026-12-04 | [webpro-nl/knip#2506](https://github.com/webpro-nl/knip/pull/2506) | Ignore `//` line comments in the Less and Stylus compilers |
| 2026-12-03 | [awslabs/elasticache-integration-client#289](https://github.com/awslabs/elasticache-integration-client/pull/289) | fix(python): reject a bulk string whose CRLF terminator is missing |
| 2026-12-03 | [OHF-Voice/piper1-gpl#387](https://github.com/OHF-Voice/piper1-gpl/pull/387) | Keep phoneme alignments when a phoneme is missing from the id map |
| 2026-12-03 | [Arize-ai/openinference#4479](https://github.com/Arize-ai/openinference/pull/4479) | fix(litellm): handle image_url given as a plain string |
| 2026-12-01 | [googleapis/mcp-toolbox#4575](https://github.com/googleapis/mcp-toolbox/pull/4575) | fix(server): don't close stdio read channels while the reader can still send |
| 2026-11-30 | [idiap/coqui-ai-TTS#610](https://github.com/idiap/coqui-ai-TTS/pull/610) | fix(text): read one-digit currency fractions as tens of cents |
<!-- latest-merged:end -->

</details>

---

### What I've built

| Project | What it does, for anyone | Under the hood |
|---|---|---|
| **[WhatsApp, AWS and n8n agents](https://github.com/1AbdullahButt/whatsapp-aws-n8n-agents)** (demo) | Tenants report a repair by WhatsApp text or voice note and get a ticket back. A second agent reads supplier invoices and flags duplicates | FastAPI · AWS Lambda, SQS with dead-letter queues, DynamoDB, S3 · n8n · 99 of 108 invoice fields extracted correctly |
| **[Stoke](https://github.com/1AbdullahButt/stoke-showcase)** | Say what you ate in one sentence, and it logs each item with its calories and protein | Expo · Supabase · Groq Whisper speech-to-text |
| **[Fathom AI](https://github.com/1AbdullahButt/fathom-ai)** ([live demo](https://fathom-ai-tau.vercel.app)) | Meeting notes where every point links back to the exact words someone said, so you can check it | Next.js · Supabase · AssemblyAI · Groq · no bot joins the call |
| **[LendLoop](https://github.com/1AbdullahButt/lendloop)** ([live demo](https://lendloop-demo.vercel.app)) | Neighbours lend each other tools without exposing their personal details | Next.js · Clerk roles · Convex · signed, retried n8n webhooks |
| **[SureSend](https://github.com/1AbdullahButt/suresend)** ([live demo](https://suresend-demo.vercel.app)) | Stops a support reply that contradicts the latest docs, and suggests a correct one before the customer sees it | Next.js · TypeScript |
| **[MeowPay](https://github.com/1AbdullahButt/meowpay)** | A pretend bank for cats, where money is never lost halfway through a transfer | FastAPI · SQLite atomic transfers · passes all 25 black-box grader checks |
| **[AI Voice Orders](https://github.com/1AbdullahButt/AI-Voice-Order-Management)** | Phones customers, listens to their answer and updates their order | Flask · Twilio · Whisper · GPT-4o |

---

### Tech I work with

<table align="center">
<tr>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/python/python-original.svg" width="40" height="40" alt="Python"/><br/>Python</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/typescript/typescript-original.svg" width="40" height="40" alt="TypeScript"/><br/>TypeScript</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/go/go-original-wordmark.svg" width="40" height="40" alt="Go"/><br/>Go</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/react/react-original.svg" width="40" height="40" alt="React / Expo"/><br/>React / Expo</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/fastapi/fastapi-original.svg" width="40" height="40" alt="FastAPI"/><br/>FastAPI</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/nodejs/nodejs-original.svg" width="40" height="40" alt="Node.js"/><br/>Node.js</td>
</tr>
<tr>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/postgresql/postgresql-original.svg" width="40" height="40" alt="Postgres"/><br/>Postgres</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/supabase/supabase-original.svg" width="40" height="40" alt="Supabase"/><br/>Supabase</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/amazonwebservices/amazonwebservices-original-wordmark.svg" width="40" height="40" alt="AWS"/><br/>AWS</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/docker/docker-original.svg" width="40" height="40" alt="Docker"/><br/>Docker</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/githubactions/githubactions-original.svg" width="40" height="40" alt="Actions"/><br/>Actions</td>
<td align="center" width="96"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/playwright/playwright-original.svg" width="40" height="40" alt="Playwright"/><br/>Playwright</td>
</tr>
</table>

<p align="center">Plus OpenAI, Groq, Whisper, n8n, Twilio, Next.js and Claude Code</p>
