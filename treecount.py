#!/usr/bin/env python3
"""treecount - Count files by extension in directory tree. Zero deps."""
import sys,os,collections
def main():
    path=sys.argv[1] if len(sys.argv)>1 else '.'
    exts=collections.Counter();total=0
    for r,_,fs in os.walk(path):
        for f in fs:
            ext=os.path.splitext(f)[1].lower() or '(none)'
            exts[ext]+=1;total+=1
    for ext,count in exts.most_common(30):
        pct=count/total*100
        bar='█'*int(pct/2)
        print(f'{ext:>10s} {count:>6d} {pct:5.1f}%  {bar}')
    print(f'\nTotal: {total:,} files, {len(exts)} extensions')
if __name__=='__main__':main()
