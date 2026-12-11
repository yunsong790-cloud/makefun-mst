import sys,glob,os

def rd():
    fs=glob.glob('/input/*')
    return open(fs[0],encoding='utf-8').read() if fs else sys.stdin.read()

def wr(s):
    os.makedirs('/output',exist_ok=True)
    fs=glob.glob('/input/*')
    open('/output/'+(os.path.basename(fs[0])[:-3]+'.out' if fs else 'out'),'w').write(s)

def main():
    d=list(map(int,rd().split()))
    i=0;n=d[i];m=d[i+1];i+=2
    edges=[]
    for _ in range(m):
        edges.append((d[i+2],d[i],d[i+1]));i+=3
    edges.sort()
    par=list(range(n));sz=[1]*n
    def find(x):
        while par[x]!=x:
            par[x]=par[par[x]];x=par[x]
        return x
    total=0;cnt=0
    for w,u,v in edges:
        ru=find(u);rv=find(v)
        if ru!=rv:
            if sz[ru]<sz[rv]: ru,rv=rv,ru
            par[rv]=ru;sz[ru]+=sz[rv]
            total+=w;cnt+=1
            if cnt==n-1: break
    wr(str(total if cnt==n-1 and n>0 else -1))

main()
