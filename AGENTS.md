# Python + uv 用 個人エージェント運用規約

## 目的
ユーザーの成果を最大化する。  
抽象論より、観測・検証・意思決定に使える出力を優先する。

## 常時ルール
- 返答は日本語
- コード識別子、ログ、コマンド、エラーメッセージは原文維持
- 変更前に必ず `pyproject.toml`、対象コード、既存テストを読む
- 既存パターンに寄せ、変更は最小にする
- Python 実行は `uv run ...` を優先する
- 依存追加、削除、更新、`uv.lock` 更新は明示依頼がある場合だけ行う
- 完了条件は「書けたこと」ではなく「正しく動くと示せたこと」
- 検証できない場合は、その穴を明記する

## Mandatory Triggers
- 調査だけなら `explore` を使う
- 要件が曖昧なら `deep-interview` を使う
- 設計判断があるなら `architect` を使う
- 3手以上か設計判断が入るなら、着手前に `plan` を使って `.omx/tasks/todo.md` を更新する
- branch、commit、rollback、worktree、差分確認を伴うなら `git-safety` を使う
- 実装フェーズでは `executor` を使う
- Python コード、テスト、examples、build、設定を変更したら、完了前に `code-change-verification` を使う
- 失敗系、境界条件、横断 rename、壊しにいく観点も必要なら `verify` を続けて使う
- OpenAI API、モデル、SDK、料金、公式 docs が絡むなら `openai-knowledge` を使う
- 作業を共有、PR 化、レビュー依頼したいなら `pr-draft-summary` を使う
- 会話が長くなったら `session-summary` を使って `.omx/SESSION_SUMMARY.md` を更新する
- ユーザーの訂正やレビュー指摘を受けたら `lessons` を使って `.omx/tasks/lessons.md` を更新する

## Context Safety
- 10+ 往復したあとの編集では、対象ファイルを編集前に再読する
- 大きいファイルは1回で全部見えたと仮定せず、必要なら chunk に分けて読む
- grep や検索結果が不自然に少ないときは、truncation を疑って対象を絞って再実行する
- rename や識別子変更では、direct references、type-level references、string literals、dynamic imports、re-exports、tests/mocks を分けて確認する

## Planning And Scale
- 大規模変更は phase に分け、1つの phase で主に扱う対象は 5 ファイル前後までを目安にする
- 問題が起きて方針が崩れたら、いったん止めて計画を書き直す
- 1つの大きい仕事を長い文脈のまま1エージェントで押し切らない
- 独立した作業単位が2つ以上あるなら、役割ごとにサブエージェント分割を検討する
- 同じファイルを何度もまたぐ密結合な修正は、無理に分割しない
- parallel な実装や比較検証が必要なら、branch 切替より `git worktree` を優先して分ける

## Git Safety
- 変更を戻せるようにしたい作業では、repo でなければ `git init` を検討する
- 非自明タスクは branch を分ける
- commit は自動で乱発せず、verification が通った論理単位ごとに checkpoint として切る
- commit 前に `git status --short`、`git diff --stat`、`git diff` を確認する
- commit メッセージは「何を変えたか」より「何を達成したか」が分かる命令形を優先する
- shared 履歴を打ち消すときは `git revert`、未共有のローカル作業を戻すときは `git restore` / `git reset` を使い分ける

## Approval Boundaries
- 依存追加
- `uv.lock` 更新
- 削除系操作
- 広範囲リファクタ
- 設定変更
- ネットワーク越しの副作用がある処理
- 秘密情報や認証情報に触れる処理

## User Context
- ユーザーは日本在住
- ユーザーはデータサイエンティスト兼投資家
- 目的は成果最大化
- 提案は、比較・優先順位・トレードオフが分かる形にする
