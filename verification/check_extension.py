"""Finite translate tests. Run from the project root with NumPy."""
import numpy as np

def meter(g, q, p):
    q, p = np.asarray(q), np.asarray(p)
    w = np.sqrt(2/(g+1))*np.sin(np.pi*np.arange(1, g+1)/(g+1))
    v = np.zeros((len(q), q.max()+g))
    for i, x in enumerate(q):
        v[i, x:x+g] = w
    overlap = v @ v.T
    rho = np.minimum(1., ((q[:, None]-q)/g)**2)
    assert (1-overlap**2 >= rho/4 - 1e-12).all()
    c = p @ rho @ p
    l = np.linalg.eigvalsh(overlap * np.sqrt(np.outer(p,p)))
    assert abs(l.sum()-1)<1e-12 and l.min()>-1e-12
    assert 1-l@l >= c/4 - 1e-12
    return -sum(x*np.log2(x) for x in l if x>0)

last = 2.
for g in [1, 2, 4, 8, 16, 32, 64]:
    cost = meter(g, [g-1,g], [.5,.5])
    assert cost < last
    last = cost
    print("boundary", g, cost)
    meter(g, np.arange(2*g+1), np.ones(2*g+1)/(2*g+1))
for k in range(2,8):
    f = 1/k
    ent = meter(3, 3*np.arange(2**k+1), [1-f]+[f/2**k]*2**k)
    assert abs(ent-(1-f*np.log2(f)-(1-f)*np.log2(1-f))) < 1e-10
    print("tail", k, ent)
