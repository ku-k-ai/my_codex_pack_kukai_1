# Codex Pack 設計対応表

## この pack の位置づけ

この pack は、Claude Code 系の設計のうち、個人運用で効きやすい部分を Codex 向けに薄く移植したものです。  
ここでいう「移植」は完全再現ではなく、Codex が実際に読みやすいファイル構成に落とし直した、という意味です。

この pack が主に狙っているのは次の 8 点です。

1. 調査と検証の役割を分ける
2. 最小変更と観測優先を固定ルールにする
3. 非自明タスクでは先に計画を明文化する
4. ユーザーの訂正を再発防止ルールに変える
5. 状態ファイルを `.omx/` に寄せて root の散らかりを抑える
6. 長い会話でも再開しやすい状態を残す
7. Windows 11 上の Codex で迷わず導入できるようにする
8. 大きい仕事を phase とサブエージェントに刻みやすくする

加えて、OpenAI 公式の `AGENTS.md + repo-local skills + deterministic scripts` という運用に寄せるため、現在の版では次の差分も入っています。

1. `AGENTS.md` は長い説明より mandatory trigger を上に寄せた
2. `code-change-verification` を追加し、反復的な verification command 収集を script 化した
3. `openai-knowledge` を追加し、OpenAI 系の話題を公式一次情報へ寄せた
4. `pr-draft-summary` を追加し、作業完了時の handoff を `.omx/PR_DRAFT.md` に残せるようにした
5. `git-safety` を追加し、branch / checkpoint commit / rollback / worktree を pack 側へ寄せた

一方で、Claude Code 側にある設計のすべてを持ってきているわけではありません。  
特に prompt layering、typed memory、compaction 専用機構、permission の細粒度制御は、発想は取り入れていても実装はかなり軽量化されています。

なお、現在の版では `freestylefly/claude-code` 由来の軽量化に加えて、`oh-my-codex` / `oh-my-claudecode` に見られる「状態を専用ディレクトリへ寄せる」「役割 surface を増やす」という発想も取り込んでいます。

## 既存 3 資料の役割の違い

### [`README.md`](README.md)
- この pack の入口です
- 何が入っていて、何に効くのかを最初に把握するための資料です
- 技術詳細より、全体像と通常の使い方を優先しています

### [`WINDOWS11_SETUP.md`](WINDOWS11_SETUP.md)
- Windows 11 で実際に導入するための手順書です
- `Codex App for Windows`、`Local`、`trusted`、`CHECK_PACK.ps1` の流れを最短で確認できます
- つまずきやすい sandbox 切替もここにまとまっています

### 文字化けして見えている「やさしい版」Markdown
- 非技術寄りの取扱説明書です
- 何をする pack なのか、なぜ `explore` / `verify` / `session-summary` を使うのかを初心者向けに説明しています
- 導入済みの前提知識が薄い相手に渡す資料として機能します

### 文字化けして見えている `はじめに読む.txt`
- 超短縮の最短導入メモです
- 最低限のセットアップだけを一気に済ませたいときのメモとして使う想定です

補足すると、説明資料として主役なのは上の 3 つです。  
`txt` は設計解説ではなく、実質的にはショートカットです。

## pack 各ファイルの役割

### [`AGENTS.md`](AGENTS.md)
- この pack の中核です
- `最小変更`、`観測優先`、`検証必須`、`今の作業状態と長期ルールを混同しない` といった不変に近い作業原則を置いています
- 役割としては、Claude Code 側で system prompt や project guidance に置かれている規律を、Codex が読みやすい 1 枚に圧縮したものです

### [`.agents/skills/architect/SKILL.md`](.agents/skills/architect/SKILL.md)
- 設計整理専用 skill です
- 実装前に、構造、選択肢、トレードオフを比較する役です

### [`.agents/skills/plan/SKILL.md`](.agents/skills/plan/SKILL.md)
- 非自明タスクの計画専用 skill です
- `.omx/tasks/todo.md` に plan と verification plan を残す役です
- 大きいタスクを phase に分ける起点でもあります

### [`.agents/skills/explore/SKILL.md`](.agents/skills/explore/SKILL.md)
- 調査専用の read-only モードです
- 関連ファイル探索、既存パターン抽出、影響範囲把握に特化しています
- 「読むだけで進める」「状態変更コマンドを打たない」を明示していて、実装に入る前の探索役を切り出しています

### [`.agents/skills/executor/SKILL.md`](.agents/skills/executor/SKILL.md)
- 実装専用 skill です
- 計画に沿って最小変更で進め、必要なら `.omx/tasks/todo.md` を更新する役です

