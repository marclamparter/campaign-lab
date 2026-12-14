---
name: dashboard
description: Builds the Campaign Lab dashboard for every run in this project (the example and your own runs) and opens the local preview. Start with /campaign-lab:dashboard.
disable-model-invocation: true
---

# Campaign Lab dashboard

1. Run `cl-dashboard` with Bash in the working folder. It builds every schema-2 run in `runs/`, runs the page check and the overlap test, and writes `dashboard/preview.html`.
2. If a check fails, it prints "Dashboard check failed: <reason>" and the page's path (the page is built anyway, V165): show the user both as printed, then open the page as in step 3. Don't edit run files to make it pass.
3. Open the preview for the user: `open dashboard/preview.html` on macOS (or tell them the full path). The page opens on the newest run, else the example; `?run=<n>` picks another.
4. Tell the user in one line which runs it shows. Nothing is published: publishing a run's dashboard is a separate step that needs the user's yes.
