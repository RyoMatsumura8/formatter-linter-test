# sample-app

Ruff + reviewdog の CI 確認用サンプルです。

## セットアップ

```bash
poetry install --only dev
```

Cursor / VS Code では拡張機能 **Ruff** の利用を推奨します。

## ローカル確認

```bash
poetry run ruff check .
poetry run ruff format --check .
```

## CI（pull_request）

| Workflow | 内容 |
|---|---|
| `lint.yml` | `ruff check` の指摘を PR 行コメントで投稿（fail しない） |
| `format.yml` | `ruff format` の差分を PR suggestion で投稿 |

`sample_app/main.py` には意図的な Lint / Format 違反があります。
