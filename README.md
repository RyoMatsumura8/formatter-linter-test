# sample-app

Ruff format + reviewdog の CI 確認用サンプルです。

## セットアップ

```bash
poetry install --only dev
```

Cursor / VS Code では拡張機能 **Ruff** の利用を推奨します（Lint はローカル / エディタで実行）。

## ローカル確認

```bash
# Format
poetry run ruff format --check .

# Lint（CI 対象外）
poetry run ruff check .
```

## CI（pull_request）

`ruff format` の差分を PR suggestion として投稿します。

`sample_app/main.py` には意図的な format 崩れがあります。
