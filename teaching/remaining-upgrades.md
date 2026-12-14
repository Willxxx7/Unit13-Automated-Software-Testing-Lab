# Advanced extension guide

- Accessibility: npm install in browser-tests, then npm test. Inspect axe attachments; automated accessibility checks do not establish full compliance.
- Visual regression: in PowerShell set $env:VISUAL_TESTS="1"; run npx playwright test visual --update-snapshots in browser-tests. Review screenshots before committing; use matching OS/browser for comparisons.
- Historical evidence: python scripts/history_store.py history.sqlite RUN_ID COMMIT_SHA combined.json. Save database locally; do not commit student records.
- Render: deploy the static dashboard using render.yaml. It imports files manually; no live ingestion or hosted database is configured.
- AI: with local Ollama running and a model installed, python teaching/ai-review.py combined.json qwen3:4b. Review all suggestions; this is one advisory model, not an autonomous agent team.
- SOAP: python -m pytest soap-tests -q. Isolated XML service exercise; not a production SOAP integration.
- ZAP: manually run Unit 13 local ZAP baseline. Findings may cause nonzero exit status; inspect report. Never target external systems without permission.
- Mutation: existing controlled regression lab runs two custom mutations. Full mutmut and Stryker.NET integration is not yet configured.
