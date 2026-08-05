# sample-app

Ruff + reviewdog の品質チェック用サンプルです。

## セットアップ

```bash
poetry install --only dev
poetry run pre-commit install
```

Cursor / VS Code では拡張機能 **Ruff** の利用を推奨します。

## ローカル確認

```bash
poetry run ruff check .
poetry run ruff format --check .
```

## CI（pull_request）

| Job | 内容 |
|---|---|
| **lint** | `ruff check`（違反があれば fail） |
| **format** | `ruff format` の差分を PR suggestion として投稿 |

`sample_app/main.py` には意図的な format 崩れだけ残してあります。
