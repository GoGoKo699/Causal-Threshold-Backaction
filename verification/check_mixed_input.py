import numpy as np
from math import log
def entropy(p):
    t = np.linalg.eigvalsh(p)
    return sum(-x*np.log2(x) for x in t if x>1e-14)
rng=np.random.default_rng(49)
for g in (2,4,6):
    n=2*g+1
    q=np.arange(n)
    w=np.sin(np.pi*np.arange(1,g+1)/(g+1))
    w/=np.linalg.norm(w)
    cols=np.array([np.pad(w,(j,n-j)) for j in q])
    for _ in range(12):
        a=rng.normal(size=(n,4))+1j*rng.normal(size=(n,4))
        p=a@a.conj().T/np.linalg.norm(a)**2
        e,v=np.linalg.eigh(p)
        root=(v*np.sqrt(e.clip(0)))@v.conj().T
        c=np.sum(np.minimum(1,((q[:,None]-q)/g)**2)*abs(root)**2)
        gain=entropy(p*(cols@cols.T))-entropy(p)
        assert gain+1e-10>=c/(4*log(2))
        for s in range(g):
            b=(q+s)//g
            pin=lambda t:entropy(p*(t[:,None]==t))
            assert gain+1e-10>=pin(b)-pin(b%2)
print("36 mixed inputs and all shifted parity tests passed")
