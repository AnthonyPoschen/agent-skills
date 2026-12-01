# Grok ingest

The fleet reads condensed Grok Build sessions so later work can see what already happened in genos, genos-controller, genos-engine, and k8s. `scripts/extract_grok_sessions.py` reads those sessions on zanven-pc and writes incremental markdown. A snapshot of that markdown, plus hand-written `*-decisions.md` files, is what the fleet actually reads on the bot box.

## Steps

Run the extract on zanven-pc only:

```sh
scripts/run-grok-ingest.sh
```

That calls:

```sh
python3 scripts/extract_grok_sessions.py \
  --sessions /home/zanven/.grok/sessions \
  --out /home/zanven/grok-ingest/condensed
```

`GROK_SESSIONS` and `GROK_INGEST_OUT` override those paths. The script tracks progress in `/home/zanven/grok-ingest/condensed/.state.json` and skips sessions whose `chat_history.jsonl` mtime has not changed.

Copy only these trees to the bot box:

| On zanven-pc | On the box |
| --- | --- |
| `/home/zanven/grok-ingest/condensed/genos/` | `/home/box/shared/grok-ingest/condensed-genos/` |
| `/home/zanven/grok-ingest/condensed/genos-controller/` | `/home/box/shared/grok-ingest/condensed-genos-controller/` |
| `/home/zanven/grok-ingest/condensed/genos-engine/` | `/home/box/shared/grok-ingest/condensed-genos-engine/` |
| `/home/zanven/grok-ingest/condensed/k8s/` | `/home/box/shared/grok-ingest/condensed-k8s/` |

After the copy, refresh each `*-decisions.md` beside those trees from the new session files.

Never run the extract on the box. The box has no `~/.grok/sessions`. Never commit session data, condensed markdown, or `.state.json`.

## Why it went stale (Dec 2026)

Two separate gaps left the box snapshot behind the sessions on zanven-pc:

1. The box snapshot was seeded once from 14 Oct tarballs. The 2 Nov extract on zanven-pc was never copied over.
2. Extract has not run since 2 Nov 10:23 AEDT. Nothing schedules it. There is no cron, timer, or other automation, and 11 sessions from 3 to 29 Nov are not in `.state.json` yet.

## Follow-up needing Anthony

- Run the first catch-up extract on zanven-pc (`scripts/run-grok-ingest.sh`).
- Sync `condensed/{genos,genos-controller,genos-engine,k8s}` to `/home/box/shared/grok-ingest/condensed-<repo>/` and refresh `*-decisions.md`.
- Choose a schedule: a systemd user timer on zanven-pc, or a Skills routine that runs the wrapper over Tailscale. This repo does not ship a unit file.
