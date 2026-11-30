# MY TRUCK TRIP — Project continuity
Last reviewed: 2026-11-30

## Stable release
- V1.1.0, Smart Voice 1.0.4; GitHub Pages; offline-first personal PWA.
- All 17 report and quick-edit changes are in the source; see UPDATE.txt. User reported all good on iPhone; individual device test results were not separately recorded.
- Preserve existing UI, storage key, backup schema and reports. Back up locally before updating. Do not publish personal trip data, backups, credentials or audio.
- V3.0 Advanced PRO proposal declined; retain V1.1.0.

## Pending AI Voice V2.0
Status: PAUSED. Start implementation only when user explicitly says RESUME VOICE.
Latest proposed approach: hybrid, online AI transcription only; all existing record management and report functions remain offline. No mandatory subscription; API usage may incur charges and requires user approval. Existing dictation/manual entry remain fallback, subject to device support.
- Target iPhone 17 / installed PWA. Validate microphone, transcription, speed and error handling on real device.
- English, Malay, Tamil, mixed-language Malaysian speech, Manglish/Tanglish, word-by-word and letter-by-letter speech.
- Malaysia-wide location vocabulary: all states and federal territories, cities, districts, towns, villages, street names, industrial areas, ports and highways; coverage subject to available licensed data.
- Company names, abbreviations, learned confirmed corrections, ambiguity checks, noise handling and review before saving. Preserve existing trip numbering, count rules and all V1.1.0 functions.
- Candidate: OpenAI multilingual transcription API through a protected backend; no API key in public client source. Authentication, limits, audio privacy and explicit cost review required. Not yet implemented.
- Keep local trip records private. Only necessary audio/vocabulary sent for recognition with user's knowledge.
- No guaranteed completion duration. Build in testable stages; user acceptance on real iPhone required.

## Continuity protocol
Before changes read this file, UPDATE.txt, current source, tests and Git history. Verify actual deployed version. Keep changes versioned, test regressions and update documentation after milestones. If write access is denied, prepare files for manual upload. Do not restart or overwrite stable app unnecessarily.
