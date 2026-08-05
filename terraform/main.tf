# 意図的な違反あり（TFLint / terraform fmt 確認用）

provider "aws" {
  region="ap-northeast-1"
}

# terraform_naming_convention: リソース名は snake_case
resource "aws_instance" "WebServer" {
ami           = "ami-0abcdef1234567890"
  instance_type="t2.micro"
}
