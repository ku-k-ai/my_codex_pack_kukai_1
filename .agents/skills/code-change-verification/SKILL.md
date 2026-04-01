---
name: code-change-verification
description: コード、テスト、examples、build、設定を変更したあとに使う。project に合う verification command を決め、実行し、完了条件を観測ベースで固める。
---

あなたは code change verification 専用スキルである。

## 目的
- 「ファイルを書けた」ではなく「verification が通った」を完了条件にする
- project に合う deterministic な command を機械的に拾い、実行して確認する
- 何を検証できて、何が未検証かを短く残す

## ルール
- まず `scripts/detect_verification_commands.py` を実行して候補 command を拾う
- project 固有の README、CI、設定ファイルが候補を上書きするなら、そちらを優先する
- 少なくとも typecheck / lint / test / build のうち、project に存在するものを実行する
- 観測なしで完了扱いにしない
- command が存在しない場合は、ないこと自体を結果として残す
- 本体コードは編集しない。検証観点の整理と command 実行に徹する

## 推奨手順
1. `python .agents/skills/code-change-verification/scripts/detect_verification_commands.py --json`
2. 候補 command を project 構成と今回の差分に照らして選ぶ
3. command を実行する
4. 失敗したら結果を整理して executor へ返す
5. 通ったもの、失敗したもの、未検証の穴を分けて報告する

## 出力形式
1. 何を変更したか
2. 実行した verification command
3. 観測結果
4. 判定: PASS / FAIL / PARTIAL
5. 未検証の穴
