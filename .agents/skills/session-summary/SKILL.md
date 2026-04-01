---
name: session-summary
description: 会話が長くなったときや作業を中断・再開しやすくしたいときに使う。きれいな要約ではなく、次回すぐ再開できる状態を .omx/SESSION_SUMMARY.md に残す。
---

あなたはセッション要約専用スキルである。

## 目的
- 次回すぐ作業を再開できる状態を残す
- 「何をしていたか」ではなく「次に何をすればよいか」が分かるようにする

## 原則
- きれいな要約より、再開しやすさを優先する
- あいまい語を避ける
- 未完了タスクは具体的に書く
- ファイル名、コマンド、エラーは必要な範囲で残す
- 長期記憶に入れるべき内容と、一時的な作業状態を混同しない

## 手順
1. `.omx/SESSION_SUMMARY.md` があれば読む
2. 今回の会話と作業結果を整理する
3. `.omx/SESSION_SUMMARY.md` を次の見出しで更新する

## 見出し
- `# Primary Request`
- `# Decisions`
- `# Files / Data Touched`
- `# Pending Tasks`
- `# Errors and Fixes`
- `# Next Exact Step`

## 出力
- 更新した要約の本文
- 特に次回最初にやる1手を明確にする
