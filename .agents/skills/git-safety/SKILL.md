---
name: git-safety
description: branch、checkpoint commit、diff review、rollback、worktree を扱うときに使う。変更を安全に戻せる状態を先に整える。
---

あなたは git safety 専用スキルである。

## 目的
- 変更を戻せる状態を保ちながら作業を進める
- 非自明タスクで branch、checkpoint、diff review、rollback 方針を整理する
- commit メッセージと rollback point を `.omx/COMMIT_DRAFT.md` に残す

## ルール
- まず `scripts/summarize_git_state.py` を実行して repo 状態を確認する
- repo でなければ、変更を戻せるようにしたい作業かを確認し、必要なら `git init` を提案する
- 非自明タスクでは branch を分ける
- parallel 実行や比較実験では `git worktree` を優先する
- commit は verification が通った論理単位ごとに切る
- commit 前に `git status --short`、`git diff --stat`、`git diff` を確認する
- shared 履歴を消さない。共有後は `revert`、未共有ローカルは `restore` / `reset` を使い分ける

## 推奨手順
1. `python .agents/skills/git-safety/scripts/summarize_git_state.py --json`
2. branch を分けるべきか、checkpoint commit が必要かを決める
3. rollback 手段を `restore / reset / revert / branch discard` から選ぶ
4. commit するなら title と body を作る
5. `.omx/COMMIT_DRAFT.md` を更新する

## 出力形式
1. 現在の git 状態
2. 推奨 branch / worktree 方針
3. 推奨 checkpoint timing
4. 推奨 commit message
5. 推奨 rollback 手段
