# Lessons

このファイルには、ユーザーからの訂正や自分のミスから得た再発防止ルールだけを書く。  
一時的な作業状態や、コードを読めば分かることは書かない。

---

## Entry Template

### Lesson Title
- Date:
- Trigger:
- Mistake:
- Rule:
- Apply when:

---

## Lessons

### Example: 依存追加や lockfile 更新を暗黙にやらない
- Date: YYYY-MM-DD
- Trigger: ユーザーから「依存は勝手に増やさないで」と訂正された
- Mistake: 依存追加や `uv.lock` 更新の影響を確認せず進めた
- Rule: 依存追加、削除、更新、lockfile 変更は明示依頼があるときだけ行う
- Apply when: `uv add`、`uv remove`、依存更新、lockfile の変更
