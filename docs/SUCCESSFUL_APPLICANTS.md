# Public Codex for Open Source acceptance signals

Research date: 2026-12-10.

This is a record of **publicly visible** acceptance signals, not a sample of all recipients. OpenAI does not publish a recipient list. Generic "how to apply" articles are excluded. "Confirmed" means the person said they were accepted or OpenAI's own account named them.

## What I found

I found **19 public signals**, including six named by OpenAI's own account. I did **not** find 20 independently verifiable individual acceptance reports. The twentieth signal is not invented here. Many recipients are private, and the program has issued thousands of grants.

| # | Person / project | Public evidence | What was visible at acceptance | Confidence |
|---:|---|---|---|---|
| 1 | `@athasdev` / Athas | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | Public repo `athasdev/athas`, created 2025-06-21, 3,319 stars at scan; a Rust/GPUI code editor | Confirmed, named by OpenAI |
| 2 | `@LLMJunky` / project not identified | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | First-person "Wow, this was unexpected"; project not public in the post | Confirmed, project unknown |
| 3 | `@evalstate` / Shaun Smith | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | First-person accepted; his public repos at scan had 0 stars; project not identified | Confirmed, project unknown |
| 4 | `@minpeter` / Woonggi Min | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | First-person "OpenAI gave me 6 months"; public repo `minpeter/agent-android` had 62 stars | Confirmed, project unknown |
| 5 | `@YinsenW_` / Cherry Studio | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | `CherryHQ/cherry-studio`, created 2024-05-24, 54,322 stars at scan | Confirmed, named by OpenAI |
| 6 | `@DrDatta_AIIMS` / CRASHLab | [OpenAI thread](https://x.com/OpenAIDevs/status/2034315278964998407) | Lab-wide Codex access through ChatGPT Pro; not an individual repo acceptance | Confirmed, organizational |
| 7 | Byron Finn / `byf`, `dev-skills` | [First-person blog](https://byronfinn.github.io/en/codex-for-open-source/) | `byf` created 2026-05-26, 3 stars; `dev-skills` created 2026-06-07, 4 stars; also cited PRs to `context-mode` | Confirmed, first-person |
| 8 | `MyPrototypeWhat` / Cherry Studio | [OpenAI community post](https://community.openai.com/t/codex-for-open-source-2026/1376418) | Core developer, ~200 commits; accepted and granted six months | Confirmed, first-person |
| 9 | `@ydah_` / Yudai Takada | [First-person X post](https://x.com/ydah_/status/2035181257274138683) | "I have been accepted for Codex for..." | Confirmed, project unknown |
| 10 | `@boshen_c` / Boshen | [First-person X post](https://x.com/boshen_c/status/2108752371123953759) | Early recipient before public launch; public `oxc-project/oxc` had 23,892 stars | Confirmed, first-person |
| 11 | `@johannesjo` / Super Productivity | [OpenAI community post](https://community.openai.com/t/codex-for-oss-activation-link-rejects-accepted-maintainers-who-already-subscribe/1393080) | "I maintain Super Productivity. I was accepted ... on 7 August"; repo had 24,516 stars | Confirmed, first-person |
| 12 | `ddddmz` / project unknown | [OpenAI community post](https://community.openai.com/t/codex-for-oss-activation-link-rejects-accepted-maintainers-who-already-subscribe/1393080) | Accepted Aug 18; quoted the acceptance email; project not stated | Confirmed, project unknown |
| 13 | `awb` / project unknown | [Hacker News](https://news.ycombinator.com/item?id=49968434) | Accepted Aug 10 with the "You can just build things" email | Confirmed, project unknown |
| 14 | Uncore / project unknown | [Medium](https://medium.com/@uncor3/how-to-get-6-months-of-chatgpt-pro-for-free-c65adce72271) | "I applied and received my acceptance email about two months later" | Confirmed, project unknown |
| 15 | Reddit OP / project unknown | [r/codex](https://www.reddit.com/r/codex/comments/1y3kf3d/got_accepted_into_codex_for_open_source_6_months) | "I applied ... in September and just got accepted" | Confirmed, project unknown |
| 16 | Reddit OP / project unknown | [r/codex](https://www.reddit.com/r/codex/comments/1wn1bfp/got_accepted_into_the_codex_oss_program_6_months) | "just barely clearing the..." bar; project not stated in the snippet | Confirmed, project unknown |
| 17 | `SomeOrdinaryKangaroo` / multiple projects | [Reddit comment](https://www.reddit.com/r/codex/comments/1udnd8s/openai_just_gave_me_6_months_of_chatgpt_pro_for) | "I was also accepted by Codex for OSS"; says multiple large projects | Confirmed, project unknown |
| 18 | YouTube narrator / "awesome AFS" | [Video transcript](https://www.youtube.com/watch?v=_Rds5t7OQUE) | "I got accepted into the codex for opensource program"; names an "awesome AFS" repository | Confirmed, project not independently checked |
| 19 | Discourse maintainers (group) | [OpenAI community post](https://community.openai.com/t/codex-for-open-source-2026/1376418) | "A few of us at Discourse were accepted" | Confirmed group, individuals unnamed |

## Leads that did not confirm acceptance

- `postmelee/hyper-waterfall` is a public project page. I found no public statement that its maintainer was accepted.
- `shanraisshan/codex-cli-best-practice` is a public project page. I found no public statement that its maintainer was accepted.
- `Kappaemme` posted that they **applied**, not that they were accepted.
- `jpschroeder` posted that Claude accepted them but Codex had not responded.

## What the evidence supports

1. **There is no published star threshold.** Confirmed recipients include a 3-star project, a 4-star project, and a maintainer whose public repos showed 0 stars at scan. Large projects (24k–54k stars) are also present.
2. **Small, focused projects can qualify.** Byron Finn's public account lists two small projects plus upstream PRs. `dev-skills` has no runtime; the skill documents are the product.
3. **Reuse is common.** Many accepted projects are integrations, skills, or workflows around Codex rather than new model infrastructure. `dev-skills` is documentation; Hyper-Waterfall (not confirmed as an acceptance) is a workflow around existing agents; this project is a thin GitLab adapter around Codex CLI.
4. **Adoption still matters.** The public cases include very large projects and maintainers with long contribution histories. A zero-star project is not automatically accepted.
5. **Acceptance reasons are not public.** I cannot infer why OpenAI accepted any individual. The table records what was visible, not a causal model.

## Implication for this application

The project is a legitimate, narrow maintainer tool with a release, tests, docs, and a documented CI-local use case. It has **zero independent adoption**. The application should say that plainly and rely on the ecosystem-importance exception, not on invented traction.
