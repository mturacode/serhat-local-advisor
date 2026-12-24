# Hypothesis review: permission denied after a sudo build

A teammate describes a theory, not a file and a stack trace. The intake pins the question; the answer follows the Hypothesis review shape.

```bash
$ python3 scripts/workbench.py advise-intake \
  --question "Is permission denied on image writes caused by a root-owned .next while PM2 runs as havas?" \
  --context "Next.js built with sudo (root); PM2 now runs as havas, possibly restored at boot; earlier deploys ran everything as root" \
  --constraint "No access to the server from this conversation" \
  --mode hypothesis
```

```json
{
  "status": "OK",
  "artifact": ".local-workbench/advisory_intake.json",
  "policy": "CONVERSATION_FIRST: Do not scan local files unless requires_repo_inspection=true and the user named a target path or error.",
  "intake": {
    "question": "Is permission denied on image writes caused by a root-owned .next while PM2 runs as havas?",
    "context_summary": "Next.js built with sudo (root); PM2 now runs as havas, possibly restored at boot; earlier deploys ran everything as root",
    "constraints": [
      "No access to the server from this conversation"
    ],
    "non_goals": [],
    "mode": "hypothesis",
    "requires_repo_inspection": false,
    "created_at": "2026-11-12T12:00:00Z"
  }
}
```

## The answer that follows

**Verdict: very likely right (Medium), not yet proven.** A root-owned `.next` and a PM2 process running as `havas` produce exactly this: Next.js writes its caches under `.next/cache` at runtime, and a non-root user cannot write into root-owned directories. The theory only lacks the error line.

**Deciding evidence.** Run `pm2 logs --err --lines 100` and look for `EACCES`. If the path in the error is under `.next/`, the theory is confirmed. If it points elsewhere (an upload directory, a log file), the theory is wrong for this error.

**Checks.**
- `find .next ! -user havas | head` : any output means root-owned files exist inside the build.
- `ps -o user= -p $(pm2 pid <app>)` : confirms which user runs the process.
- `ps aux | grep -i pm2` and `systemctl list-units 'pm2*'` : shows whether a boot-time unit for `havas` exists and whether a second, root-owned PM2 daemon is running.

**Fix.** Now: `sudo chown -R havas:havas <app>/.next`, then restart PM2 as `havas`. Lasting: build as the runtime user (`sudo -u havas npm run build`) and remove `sudo` from the deploy steps, so the owner never drifts again.

**What the theory missed.** PM2 keeps one daemon per user. `sudo pm2 ...` starts a separate root daemon with its own process list, so two copies of the app can compete for one port. "PM2 came up as havas by itself" is plausible: `pm2 startup` generates a systemd unit `pm2-<user>`, and `pm2 save` plus `pm2 resurrect` bring the saved list back at boot for that user.

**Verified / unverified.** Verified in the PM2 startup documentation: `pm2 startup` generates a systemd service per user, `pm2 save` / `pm2 resurrect` restore the saved list. Unverified (general experience, no source opened): that the image cache lives under `.next/cache/images`, and that Next.js raises EACCES when the cache path is not writable. The first command above settles both.

Confidence: Medium. It becomes High when the log shows an `EACCES` path under `.next/`.
