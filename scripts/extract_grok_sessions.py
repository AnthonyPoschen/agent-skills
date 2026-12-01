#!/usr/bin/env python3
"""Condense Grok Build session history into compact markdown per session.

Reads <sessions>/<url-encoded cwd>/<session-id>/chat_history.jsonl (streamed, read-only)
and writes <out>/<repo>/<date>_<session-id>.md with user messages and the final
assistant reply per turn. Tool output, reasoning and system reminders are dropped.
A state file in <out> records processed session mtimes so reruns are incremental.
"""
import argparse, json, os, re, sys, urllib.parse
from datetime import datetime, timezone

def args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    p.add_argument("--sessions", default=os.path.join(os.path.expanduser("~"), ".grok", "sessions"), help="Grok sessions dir")
    p.add_argument("--out", default="./grok-condensed", help="output dir")
    p.add_argument("--repo", action="append", help="only these repos (repeatable)")
    p.add_argument("--since", help="only sessions updated on/after YYYY-MM-DD")
    p.add_argument("--max-user", type=int, default=2500, help="truncate user messages (chars)")
    p.add_argument("--max-reply", type=int, default=1500, help="truncate assistant replies (chars)")
    p.add_argument("--max-summary", type=int, default=4000, help="truncate compaction summaries (chars)")
    p.add_argument("--force", action="store_true", help="ignore state, reprocess all")
    return p.parse_args()

def repo_of(cwd, summ):
    for r in summ.get("git_remotes") or []:
        m = re.search(r"[/:]([^/]+?)(?:\.git)?$", r)
        if m: return m.group(1).lower()
    m = re.search(r"\.grok/worktrees/anthonyposchen-([^/]+)", cwd)
    if m: return m.group(1)
    m = re.search(r"github\.com/[^/]+/([^/]+)", cwd)
    if m: return m.group(1)
    m = re.search(r"git/worktrees/([^/]+)", cwd)
    if m:
        for k in ("genos-controller", "genos-engine", "genos-cli", "genos-discord", "genos"):
            if m.group(1).startswith(k): return k
    return os.path.basename(cwd.rstrip("/")) or "home"

def text_of(c):
    if isinstance(c, str): return c
    if isinstance(c, list):
        return "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    return ""

def trunc(s, n):
    s = s.strip()
    return s if len(s) <= n else s[:n] + f" …[+{len(s)-n} chars]"

def condense(path, a):
    turns, cur_reply, out = [], None, []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try: d = json.loads(line)
            except ValueError: continue
            t = d.get("type")
            if t == "assistant":
                s = text_of(d.get("content"))
                if s.strip(): cur_reply = s
            elif t == "user":
                s = text_of(d.get("content"))
                if d.get("synthetic_reason") or s.startswith("This session is being continued"):
                    if "Summary:" in s or s.startswith("This session is being continued"):
                        if cur_reply: out.append(("A", cur_reply)); cur_reply = None
                        out.append(("S", s))
                    continue
                m = re.search(r"<user_query>\s*(.*?)\s*</user_query>", s, re.S)
                if not m: continue
                if cur_reply: out.append(("A", cur_reply)); cur_reply = None
                out.append(("U", m.group(1)))
    if cur_reply: out.append(("A", cur_reply))
    return out

def main():
    a = args()
    os.makedirs(a.out, exist_ok=True)
    sp = os.path.join(a.out, ".state.json")
    state = {} if a.force or not os.path.exists(sp) else json.load(open(sp))
    n_new = n_skip = 0; raw = cond = 0
    for enc in sorted(os.listdir(a.sessions)):
        cwd = urllib.parse.unquote(enc)
        sd = os.path.join(a.sessions, enc)
        if not os.path.isdir(sd): continue
        for sid in sorted(os.listdir(sd)):
            ch = os.path.join(sd, sid, "chat_history.jsonl")
            if not os.path.isfile(ch): continue
            try: summ = json.load(open(os.path.join(sd, sid, "summary.json")))
            except Exception: summ = {}
            repo = repo_of(cwd, summ)
            if a.repo and repo not in a.repo: continue
            st = os.stat(ch)
            upd = summ.get("updated_at") or datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat()
            if a.since and upd[:10] < a.since: continue
            key = f"{enc}/{sid}"
            if state.get(key, {}).get("mtime") == st.st_mtime and not a.force:
                n_skip += 1; continue
            items = condense(ch, a)
            created = (summ.get("created_at") or upd)[:16]
            lines = [f"# {summ.get('session_summary') or sid}", f"- session: {sid}", f"- repo: {repo}", f"- cwd: {cwd}",
                     f"- dates: {created} → {upd[:16]} UTC", f"- model: {summ.get('current_model_id','?')}", ""]
            lim = {"U": a.max_user, "A": a.max_reply, "S": a.max_summary}
            hdr = {"U": "## USER", "A": "**Assistant:**", "S": "## [compaction summary]"}
            for k, s in items: lines += [hdr[k], trunc(s, lim[k]), ""]
            od = os.path.join(a.out, repo); os.makedirs(od, exist_ok=True)
            op = os.path.join(od, f"{created[:10]}_{sid}.md")
            open(op, "w").write("\n".join(lines))
            raw += st.st_size; cond += os.path.getsize(op)
            state[key] = {"mtime": st.st_mtime, "repo": repo, "out": op}
            n_new += 1
    json.dump(state, open(sp, "w"), indent=0)
    print(f"processed {n_new}, unchanged {n_skip}; chat_history {raw/1e6:.1f} MB -> condensed {cond/1e6:.2f} MB; out={a.out}")

if __name__ == "__main__":
    main()
