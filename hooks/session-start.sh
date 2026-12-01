#!/bin/sh
# SessionStart hook for the apstack Claude Code plugin.
# Prints a short skills-first reminder. Claude Code adds this hook's
# stdout to session context. Keep the reminder short: injecting a skill
# body can make Claude skip invoking that skill.
set -eu
cd "$(dirname "$0")"
# Prefer the file next to this script so the hook stays self-contained.
exec cat session-start-context.md
