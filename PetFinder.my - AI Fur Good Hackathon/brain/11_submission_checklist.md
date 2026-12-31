# 11 — Submission checklist (Phase 7)

Agent-complete package (this repo at v0.7.0): brain docs, Phase 1–3 reports/code,
static demo in `app/`, standalone Kaggle notebook, writeup draft + video script.
**Remaining steps below require the entrant's logged-in accounts — agent cannot and did not fake them.**

## Entrant-only steps (in order)

1. **Logged-in verification (Kaggle):** confirm Entry & Team Merger Deadline (21 Feb 2027 on organiser page; check Timeline tab), Writeup editor limits/track selector, GPU quota. Tick items in `08_...` checklist.
2. **Deploy demo:** publish `app/` to a static host free tier (instructions `app/README.md`); confirm $0 design assumption still holds; test URL incognito + mobile; keep alive through judging (~30 Apr 2027).
3. **Record video:** follow `reports/video_script.md` (≤3:00, fresh input + edge case); upload to YouTube; verify link plays logged-out.
4. **Verify assumptions before quoting:** AdoptionSpeed class day-meanings (original competition dictionary — not in bundle), hosting limits, local payment pricing. Adjust `src/economics.py` inputs if needed and re-run `python src/run_phase2.py`.
5. **Finalise notebook:** upload `notebooks/kaggle_submission.ipynb` as a Kaggle notebook, run Save & Run All on Kaggle (GPU not required; CPU fine), paste live demo URL into cell 1, re-save version.
6. **Create Writeup:** New Writeup on competition page → paste text between BEGIN/END in `reports/writeup_draft.md` (replace 3 TODO URLs; re-count ≤1,500 words) → Media Gallery (cover image, screenshots from live demo, YouTube link) → Project Files (attach public notebook) → Project Link (demo URL + this GitHub repo).
7. **Pre-submit test:** open demo + notebook + video links incognito; confirm no secrets in writeup/notebook (attached items go public after deadline); confirm demo works on a fresh input you did not use in development.
8. **Submit before 28 Feb 2027, 23:59 UTC** (1 Mar 07:59 MYT) — click Submit (drafts are not judged). Entry/team-merger confirm before 21 Feb 2027.
9. **Hold:** keep demo/writeup/notebook links online through judging; weekly liveness check (incognito load) until winners (~30 Apr 2027, may extend).

## Hard gates (DQ if violated — brain/07)

No live-site scraping/querying · purely digital fundraising · real ML in notebook connected to demo · no keys in writeup/notebook · commercial licences only · no raw-data download feature · no private code sharing outside team.
