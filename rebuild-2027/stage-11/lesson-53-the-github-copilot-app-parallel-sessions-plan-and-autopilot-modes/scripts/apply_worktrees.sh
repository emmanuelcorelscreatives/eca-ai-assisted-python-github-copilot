#!/usr/bin/env bash
set -e
for wt in emmanuelcorelscreatives-silver-guide emmanuelcorelscreatives-cautious-couscous emmanuelcorelscreatives-urban-sniffle; do
  git -C ~/.copilot/copilot-worktrees/teamlunch_l53/"$wt" diff | git apply
done
git status --short
