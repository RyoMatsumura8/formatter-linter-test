# 意図的な違反あり（CI の reviewdog suggestion 確認用）
import sys
import os
from typing import List

import json


def greet( name:str )->str:
    unused=1  # F841: 未使用変数
    message=f"Hello, {name}!"
    return   message


def add( a,b ):
  return a+b


def messy_calc(x,y,z):
    result=x+y*z
    unused_tmp = result * 2
    return   result


if __name__=="__main__":
    print( greet( "world" ) )
    print( add( 1,2 ) )
    print(messy_calc(1,2,3))
