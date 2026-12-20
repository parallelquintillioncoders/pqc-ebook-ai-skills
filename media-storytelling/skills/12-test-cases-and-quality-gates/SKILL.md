# Skill: Test-case design and milestone quality assurance

## Purpose
Create repeatable, evidence-backed checks that evaluate a project plan and every major production milestone. This is the central QA skill for the repository.

## Trigger
Use immediately after a project plan is drafted, at every milestone, after major revisions, and before final release. Never reserve testing for the finished project only.

## Required inputs
- Project brief, audience profile, story documents, assets, and current version.
- Acceptance criteria and risk register.
- Applicable age, culture, safety, rights, privacy, and technical requirements.
- Named owners and approval roles.

## Workflow

### A. Convert plans into tests
1. Read the plan and list every deliverable, assumption, dependency, risk, audience promise, and acceptance criterion.
2. Turn each important statement into a test with an observable result. Replace vague statements such as "the story is engaging" with measurable questions such as "can a reviewer explain the protagonist's goal and stakes after reading the first ten pages?"
3. Mark test type: creative, audience, continuity, age/content, culture, safety, rights, privacy/security, accessibility, or technical.
4. Set phase: plan, concept, outline, script, storyboard, animatic, rough cut, final master, release.
5. Assign severity, owner, evidence, and required approver.

### B. Write test cases
Each test must contain:
- ID, title, phase, and linked requirement/risk.
- Preconditions and test version.
- Repeatable steps.
- Expected observable outcome.
- Actual outcome and evidence.
- Status: Pass, Fail, Blocked, Not Applicable.
- Severity: Blocker, Major, Minor, Observation.
- Owner, reviewer, date, and retest result.

### C. Run the suite
1. Use the current project version, not an old export.
2. Run tests with reviewers appropriate to the subject.
3. Record objective evidence: scene/timecode, document version, screenshot, playback note, rights receipt, consent record, or technical report.
4. Do not allow the creator to be the only reviewer for high-impact safety, cultural, legal, or privacy tests.
5. Record failures honestly. A missing test is not a pass.
6. Assign corrective actions and retest after the fix.

### D. Apply milestone gates
- **Plan gate:** audience, format, story promise, age target, territories, content boundaries, rights approach, security model, success criteria, and major risks are present.
- **Outline gate:** causality, stakes, character agency, emotional shape, representation risks, and dangerous-imitation risks have been reviewed.
- **Script gate:** scene logic, dialogue, continuity, age/content, sensitive material, rights, and required specialist review are checked.
- **Storyboard/animatic gate:** visual clarity, character continuity, sensory intensity, action geography, accessibility, and production feasibility are checked.
- **Rough-cut gate:** pacing, emotional load, content impact, sound/visual intensity, localization, and audience feedback are checked.
- **Final/release gate:** technical master, subtitles, metadata, advisories, rights/consent, privacy/security, platform/territory requirements, and final approvals are checked.

### E. Decide release status
- Any unresolved Blocker means no release.
- Major failures must be fixed or receive a documented exception from an authorised accountable lead and relevant specialist.
- Minor failures may be accepted only with owner, rationale, due date, and release impact.
- Not Applicable requires a reason and reviewer approval.
- Re-run affected tests after any material change.

## Minimum test catalogue
1. Audience can be described in specific, evidence-backed terms.
2. Intended age and territory are declared.
3. Audience promise and genre are clear.
4. Protagonist's goal, obstacle, and stakes are understandable.
5. Major beats follow cause and effect.
6. Character motivations and knowledge states remain consistent.
7. Emotional peaks are earned and followed by proportionate recovery.
8. Cumulative content intensity is suitable for intended viewers.
9. Cultural/religious/environmental details are researched and reviewed.
10. Sensitive portrayals do not glamorise or operationalise harm.
11. Action sequences have no unsafe real-world instructions and physical execution has specialist approval.
12. Music, footage, fonts, performances, voices, likenesses, and generated assets have documented rights.
13. Audience research is consented, minimised, and access-controlled.
14. Subtitles, dubbing, captions, and accessibility outputs are checked.
15. Final files play correctly and match technical delivery specifications.
16. Metadata, advisories, and marketing claims accurately describe the work.
17. Confidential material and credentials are not exposed.
18. Human sign-offs and version evidence are complete.

## Outputs
- Test-case suite and test report.
- Defect/risk list with owners.
- Retest evidence.
- Milestone decision and release sign-off.

## Acceptance checks
- All critical requirements have tests.
- Every test has a reproducible expected result and evidence field.
- Blockers are zero at release.
- Exceptions are authorised and traceable.
- Test results match the actual release version.
- Required human reviewers have signed.

## Common failures
- Writing tests with subjective pass/fail language only.
- Testing only after completion.
- Treating AI-generated checklists as proof of compliance.
- Closing failures without retesting.
- Omitting cultural, privacy, rights, accessibility, or security checks because the story is fictional.

## Human gate
The QA lead owns the suite. The producer owns the final release decision. Legal, safeguarding, privacy, cultural, classification, and stunt specialists approve matters within their competence. AI may draft, organise, and flag; it cannot sign for them.
