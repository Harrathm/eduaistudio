# Scientific & Visual Review Report — `identify-and-access-management` (INFO4SE-IAM-01)

**Lesson:** `identify-and-access-management` (INFO4SE-IAM-01)  
**Language / direction:** en — LTR (declared voiceTag en-GB)  
**Format / duration:** lesson-full — storyboard `totalDuration` 422.5 s (allowed range [360, 480])  
**Scenes:** 11 (all Remotion), S01–S11  
**Facts used:** F01–F05 — all present in `lesson.json → facts`  
**Render artifacts:** `render/scenes/S01..S11.mp4` (11/11 present) + `render/merged.mp4` (422.50 s) + `master/` + `voice/S01..S11.mp3`  
**Validator:** `python scripts/validate.py storyboard.json` → **FAIL** (6 hard failures, 33 warnings)

---

## 1. Decision

> **CONDITIONAL — accept with corrections**  
> Score **87 / 100**, range **80–89 = conditional acceptance**.

There is **no major scientific error** and **no fundamental pedagogical contradiction**, so the mandatory-rejection rule (§14.6) is **not** triggered. The content is accurate and traceable. However, hard timing/contract failures (six scenes exceed the 45 s per-scene bound; a 44.5 s storyboard-vs-voiceover mismatch; two unsourced numeric claims) must be corrected before final export/acceptance.

---

## 2. Score table (100 points, §14.6)

