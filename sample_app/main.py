# 意図的な違反あり（CI の reviewdog 確認用）
import sys
import os
from typing import List

import json


def greet(name: str)->str:
    unused = 1  # F841: 未使用変数
    message = f"Hello, {name}!"
    return message


def add(a,b):
    return a+b


if __name__ == "__main__":
    print(greet("world"))
    print(add(1, 2))
