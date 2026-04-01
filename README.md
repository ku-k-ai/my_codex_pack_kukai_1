# Python + uv 用 Codex Pack Template

このフォルダは、`uv` で作った Python プロジェクトにそのまま持ち込める最小テンプレートです。  
想定は次の流れです。

1. `uv init` または `uv init --package` でプロジェクトを作る
2. このフォルダの中身を、そのプロジェクトの root にコピーする
3. Codex App で開いて `trusted` にする
4. `powershell -ExecutionPolicy Bypass -File .\CHECK_PACK.ps1` を実行する
5. Codex に `AGENTS.md と skills を読み、このプロジェクトの作業ルールを3行で要約して。` と送る

## このテンプレートが追加するもの

- `AGENTS.md`
  - Python + uv プロジェクト向けの作業原則
- `.codex/config*.toml`
  - project ごとの Codex 設定
- `.omx/`
  - plan、lessons、session summary、commit draft、PR draft などの状態保存
- `.agents/skills/*`
  - `architect` / `plan` / `explore` / `executor` / `git-safety` / `code-change-verification` / `verify` / `deep-interview` / `lessons` / `openai-knowledge` / `pr-draft-summary` / `session-summary`
- `CHECK_PACK.ps1`
  - 配置確認

## root に置く理由

このテンプレートでは、最終的に project root に以下が置かれる前提です。

- `AGENTS.md`
- `.codex/`
- `.agents/`
- `.omx/`

`AGENTS.md` や `.agents/skills` は、Codex が project ごとのルールとして読みやすい場所に置く必要があります。  
状態ファイルは `.omx/` に寄せ、root の散らかりを少し減らしています。

## Python + uv 向けの考え方

- 依存追加や lockfile 更新は明示的な依頼があるときだけ行う
- コマンド実行は `uv run ...` を優先する
- テストがあるなら `uv run pytest`、ないなら最小の再現コマンドを作って確かめる
- 非自明なタスクでは branch を分け、checkpoint commit と rollback 手段を先に決める
- コード変更後は `code-change-verification` で command ベースの検証を通してから完了扱いにする
- `pyproject.toml`、`uv.lock`、既存 package layout を先に読んでから触る
- バグ修正では、再現、修正、検証を 1 セットで進める
- 要件が曖昧なら `deep-interview`、設計整理なら `architect`、非自明タスクなら `plan`、git safety は `git-safety`、OpenAI 系は `openai-knowledge` を使う
