# MY TRUCK TRIP — Project continuity
Last updated: 2026-11-30

## Release state
- V1.1.0 is the last confirmed deployed and user-accepted version.
- V1.1.1 Entry edition approved, implemented and tested locally; deployment not yet verified.
- V3.0 redesign declined. Advanced AI Voice cancelled, not paused. Do not resume without a new explicit request.
- Manual entry only: remove voice entry UI, speech organizer, voice correction controls and customer name management section. Entry opens with a blank trip; add another trip supported. Retain existing colors, customer suggestions and report functions. Historical customer/alias data stays internal for backup compatibility; legacy core parsing code is unused by entry.
- Existing trip records and storage key unchanged; backup schema version 2 retained. Save any unsaved entries and a local backup before installing the update. Never publish personal records, audio, backups or credentials.
- Personal iPhone PWA, offline-first, no new dependencies or compulsory subscription. Keep all 17 V1.1.0 report changes. See UPDATE.txt for upgrade procedure and test results.

## Continuity protocol
Before changes read this file, UPDATE.txt, source, tests and Git history. Verify deployed version and preserve existing data and UI unless a change is approved. Keep changes versioned and update this file after milestones. Direct GitHub write access was denied previously; prepare a manual upload package when needed. User verifies real device acceptance after deployment.
