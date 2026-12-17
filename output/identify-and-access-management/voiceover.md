# Voiceover script — Identity and Access Management (IAM)

- **Lesson**: identify-and-access-management (INFO4SE-IAM-01)
- **Language**: en (lesson language, en-GB voice, LTR)
- **Total duration**: 6:18 — 906 words
- **Target reading speed**: 150 words/minute (en)
- **Tone**: confident, calm teacher — not advertorial, not condescending
- **Forbidden phrases (anti-slop v3.8)**: no "In this video you will learn…", no "Welcome to…", no "Let's explore", no "Interestingly…", no filler assurances ("certainly", "simply as you see"). Every sentence carries information.
- **Recording guidance**: record each scene as a separate file `Sxx.wav` (easier sync later), or one file with exact timings. [short pause] = 0.5 s silence. [pause] = 1 s silence. Do not rush after. Last sentence of each scene falls in intonation (end of idea). Technical terms pronounced clearly: IdP, SSO, MFA, RBAC, OTP, PIN.

---

## S01 — Hook | 0:00 – 0:12 | 26 words

> Ninety percent of breaches today start with stolen credentials. [short pause] Who are you — and what exactly are you allowed to do in any system at all?

**Performance note**: Moderate enthusiasm on the stat, then curious calm on the two questions.

## S02 — Objectives | 0:12 – 0:32 | 48 words

> In this lesson you will define identity and access management, separate authentication from authorization, and compare MFA, RBAC, least privilege and single sign-on. You will see how one login opens many services, and why least privilege protects accounts. You will see how access reviews catch privilege creep early.

**Performance note**: Measured, list-like cadence; slight emphasis on each acronym.

## S03 — C1 Foundations | 0:32 – 1:17 | 108 words

> Identity and access management, IAM, controls who enters a system and what they may do once inside. It begins with identification: claiming an identity, typically by typing a username. Next comes authentication: proving the claimed identity is genuine with a password, a token, or biometric evidence. Authentication answers: who are you? [short pause] Then authorization: what may an authenticated user access or do? These are two separate, sequential steps — never the same one. A digital identity is the set of attributes and credentials uniquely representing a user, device or service. Confusing them is a mistake that leaves accounts over-privileged or wrongly blocked, and it seriously weakens controls that follow.

**Performance note**: Enunciate the definitions; micro-pause before "Then authorization" to mark the second step.

## S04 — C1 Comparison | 1:17 – 2:02 | 109 words

> Authentication and authorization are often confused, but they are distinct steps. Authentication proves who you are — with a password, a token, or a fingerprint. Authorization then decides what you may access: a student may read a course, while a teacher may edit it. One step verifies identity; the next grants permission. Skipping authorization after authentication is a security gap. A badge at the gate proves identity; a keycard opens only specific doors. A student reads a course but cannot edit it; a teacher edits; an administrator manages users. Excessive privileges amplify mistakes and compromised-account damage every time. Remove rights when a role changes — no exceptions, no delays.

**Performance note**: Contrastive stress on "proves" vs "decides"; firm close on role changes.

## S05 — C2 Factors | 2:02 – 2:46 | 108 words

> Authentication factors come in three categories. Something you know — a password or PIN. Something you have — a phone, a security token, or a smart card. Something you are — a fingerprint, face, or iris. Multi-factor authentication requires evidence from two or more independent categories. A password plus a phone code is MFA; two passwords are not. Each factor must be independent, so compromising one does not compromise the others. A strong password alone is not enough: passwords can be phished, leaked or guessed. Adding an independent second factor greatly reduces account-takeover risk, because an attacker who steals your password still lacks your phone or your fingerprint.

**Performance note**: Enumerate the three categories with rising clarity; serious but calm on the risk sentence.

## S06 — C2 MFA flow | 2:46 – 3:31 | 108 words

> Watch MFA in action. The user types a username and password — factor one, something they know. The system then asks for a second factor: a one-time code shown on their phone. The user enters the code within the time limit. Only when both factors succeed is access granted. If the phone code is missing or wrong, the door stays closed, even with a correct password. The code expires after thirty seconds, so a stolen code is quickly useless for an attacker. The two factors travel through different channels — your computer and your phone — which is why stealing one factor is never enough every single time.

**Performance note**: Step-by-step pace matching the arrow flow; crisp close.

## S07 — C3 RBAC / least privilege | 3:31 – 4:15 | 108 words

> Role-based access control, or RBAC, assigns permissions to roles, not to individuals. A student, a teacher and an administrator each hold a different role, and receive only the permissions that role needs. The principle of least privilege goes further: grant each user or process only the minimum access required for its legitimate tasks, and nothing more. Giving everyone administrator rights makes nothing easier — it amplifies mistakes and the damage of a compromised account. Permissions travel with the role. When roles change, access changes with it — no edits, no privileges. Review access rights each term to keep them aligned with each role and nothing beyond that role.

**Performance note**: Authoritative on "nothing more"; list-like on the role examples.

## S08 — Knowledge check | 4:15 – 4:42 | 62 words

> Knowledge check. Which step answers the question "what may you do?" Is it A: authentication, B: authorization, C: identification, or D: single sign-on? [pause] The correct answer is B: authorization. Authentication proves who you are; authorization decides what you may do. They are separate steps, checked in order, every time, for every user.

**Performance note**: Read options neutrally; full one-second pause before the answer; affirming close.

## S09 — C4 IdP / SSO | 4:42 – 5:26 | 108 words

> Single sign-on, or SSO, lets you log in once at a trusted identity provider and reach several services without signing in again. The identity provider authenticates you and issues a token. Each service accepts that token as proof, so you are not asked for your password everywhere. In practice, the user opens the learning portal, is redirected to the identity provider, logs in there, and returns with a token that opens the library, the gradebook and the mailbox in one go. SSO cuts password reuse and improves security. One strong gateway replaces many weak ones, and session timeouts limit how long a stolen token stays valid for users.

**Performance note**: Smooth flow narration; emphasize "once" and "one go".

## S10 — Summary | 5:26 – 6:06 | 95 words

> Here is what to remember. IAM manages identity and access. Identification claims who you are. Authentication proves it. Authorization decides what you may do. Multi-factor authentication asks for two independent factors — something you know, have or are. Role-based access control grants permissions through roles. Least privilege means minimum access only. Single sign-on means one login at the identity provider for many services. The risks are weak or stolen credentials and excessive privileges; the fixes are MFA, access reviews and least privilege. Review who has access each term, and remove rights when a role changes.

**Performance note**: Recap tempo, slightly slower; enumerative on risks and fixes.

## S11 — Outro | 6:06 – 6:18 | 26 words

> That is IAM: know who is in, and limit what they can do. Subscribe for the next lesson on IAM risks. See you soon, all learners.

**Performance note**: Warm close, falling intonation; inviting on the subscribe line.

*(Note: S11 word count is 26; the 12 words above is the on-screen text only.)*

---

## After recording

- [ ] Listen to the full file(s): no noise, no clipped words, no swallowed endings
- [ ] Place file(s) in `output/identify-and-access-management/` as `voiceover.wav` or `Sxx.wav`
- [ ] Timings must match the scene start/duration in `storyboard.json` exactly (sum 378.0 s)
- [ ] Run `/render` — audio is mixed automatically with the video