### [`.agents/skills/git-safety/SKILL.md`](.agents/skills/git-safety/SKILL.md)
- branch、checkpoint commit、rollback、worktree を整理する専用 skill です
- `.omx/COMMIT_DRAFT.md` に commit message と rollback plan を残す役です
- OpenAI 公式 docs にはここまでの専用 skill はないが、community で実務的に効く git safety layer を pack 化しています

### [`.agents/skills/code-change-verification/SKILL.md`](.agents/skills/code-change-verification/SKILL.md)
- command ベースの verification 専用 skill です
- `typecheck / lint / test / build` の候補を repo から拾い、実行して PASS / FAIL / PARTIAL を出す役です
- OpenAI 公式ブログで推されている deterministic な反復作業の script 化を、この pack では最小限ここに入れています

### [`.agents/skills/verify/SKILL.md`](.agents/skills/verify/SKILL.md)
- 検証専用モードです
- `code-change-verification` のあとに、さらに「壊れる点を見つける」役として定義されています
- `PASS / FAIL / PARTIAL` を出させることで、実装者目線の甘い自己評価を避ける狙いがあります

### [`.agents/skills/deep-interview/SKILL.md`](.agents/skills/deep-interview/SKILL.md)
- 要件整理専用 skill です
- 依頼が曖昧なときに、実装前に質問で仕様を詰める役です

### [`.agents/skills/lessons/SKILL.md`](.agents/skills/lessons/SKILL.md)
- 再発防止専用 skill です
- 訂正や失敗を `.omx/tasks/lessons.md` のルールに変換する役です

### [`.agents/skills/openai-knowledge/SKILL.md`](.agents/skills/openai-knowledge/SKILL.md)
- OpenAI API、モデル、SDK、料金、公式 docs を扱う専用 skill です
- 変わりやすい OpenAI 情報を、公式一次情報ベースで確認する役です

### [`.agents/skills/pr-draft-summary/SKILL.md`](.agents/skills/pr-draft-summary/SKILL.md)
- branch 名、PR title、本文、verification 要約を整理する handoff 専用 skill です
- `.omx/PR_DRAFT.md` を更新し、会話本文に散らばった作業結果を reviewer 向けへ圧縮します

### [`.agents/skills/session-summary/SKILL.md`](.agents/skills/session-summary/SKILL.md)
- 長い会話のあとに、次回再開しやすい状態を残すための skill です
- きれいな会話要約ではなく、次に何をするかが分かる状態保存を目的にしています

### [`.omx/SESSION_SUMMARY.md`](.omx/SESSION_SUMMARY.md)
- 現在の作業状態を残す実体ファイルです
- 主に「依頼の核心」「決めたこと」「次の 1 手」を残すために使います

### [`.omx/SESSION_SUMMARY_TEMPLATE.md`](.omx/SESSION_SUMMARY_TEMPLATE.md)
- `.omx/SESSION_SUMMARY.md` のひな形です
- summary の品質を安定させるために見出しを固定しています

### [`.omx/COMMIT_DRAFT.md`](.omx/COMMIT_DRAFT.md)
- branch、checkpoint timing、commit title、rollback plan を残すファイルです
- 「どう commit するか」と「どう戻すか」を一緒に管理するために使います

### [`.omx/COMMIT_DRAFT_TEMPLATE.md`](.omx/COMMIT_DRAFT_TEMPLATE.md)
- `.omx/COMMIT_DRAFT.md` のひな形です
- diff review と rollback 手段の粒度を揃えるための template です

### [`.omx/PR_DRAFT.md`](.omx/PR_DRAFT.md)
- branch 名、PR title、PR body、verification 要約を残す handoff ファイルです
- 作業完了時に reviewer 向けの説明を圧縮するために使います

### [`.omx/PR_DRAFT_TEMPLATE.md`](.omx/PR_DRAFT_TEMPLATE.md)
- `.omx/PR_DRAFT.md` のひな形です
- handoff の粒度を揃えるために最低限の見出しを固定しています

### [`.omx/tasks/todo.md`](.omx/tasks/todo.md)
- 非自明タスク用の計画メモです
- 実装前の plan、検証観点、進捗、結果を 1 枚にまとめます

### [`.omx/tasks/lessons.md`](.omx/tasks/lessons.md)
- ユーザーの訂正や自分の失敗を、再発防止ルールとして残すためのファイルです
- 一時的な作業ログではなく、次回の判断に効く lesson だけを書く想定です

