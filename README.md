# sample-app

Ruff / TFLint + reviewdog の CI 確認用サンプルです。

## セットアップ

```bash
poetry install --only dev
```

Cursor / VS Code では拡張機能 **Ruff** の利用を推奨します。

## ローカル確認

```bash
# Python
poetry run ruff check .
poetry run ruff format --check .

# Terraform
tflint --chdir=terraform --init
tflint --chdir=terraform
terraform fmt -check -recursive
```

## CI（pull_request）

| Workflow | 内容 |
|---|---|
| `lint.yml` | Ruff / TFLint の指摘を PR 行コメントで投稿（fail しない） |
| `format.yml` | Ruff format / `terraform fmt` の差分を suggestion で投稿 |

意図的な違反:
- `sample_app/main.py` … Python Lint / Format
- `terraform/main.tf` … TFLint / fmt（設定は `terraform/.tflint.hcl`）
