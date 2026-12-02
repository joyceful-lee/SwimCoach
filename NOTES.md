# SwimCoach notes

## How to run

1. Fill in `KEYGEN_URL` and `KEYGEN_TOKEN` in the ignored local `.env` file. Never share them in chat.
2. Start with one command: `python server.py`
3. Open http://127.0.0.1:8080

No extra Python or Node packages are needed. Model: `gpt-5.6-luna`; optional override: `OPENAI_MODEL`.
The AI connects through getKey(), called only on the server. `keygen.py` is used by Python; `minddo-key.js` supplies the Node.js helper and `withOpenAIKey()` wrapper for Node 22+.

## What’s done

- Saved the supplied project brief in BRIEF.md and included it as system instructions with every AI request.
- Camera preview, single-photo capture, JPEG/PNG/WebP upload, and an illustrated sample with no real people.
- Photo review, think-first checks, explicit sharing consent, and feedback suited to the swimmer’s level.
- Three selected lesson videos from GoSwim and Swim England with an in-page player and YouTube fallback.
- Swimming level selector and a safety knowledge check.
- Real OpenAI photo feedback and questions through MindDo; both verified live using the example drawing and a made-up question.
- “Thinking…” and disabled request buttons prevent duplicate requests. Only user clicks request AI answers.
- All OpenAI calls live in coach_ai.py. coach_http.py is shared by the local and hosted endpoints.
- Keys stay on the server. Key lookup errors show error.message; error.fix is logged once on the server. Lookup failures are not retried; an OpenAI 401 permits one key refresh and one request retry.
- Level, reflections, watched lessons, quiz answer, answer count, and five posture answers are saved through storage.js. Two clearly labeled made-up sample notes are provided.
- Saves on this computer only for now
- Photos are kept only in page memory, sent only after review and consent, and never stored in localStorage. Camera stops after capture. AI requests use store:false.

## MVP check and short demo

| Feature | Status and how to check |
| --- | --- |
| Camera posture scan | Built. Click Start camera, allow permission, capture safely on dry land, select a level, check both boxes, then Check my posture. Hardware capture still needs a check on your camera. Example drawing → real AI image feedback was verified end to end. Upload is also available. This is one-photo feedback, not continuous motion analysis. |
| Posture videos | Working. Open a lesson, press play, then Mark lesson watched. Swim England player and playback controls verified. |
| Learn swimming knowledge | Working. Pick a level and answer the safety question. Reload to confirm both remain. |
| Correct, safe AI questions | Live connection working. Choose a level, type a swimming question, think first, then Ask SwimCoach. Responses use the brief and safety rules; AI can still make mistakes, so a coach checks advice. |

For a short demo: show the safety reminder; choose a level; try the example drawing and get feedback; open a lesson; answer the knowledge check; ask one question; reload and show saved progress. Do not use real children’s photos for the demo without appropriate permission.

## Safety and scope

Use on dry land. No microphone, video recording, live pool guidance, injury diagnosis, or speed measurements. One photo cannot judge a full stroke. New swimmers need a qualified teacher; in-water practice requires supervision. Never swim alone, attempt breath-holding challenges, or ignore pain. AI is a starting point for a discussion with a coach.

The supplied brief places camera scanning in MVP and camera permission in Maybe Later. MVP resolves this by asking permission only when Start camera is clicked; no automatic camera access.

## Maybe Later

Copied from the supplied brief:
- Show a Ai response to detail what the user do wrong
- Ask the user if the app can access the user's camera

The required on-demand browser permission is included in MVP; additional camera onboarding and detailed stroke diagnosis remain deferred.

## Checks completed

- Eight Python checks: brief/safety instructions, photo consent and format validation, level/think-first validation, one 401 refresh, safe answer response, cache expiration, MindDo service errors, server-only error logging.
- Three Node checks: Node key caching/error/refresh flow, progress persistence with no photo/key data, and unavailable browser storage.
- Browser: real photo and text AI answers, loading/disabled controls, lesson player, safety quiz, and saved progress after reload. Photo cleared after reload.
- Camera hardware permission/capture and a real swimmer’s photo require user testing. No real people’s photos were used in checks.

## Next

- Try capture or upload with an adult helping on dry land, and ask a qualified coach to review feedback.
- Test different supported photos, camera permissions, and browsers.
- Rehearse the under-four-minute demo and prepare the written competition entry.

## References

- Brief evidence: https://pubmed.ncbi.nlm.nih.gov/26839604/
- OpenAI image input format: https://developers.openai.com/api/docs/guides/images-vision
- GoSwim body balance: https://www.youtube.com/watch?v=Efo9dqpb1uE
- Swim England breathing: https://www.youtube.com/watch?v=1I-SgzJNtCQ
- GoSwim balance progression: https://www.youtube.com/watch?v=6R_QYNGCtDA

After each save point, push it to GitHub. Do not commit .env, local logs, or credentials.
