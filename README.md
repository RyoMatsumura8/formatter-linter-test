# sample-app

Ruff + reviewdog の CI 確認用サンプルです。

## セットアップ

```bash
poetry install --only dev
```

## ローカルで Lint / Format 確認

```bash
poetry run ruff check .
poetry run ruff format --check .
```

`sample_app/main.py` には意図的な違反が入っています。PR を開けると:

- **Ruff Lint** … 行コメントで指摘
- **Ruff Format** … 差分が suggestion として付き、Commit suggestion で適用できる