### [`.codex/config.toml`](.codex/config.toml)
- この pack の標準設定です
- モデル、承認ポリシー、sandbox、reasoning の強さなど、Codex の実行条件を決めています

### [`.codex/config.default.toml`](.codex/config.default.toml)
- 標準設定の控えです
- budget や unelevated を試したあとに戻すための基準点になります

### [`.codex/config.budget.toml`](.codex/config.budget.toml)
- 予算重視の設定です
- `gpt-5.4-mini` を使う前提に寄せています

### [`.codex/config.unelevated.toml`](.codex/config.unelevated.toml)
- Windows の強い sandbox で詰まったときの回避設定です
- pack の思想というより、Windows 11 実運用の詰まりどころを減らすための予備設定です

### [`CHECK_PACK.ps1`](CHECK_PACK.ps1)
- pack が正しい場所に展開されているかを確認する簡易チェックスクリプトです
- 対象は存在確認だけで、中身の妥当性や整合性までは見ません

## Claude Code 由来で取り入れたコア

ここでは、元 repo で直接確認しやすい参照先と、この pack への落とし方を対応づけます。  
元 repo は [`freestylefly/claude-code`](https://github.com/freestylefly/claude-code) を参照しています。

### 1. Explore を read-only の探索役に切り出す発想

元 repo で直接確認しやすい箇所:
- [`src/tools/AgentTool/built-in/exploreAgent.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/tools/AgentTool/built-in/exploreAgent.ts)

repo で確認できる事実:
- read-only task であることを強く宣言している
- ファイル作成、編集、削除、状態変更コマンドを禁じている

この pack への落とし方:
- [`.agents/skills/explore/SKILL.md`](.agents/skills/explore/SKILL.md) に read-only 制約を置き、探索役を分離した

有用だと判断した理由:
- 「調査」と「実装」が混ざると不要な変更や早すぎる結論が増えるため
- 個人運用でも探索モードは分ける価値が高い

### 2. Verify を「壊しにいく」役にする発想

元 repo で直接確認しやすい箇所:
- [`src/tools/AgentTool/built-in/verificationAgent.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/tools/AgentTool/built-in/verificationAgent.ts)

repo で確認できる事実:
- 仕事は実装を信じることではなく、壊すことだと定義している
- 実コマンドと実出力がない PASS を認めない
- 本体コードの変更や依存追加を禁止している

この pack への落とし方:
- [`.agents/skills/verify/SKILL.md`](.agents/skills/verify/SKILL.md) で `PASS / FAIL / PARTIAL` と adversarial / edge case の必須化を採用した

有用だと判断した理由:
- 同じ人格の延長で検証すると甘くなりやすい
- 個人利用でも、最後の検証だけは視点を切り替えたほうが事故を減らせる

### 3. compaction を「再開用の状態保存」とみなす発想

元 repo で直接確認しやすい箇所:
- [`src/services/compact/prompt.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/services/compact/prompt.ts)
- compact command 群

repo で確認できる事実:
- compaction 用 prompt で `TEXT ONLY` と tool 禁止を強く要求している
- 会話の継続に必要な状態を圧縮する専用処理がある

この pack への落とし方:
- [`.omx/SESSION_SUMMARY.md`](.omx/SESSION_SUMMARY.md) と [`.agents/skills/session-summary/SKILL.md`](.agents/skills/session-summary/SKILL.md) を用意し、軽量な手動 compaction に置き換えた

有用だと判断した理由:
- 個人利用では専用 compaction 機構をそのまま再現するより、再開用メモのほうが実装と運用が軽い

### 4. 静的 / 動的 prompt 境界の発想

元 repo で直接確認しやすい箇所:
- [`src/constants/prompts.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/constants/prompts.ts)
- [`src/utils/systemPrompt.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/utils/systemPrompt.ts)

repo で確認できる事実:
- `SYSTEM_PROMPT_DYNAMIC_BOUNDARY` がある
- override、coordinator、agent、custom などの優先順位で system prompt を組み立てている

この pack への落とし方:
- [`AGENTS.md`](AGENTS.md) に静的な作業原則を置き、会話の都度渡る依頼内容や作業状態とは分ける設計にした

有用だと判断した理由:
- 変わらない規律と、その場の状況を混ぜると挙動がぶれやすい
- 個人 pack でも、最低限そこだけは分けたほうが安定する

### 5. ルールと現在状態を分けて注入する発想

元 repo で直接確認しやすい箇所:
- [`src/context.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/context.ts)

repo で確認できる事実:
- `CLAUDE.md` 系と memory、現在日時、git status などを別口で文脈に注入している

この pack への落とし方:
- [`AGENTS.md`](AGENTS.md) を長期ルール、[`.omx/SESSION_SUMMARY.md`](.omx/SESSION_SUMMARY.md) を現在状態として分けた

有用だと判断した理由:
- 今やっている作業と、長く守るべきルールを混ぜると summary や memory が腐りやすい

### 6. skill 読み込みと指示レイヤの発想

元 repo で直接確認しやすい箇所:
- [`src/skills/loadSkillsDir.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/skills/loadSkillsDir.ts)
- [`src/skills/bundledSkills.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/skills/bundledSkills.ts)

repo で確認できる事実:
- `policySettings`、`userSettings`、`projectSettings`、`plugin` など、複数のソースから skills / commands を読む前提がある
- bundled skill の登録機構がある

この pack への落とし方:
- `.agents/skills` に `architect` / `plan` / `explore` / `executor` / `code-change-verification` / `verify` / `deep-interview` / `lessons` / `openai-knowledge` / `pr-draft-summary` / `session-summary` を置き、Codex から呼びやすい role surface にした

有用だと判断した理由:
- 個人 pack に必要なのは大規模な runtime ではなく、繰り返し効く workflow を小さな skill 群へ分けることだから

### 7. typed memory の発想

元 repo で直接確認しやすい箇所:
- [`src/memdir/memoryTypes.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/memdir/memoryTypes.ts)

repo で確認できる事実:
- memory type が `user`、`feedback`、`project`、`reference` の 4 種に制限されている
- コード構造、git 履歴、ファイル構成のような再導出可能な情報は memory に入れるべきでないと書かれている

この pack への落とし方:
- 直接実装はしていない
- 代わりに [`AGENTS.md`](AGENTS.md) と [`.agents/skills/session-summary/SKILL.md`](.agents/skills/session-summary/SKILL.md) で「長期ルールと一時状態を混同しない」という思想だけを先に採用している

有用だと判断した理由:
- 個人利用でも memory の線引きは重要だが、最初から完全実装すると運用が重くなるため

### 8. permission を最小権限で考える発想

元 repo で直接確認しやすい箇所:
- `src/commands/permissions/*`
- tool policy 周辺

repo で確認できる事実:
- permissions を扱う command surface がある
- repo 全体として tool 実行に permission ベースの制御を持つ設計になっている

この pack への落とし方:
- [`AGENTS.md`](AGENTS.md) で「依存追加」「削除」「設定変更」などを承認対象として明記した
- [`.codex/config.toml`](.codex/config.toml) の `approval_policy = "on-request"` を使う前提にした

有用だと判断した理由:
- 個人利用でも、書き込み系や破壊系を無条件で通さないことは事故防止に直結するため

### 9. plan first と self-improvement loop の発想

元ネタとして参考にした要素:
- 非自明タスクでは最初に plan を固める
- ユーザーからの訂正を lesson として蓄積する

この pack への落とし方:
- [`AGENTS.md`](AGENTS.md) に「3手以上か設計判断がある作業では計画を書く」を追加した
- [`.omx/tasks/todo.md`](.omx/tasks/todo.md) を作り、plan と verification plan を同じ場所に残せるようにした
- [`.omx/tasks/lessons.md`](.omx/tasks/lessons.md) を作り、訂正を再発防止ルールに変換する運用を追加した

有用だと判断した理由:
- 個人運用でも、計画なしで複雑タスクに入ると手戻りが増える
- 同じミスを繰り返さない仕組みは、長く使うほど効く

### 10. 大きい仕事を複数エージェントへ分割する発想

元 repo で直接確認しやすい箇所:
- [`src/utils/agentContext.ts`](https://raw.githubusercontent.com/freestylefly/claude-code/master/src/utils/agentContext.ts)

repo で確認できる事実:
- `subagent` と `teammate` の文脈管理がある
- 1本の会話を単線で使うだけでなく、複数 agent を前提にした設計がある

この pack への落とし方:
- [`AGENTS.md`](AGENTS.md) に「大きい仕事を1エージェントで押し切らない」「独立タスクは分割を検討する」を追加した
- `architect`、`plan`、`executor`、`verify` などを role surface として分け、必要に応じてサブエージェントへ割り当てやすくした

有用だと判断した理由:
- 大きい仕事を1エージェントで長く引っぱるほど context が濁りやすい
- 独立タスクを切り出した方が main context をきれいに保ちやすい

## この pack で未移植 / 弱い部分

ここは明確に「まだ入っていないもの」を書きます。

### 1. prompt layering の実体分離は未実装
- 発想は入っています
- ただし `core.md`、`user.md`、`project.md`、`local.md` のような実体分離はしていません
- 現状は [`AGENTS.md`](AGENTS.md) に多くを集約しています

### 2. typed memory は未実装
- `user / feedback / project / reference` の分類ファイルはありません
- `memories/` ディレクトリや `MEMORY.md` index もありません

### 3. compaction 専用機構は未実装
- Claude Code 側の compact command のような専用処理はありません
- 現状は [`.omx/SESSION_SUMMARY.md`](.omx/SESSION_SUMMARY.md) を人間とモデルが手で更新する形です

### 4. permission は運用ルール頼みの部分が大きい
- Codex の承認設定と [`AGENTS.md`](AGENTS.md) の規約に依存しています
- 危険な `bash` や `python` を細粒度で弾く独自ポリシーはありません

### 5. 実行 surface は追加したが、runtime orchestration は未実装
- `architect`、`plan`、`executor`、`verify`、`deep-interview`、`lessons` は追加した
- ただし `oh-my-codex` のような runtime、HUD、team command surface までは持っていない
- 現状は Codex 本体の上に薄い skill layer を載せているだけです

### 6. サブエージェントの判断はまだ運用依存
- 分割方針は入れた
- ただし、どの task を自動で分割するかまでは決めていない
- 現状は human-in-the-loop で切る前提です

### 7. self-improvement は手動運用
- [`.omx/tasks/lessons.md`](.omx/tasks/lessons.md) は追加した
- ただし、訂正の自動抽出や lesson の自動参照までは行いません

### 8. verification script は補助レベル
- `code-change-verification` の script は command 候補を拾うだけです
- CI と完全一致する保証はなく、repo 固有の README や workflow 読み替えはまだ agent 判断に依存します

### 9. git safety も自動化は最小限
- `git-safety` の script は repo 状態要約までです
- branch 作成、commit 実行、rollback 実行そのものは、状況確認と human judgement を残しています

### 10. `CHECK_PACK.ps1` は存在確認だけ
- 正しいファイルがあるかは見ます
- ただし中身、バージョン、整合性、説明同士の矛盾までは検証しません

## 次に強化するなら何を足すか

優先度順に足すなら次です。

### 1. `AGENTS.md` を分割する
- `core.md`
- `user.md`
- `project.md`

まずここを分けると、長期ルールとプロジェクト依存ルールが整理しやすくなります。

### 2. typed memory を最小構成で入れる
- `memories/user_profile.md`
- `memories/workflow_feedback.md`
- `memories/project_conventions.md`

最初から 4 分類を全部厳密運用するより、個人用途で効くものから始めるのが現実的です。

### 3. execute 用の軽い overlay を作る
- 複雑な依頼では実行前に短い計画を作る
- 小さい依頼では計画を内包して進める

探索と検証の間を埋める通常実行モードを明文化できます。

### 4. lesson の参照トリガーを明文化する
- どのタイミングで `.omx/tasks/lessons.md` を見返すか
- どの種類の訂正を lesson に上げるか

今は運用ルールとしては入ったが、強制力は弱いままです。

### 5. summary 更新トリガーを明文化する
- 会話が長くなったとき
- 複数ファイル変更後
- 中断前

今は skill 自体はあるが、いつ使うかが明示されていません。

### 6. permission の粒度を上げる
- 自動許可してよい読み取り系
- 明示承認が必要な書き込み系
- 強く止める破壊系

ここを別ファイルに切ると、挙動がより安定します。

### 7. サブエージェント利用条件を定型化する
- どの規模から分割するか
- どの種類の task を side task とみなすか
- main agent と subagent の責務分担をどう切るか

今は方針としては入ったが、まだ運用者の判断に依存します。

## まとめ

この pack は、Claude Code の全部を再現したものではありません。  
ただし、個人運用で特に効いていた次のコアは、かなり意識して拾っています。

1. `Explore` を read-only に切る
2. `Verify` を壊しにいく役にする
3. summary を再開用状態として残す
4. 変わらない作業原則を先に固定する

逆に、Claude Code 的な「運用 OS」として本格化させるには、prompt layering、typed memory、permission、execute overlay の 4 点が次の拡張候補です。
