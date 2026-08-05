# sample-app

Ruff format + reviewdog の CI 確認用サンプルです。

## セットアップ

```bash
poetry install --only dev
```

## ローカル確認

```bash
# Format（CI 対象）
poetry run ruff format --check .

# Lint（ローカル任意。CI には含めない）
poetry run ruff check .
```

`sample_app/main.py` には意図的な format 崩れがあります。PR では suggestion として付き、Commit suggestion で適用できます。
