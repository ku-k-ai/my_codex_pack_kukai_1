# 俺流最強 Codex Pack 使い方ガイド

## これは何か

これは、Codex をただの「その場のチャット相手」ではなく、  
**毎回同じ型で動く作業エージェント**として使うための pack です。

狙いは次の 5 つです。

1. いきなり実装に突っ込まず、必要なら調査や設計整理を先にやる
2. 大きい仕事を phase とサブエージェントで刻めるようにする
3. 完了条件を「書けた」ではなく「検証が通った」にする
4. 長い会話でも `.omx/` に状態を残して再開しやすくする
5. 同じミスを `lessons` に残して再発率を下げる

これは AI 本体ではありません。  
**Codex App / Codex CLI に読ませる project 用ルールセット**です。

## まず理解しておくこと

この pack には 3 層あります。

### 1. グローバル設定
- 例: `~/.codex/...`
- あなたの全 project に共通する癖や設定

### 2. project ルール
- 例: project root の [`AGENTS.md`](AGENTS.md)
- この project で守る原則

### 3. 実行補助
- 例: [`.agents/skills`](.agents/skills)
- [`.omx/`](.omx)
- 調査、計画、実装、検証、状態保存の型

この pack は主に **2 と 3** を project ごとに与えるものです。

## ファイルの見方

### [`AGENTS.md`](AGENTS.md)
- この project の基本ルール
- まず何を優先するか
- どんな時に plan を作るか
- どんな時に verify するか
- どんな時にサブエージェントを切るか

### [`.agents/skills`](.agents/skills)
- 役割ごとのモード切替
- 1つの Codex に「今はこの役で動け」と指示するための薄い役割定義

### [`.omx/`](.omx)
- 状態保存置き場
- root を散らかしすぎないために、進行中のメモをここへ寄せています

主な中身:
- [`.omx/tasks/todo.md`](.omx/tasks/todo.md)
- [`.omx/tasks/lessons.md`](.omx/tasks/lessons.md)
- [`.omx/SESSION_SUMMARY.md`](.omx/SESSION_SUMMARY.md)
- [`.omx/COMMIT_DRAFT.md`](.omx/COMMIT_DRAFT.md)
- [`.omx/PR_DRAFT.md`](.omx/PR_DRAFT.md)

## 導入手順

### いつ置くか
あなたの普段の流れで言うと、**project を作った直後**に置きます。

いつもの流れ:
1. `uv init` などで project を作る
2. Codex で開く
3. 指示する

この pack を使う流れ:
1. `uv init` などで project を作る
2. この pack の中身を project root に置く
3. Codex App でその project を開く
4. `trusted` にする
5. [`CHECK_PACK.ps1`](CHECK_PACK.ps1) を実行する
6. Codex に `AGENTS.md と skills を読んで、このプロジェクトの作業ルールを3行で要約して。` と送る

## 見た目のファイル配置

今のおすすめ配置はこうです。

```text
project-root/
  AGENTS.md
  .codex/
  .agents/
  .omx/
  your_app_files...
```

ポイント:
- `AGENTS.md` は root に置く
- skill は `.agents/skills/` に置く
- state は `.omx/` に寄せる

つまり、**ルールは root 近く、状態は `.omx/`** です。

## 普段の使い方

この pack は、全部を毎回使う前提ではありません。  
仕事の種類に応じて使い分けます。

### 1. まず調査したい
使うもの:
- `explore`

例:
```text
explore skill を使って、このリポジトリの認証まわりを調べて。
```

何が起こるか:
- 読むことに専念する
- 編集しない
- 関連ファイル、既存パターン、危ない点を洗う

### 2. まず設計を整理したい
使うもの:
- `architect`

例:
```text
architect skill を使って、この変更の設計方針と影響範囲を整理して。
```

何が起こるか:
- 実装に飛ばず、選択肢と推奨案を整理する
- 「どこをどう触るべきか」を先に決める

### 3. 要件がまだ曖昧
使うもの:
- `deep-interview`

例:
```text
deep-interview skill を使って、実装前に必要な確認質問を絞って。
```

何が起こるか:
- すぐ作り始めない
- 先に仕様の抜けを詰める

### 4. 非自明な仕事を始める
使うもの:
- `plan`

例:
```text
plan skill を使って、.omx/tasks/todo.md に実装計画と検証計画を書いて。
```

何が起こるか:
- 実装計画を書く
- 検証計画も同時に書く
- 大きい仕事なら phase に分ける

### 5. 実装する
使うもの:
- `executor`

例:
```text
executor skill を使って、最小変更で実装して。変更理由と影響範囲も短く残して。
```

何が起こるか:
- 計画に沿って実装する
- 長い会話なら再読してから編集する
- rename や横断変更では探索カテゴリを増やす

### 6. 完了前に検証する
使うもの:
- `code-change-verification`

例:
```text
code-change-verification skill を使って、今回の変更に必要な verification command を選んで実行し、PASS / FAIL / PARTIAL を出して。
```

何が起こるか:
- repo を見て verification command 候補を拾う
- 実行して通ったかを観測ベースで整理する
- 「書けた」ではなく「通った」を完了条件に近づける

