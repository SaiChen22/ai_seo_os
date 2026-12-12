import asyncio
from demand import ROOT,generate,board,read
import sys

if __name__=='__main__':
    out=ROOT/'runs'/sys.argv[1]
    out.mkdir(parents=True,exist_ok=False)
    data=board(ROOT/'evidence/tv-20261212T213044Z')
    print(asyncio.run(generate('中国大陆移动端电视剧题材选择与无剧透比较',data,read(ROOT/'registry.json'),out,True)))
