# Demo video script — ≤3:00 (entrant records; agent cannot upload)

Record the live demo (deployed `app/` URL) in a clean browser window. Show fresh inputs judges can replicate. No flashy editing needed (rubric: editing earns no points) — clarity wins. Suggested ≤180s:

| Time | Screen action | Voiceover / on-screen text |
|---|---|---|
| 0:00–0:20 | Landing page header + disclaimer visible | "A generic donate button does not say what money covers. This demo sizes a sponsor goal per pet from a model trained on PetFinder profiles." |
| 0:20–1:00 | Scroll pet cards; open simulated checkout on one card; close it | "Longer predicted wait, larger goal. Checkout here is simulated and inert — nothing is charged or sent." Point at confidence % and funding goal. |
| 1:00–1:50 | Fresh-pet form: enter a new pet (e.g. Type 1, Age 24, no name, short description), submit; show preview prediction + confidence | "Judges can test fresh inputs. This runs in-browser: a distilled preview scorer. The full gradient-boosting model and its grouped validation are in the attached Kaggle notebook." |
| 1:50–2:20 | Edge case: submit blank/odd input (age 0, empty description); show graceful low-information result; then tick a few photo flags | "Edge cases degrade gracefully. The photo checklist gives prompts only — we tested appeal prediction and it did not beat a dummy baseline, so we make no score claim." |
| 2:20–2:50 | Economics/limitations footer on page | "Static hosting plus client-side scoring: zero design cost per 1,000 users under stated assumptions. Conversion and gift numbers are scenarios, and same-day predictions are low-confidence — recall was zero in validation." |
| 2:50–3:00 | End card: demo URL + notebook mention | "Code and full validation: attached notebook and GitHub." |

Recording checklist: mic check; hide bookmarks/passwords; incognito window; test form submit once before recording; keep under 3:00; YouTube (unlisted is fine if link works — requirements say YouTube walkthrough; use public/unlisted with link pasted in Writeup); verify link plays logged-out before submitting.