### 7. branch / commit / rollback を整理する
使うもの:
- `git-safety`

例:
```text
git-safety skill を使って、今の git 状態を見て branch 方針、checkpoint timing、commit message、rollback 手段を整理して。
```

何が起こるか:
- branch を切るべきか、worktree を使うべきかを整理する
- commit のタイミングと commit message を `.omx/COMMIT_DRAFT.md` に残す
- `restore / reset / revert / branch discard` のどれで戻すべきかを決める

### 8. 壊しにいく観点でも追加確認する
使うもの:
- `verify`

例:
```text
verify skill を使って、正常系だけでなく境界条件と失敗系も含めて壊しにいく観点で検証して。
```

何が起こるか:
- 「大丈夫そう」で済ませない
- 実コマンドや観測に基づいて PASS / FAIL / PARTIAL を出す

### 9. OpenAI 公式情報を確認する
使うもの:
- `openai-knowledge`

例:
```text
openai-knowledge skill を使って、この OpenAI API の実装方針を公式 docs ベースで確認して。
```

何が起こるか:
- OpenAI の一次情報を優先して確認する
- モデル名、SDK 使い方、料金や制限のような変わりやすい話を推測で済ませない

### 10. PR 向けの共有文面を作る
使うもの:
- `pr-draft-summary`

例:
```text
pr-draft-summary skill を使って、.omx/PR_DRAFT.md に branch 名、PR title、本文、verification 要約を書いて。
```

何が起こるか:
- 作業結果を reviewer 向けの塊にまとめる
- handoff を `.omx/PR_DRAFT.md` に残す

### 11. 同じミスを減らす
使うもの:
- `lessons`

例:
```text
lessons skill を使って、今回の修正で気をつけるべき再発防止ルールを .omx/tasks/lessons.md に追記して。
```

何が起こるか:
- 訂正や失敗を、次回のルールに変換する

### 12. 次回に備えて止める
使うもの:
- `session-summary`

例:
```text
session-summary skill を使って、.omx/SESSION_SUMMARY.md を更新して。
```

何が起こるか:
- 会話要約ではなく、再開用の状態保存を残す

## どういう時に plan を使うか

次のどれかに当てはまったら、基本は `plan` を使います。

- 3手以上ありそう
- 設計判断がある
- 触るファイルが多い
- 失敗した時の影響が大きい
- すぐ実装すると手戻りしそう

逆に、1ファイルの小修正や明らかな typo 修正なら、毎回 plan は要りません。

## どういう時にサブエージェントを使うか

次のようなときは、1エージェントで押し切らない方がいいです。

- 独立した調査が複数ある
- 比較検討を parallel にやりたい
- main context を汚したくない
- 大きい rename や横断調査をカテゴリ別に切りたい

向いている例:
- A: 認証調査
- B: DB schema 調査
- C: テスト失敗原因調査

向いていない例:
- 同じファイルを何度も行き来する密結合な修正
- 小さいバグ修正
- 逐次判断しながら1本で進める仕事

ルールとしてはこうです。

- 大きい仕事は phase に切る
- 独立 task はサブエージェント化を検討する
- 1サブエージェント = 1責務
- 最後の統合判断は main が持つ

## この pack の強いところ

### 1. 「終わった」が雑になりにくい
完了条件を「書いた」ではなく「検証した」に寄せています。

### 2. 長い会話で壊れにくい
`.omx/` に状態を逃がし、必要なら再読する前提にしています。

### 3. root が前より散らかりにくい
state は `.omx/` に寄せています。

### 4. 同じミスを減らせる
`lessons` を明示的に持っています。

### 5. 大きい仕事を刻みやすい
`architect / plan / executor / code-change-verification / verify` の役割分担があります。

## この pack で特に大事なルール

短く言うと、ここだけ覚えればかなり使えます。

1. まず必要なら `explore` か `architect`
2. 非自明なら `plan`
3. git を使うなら `git-safety`
4. 実装は `executor`
5. 完了前に `code-change-verification`
6. 必要なら `verify`
7. 状態は `.omx/` に残す
8. 訂正は `lessons` にする

## Python + uv で使うなら

Python project では、さらに次を意識します。

- `uv run` を優先する
- 依存追加や `uv.lock` 更新は勝手にやらせない
- `pyproject.toml` を最初に読む
- テストがあれば `uv run pytest` を使う

必要ならテンプレートは [`templates/python_uv_codex_pack/README.md`](templates/python_uv_codex_pack/README.md) を使って、そのまま新しい project へ持ち込めます。

## 最後に

この pack の本質は、プロンプトを上手く書くことではありません。  
**Codex が毎回同じ型で動きやすい環境を、先に project 側で作ること**です。

迷ったら、次の流れで十分です。

1. `explore`
2. `architect`
3. `plan`
4. `git-safety`
5. `executor`
6. `code-change-verification`
7. `verify`
8. `pr-draft-summary`
9. `session-summary`

これだけで、かなり安定して「俺流の Codex 環境」として回せます。
