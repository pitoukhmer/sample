# Capability audit (CT-003), tested 2026-12-20

| Capability | Status | Evidence | Limit |
|---|---|---|---|
| Files, shell, Python, Node | Works | Scripts in this project ran | Container is temporary; everything is committed to the branch |
| Spreadsheets | Works | openpyxl build + LibreOffice headless recalculation | No Excel-only features tested |
| Web search | Partial | About 40 to 50 queries per workstream, then budget exhausted | Snippets only; US-based index |
| Opening web pages | **Blocked** | Every fetch refused by the session network policy | No primary page read. Fix: allow hosts listed in `01_RESEARCH/RESEARCH_REQUIRED.md` |
| Facebook, TikTok, Telegram, Khmer24 | Blocked and login-walled | Not attempted beyond search | Founder checks by hand |
| Browser automation | Available (Chromium, Playwright) | Not needed yet | Same network limits |
| Video and audio | Works | ffmpeg 6.1.1 | No Khmer font, no speech-to-text, no music library |
| Gmail, Drive, Sheets, Notion, Slack, Canva connectors | Present | Notion searched once; nothing about this project found | Not used to send anything. Sending needs approval |
| Sending messages, spending, publishing, accounts | Not done | n/a | Always behind APPROVAL_QUEUE |
| Independent review | Partial | Finance checked by a separate script, not a separate person | Accountant should confirm VAT; native speaker should confirm Khmer |
