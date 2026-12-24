#!/bin/sh
# Install the free-video Agent Skill into Claude Code / Codex skill dirs
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
for d in "$HOME/.claude/skills/free-video" "$HOME/.codex/skills/free-video"; do
  mkdir -p "$d"; cp "$SRC/SKILL.md" "$d/SKILL.md"; echo "installed -> $d"
done
echo "Done. Ask your agent: 用免费额度帮我生成一条视频"