| Criterion | Max | Awarded | Notes |
|-----------|-----:|--------:|-------|
| Scientific accuracy | 25 | 22 | All `factsUsed` traceable to `lesson.json → facts` (F01–F05); definitions match `keyTerms`; four misconceptions addressed. Deductions: unsourced numeric claims ("90 %" in S01 though F04 states no percentage and carries `confidence: low`; "thirty seconds" OTP expiry in S06 not in any fact); US spelling "Authorization" conflicts with declared en-GB. |
| Pedagogical consistency | 20 | 20 | Structure Hook → Objectives → Chapters C1–C4 → Quiz → Summary → Outro respected. Objectives match `lesson.json → objectives`. Quiz (S08) precedes summary (S10) for active retrieval. Misconceptions mapped to scenes. |
| Narrative continuity | 20 | 20 | `continuity_graph.json` is a DAG (no cycles); `incoming_context`/`outgoing_context` consistent across adjacent scenes; every scene answers the three narrative questions (why now / link to previous / prepares next). Minor: S01 `incoming_context` empty (acceptable for opener); S02 `out=fade` ≠ S03 `in=slide` transition mirror warning. |
| Narration / motion match | 15 | 10 | Every scene uses Remotion per the engine matrix; components match the visual metaphor (ComparisonSplit, SmartArrow, DiagramLabel, QuizCard, SummaryMap, etc.). Deduction: voiceover word counts vs declared scene durations diverge > 20 % on S03, S04, S08, S10 (validator), and total voiceover ≈378 s vs video 422.5 s — audio will not fill scene boundaries as declared. |
| Visual continuity | 10 | 10 | Theme colours honored (#0D1B2A navy, #FF6B2B orange, #1A2E4A surface); one clear focal point per scene; visual continuity declared between scenes (shield, gate/keycard, badge/keyring, token, green check/red X grammar). |
| AV pacing | 10 | 5 | Six scenes exceed the 45 s per-scene maximum → validate.py hard FAIL (S03 53.0, S04 53.0, S05 51.5, S07 48.0, S09 46.0, S10 49.5). Storyboard total 422.5 s contradicts voiceover/continuity total 378.0 s (44.5 s gap, ~10 %). `continuity_graph.json` durations disagree with `storyboard.json`. |
| **Total** | **100** | **87** | Conditional (80–89). Corrections required before acceptance. |

---

## 3. Mandatory checklist (six required checks)

| # | Check | Result | Note |
|---|-------|--------|------|
| 1 | Every `factsUsed` exists in `lesson.json → facts` (no invented facts) | ✓ Pass | 12 references, all F01–F05, 0 missing (matches `brief.json` factTraceability valid=12, missing=0). |
| 2 | Scene continuity (incoming/outgoing consistent, no cycles) | ✓ Pass (doc mismatch) | `continuity_report.md`: `Continuité validée = True`, no cycle. BUT `continuity_graph.json` totals 378.0 s while `storyboard.json` totals 422.5 s — the continuity document contradicts its source of truth. |
| 3 | Language English (`en`), LTR, no French inside `en` keys | ✓ Pass (terminology note) | `lesson.json.language = "en"`, `storyboard.voiceoverLanguage = "en"`, `brief.direction = "ltr"`. All `onScreenText.en` / `voiceover.en` in English; `titleFr` / `keyTerms.{fr,ar}` are separate metadata. Note: content uses US spelling "Authorization" although `brief.language.voiceTag` = en-GB (en-GB would be "Authorisation"). |
| 4 | Every scene carries §14.1 fields (`learning_objective`, `scientific_concepts`, `prerequisites`, `continuity_constraints`, `transitions.*`) | ✓ Pass | Present on all 11 scenes (S01 `prerequisites` empty and S11 `scientific_concepts` empty — acceptable for opener/closer). |
| 5 | Total duration within [360, 480] | ✓ Pass for total / ✗ Fail per-scene | Total 422.5 s ∈ [360, 480]. BUT six scenes exceed the per-scene max of 45 s → validate.py hard FAIL (see §4). |
| 6 | Scene engineering (scene.json + code + preview.md; export commands runnable) | ✓ Pass | All 11 scene folders contain `scene.json` + code + `preview.md` + `preview.mp4`; `render/scenes/` holds all 11 MP4s and `scenes.txt`; `voice/Sxx.mp3` + `voice.json` present. Commands reference the shared Remotion engine (not re-checked here). |

---

## 4. Observations (scene | item | severity | description | fix)

| Scene | Item | Severity | Description | Suggested fix |
|-------|------|----------|-------------|---------------|
| S01 | "90 % of breaches start with stolen credentials" | Medium | Headline stat not present in F04 (F04 says credentials are "among the top root causes", `confidence: low`; no 90 % figure). Violates "every number must be sourced in facts". | Verify the 90 % against the cited Verizon DBIR, or soften to match F04 wording ("among the leading root causes") and keep the low-confidence flag visible. |
| S06 | "The code expires after thirty seconds" | Low–Medium | "30 seconds" is not in any `lesson.json → facts` entry. Technically plausible (TOTP) but unsourced here. | Either cite a fact or generalize to "after a short time limit". |
| S03, S04, S05, S07, S09, S10 | Scene duration > 45 s bound | **High** | validate.py hard FAIL: declared durations 53.0 / 53.0 / 51.5 / 48.0 / 46.0 / 49.5 s all exceed the [4, 45] `sceneBounds`. | Trim scenes to ≤ 45 s (or formally widen `sceneBounds` and re-derive all downstream timing). Align with voiceover (~43–45 s each). |
| All | Storyboard 422.5 s vs voiceover/continuity 378.0 s | **High** | 44.5 s (~10 %) gap. `merged.mp4` is 422.50 s but the voiceover (and `continuity_graph.json`) total 378.0 s — audio will not cover declared scene boundaries. | Recompute scene durations from voiceover timings (sum 378 s) and make `storyboard.json`, `continuity_graph.json`, and `brief.json` agree. |
| S01 | Implicit narration speed 184 wpm | Low | Validator: S01 implied speed 184 wpm exceeds the comfortable 85–175 wpm range. | Slightly slow the hook read or extend S01 within bound. |
| S02 → S03 | Transition mirror mismatch | Low | S02 `out = fade` ≠ S03 `in = slide` (validator warning). | Align `out`/`in` pair (e.g., both fade or both slide). |
| All | Terminology: "Authorization" (US) vs declared en-GB | Low | `brief.language.voiceTag = en-GB` but content uses US spelling "Authorization" throughout (en-GB: "Authorisation"). | Either adopt en-GB spellings consistently or re-declare the lesson as en-US (NIST sources are US). |

---

## 5. Statistics

- Scenes inspected: 11
- `validate.py`: 1 file, **6 FAIL** (all duration > 45 s), 33 WARN, 0 INFO
- Fact traceability: 12/12 valid, 0 missing (F01–F05)
- Pass rate per axis: Scientific accuracy ~88 %, Pedagogical consistency 100 %, Narrative continuity 100 %, Narration/motion match ~67 %, Visual continuity 100 %, AV pacing 50 %
- Overall score: **87 / 100** → range **80–89 → CONDITIONAL** (accept with corrections)

---

## 6. Closing note for the human director (three things to check before publishing)

1. **Fix the timing contract first.** Bring all scenes under the 45 s per-scene bound and reconcile `storyboard.json` (422.5 s) with the voiceover/`continuity_graph.json` (378.0 s). The 44.5 s gap means the rendered `merged.mp4` (422.50 s) will not sync with a 378 s voiceover. This is the blocker for acceptance.
2. **Verify or soften unsourced numbers.** The S01 "90 %" claim (F04 is `confidence: low` and states no percentage) and the S06 "thirty seconds" OTP expiry are not in `lesson.json → facts`. Either source them or reword to match sourced facts before publication.
3. **Align terminology and close loose ends.** Decide en-GB ("Authorisation") vs en-US ("Authorization") and apply consistently (currently mixed with the declared en-GB voiceTag); also confirm the S11 next-lesson title ("IAM risks and mitigations") once the following lesson is planned.

Report prepared by the scientific & visual reviewer (scientific-reviewer) — EDUAI Motion Studio. No code or data was modified; this report is the only artifact produced.
