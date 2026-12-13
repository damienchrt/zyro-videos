# shot timing, actor positions, camera paths (exec'd after obase)
FPS = 30
T = lambda s: int(round(s * FPS)) + 1
C = dict(s1=1, s2=T(4.9), s2b=T(8.1), s3=T(11.0), s4=T(14.0), s4b=T(16.85), s5=T(19.3), s6=T(22.5), s7=T(24.55), s7b=T(25.55), s8=T(26.84),
         s9=T(29.7), s10=T(32.8), s11=T(34.6), s11b=T(37.6), s12=T(38.75), s13=T(41.55), s14=T(43.9), s15=T(46.7), s16=T(49.35), out=T(53.45))
N = T(55.45)
ORDER = sorted(C, key=lambda k: C[k])
def shot(f):
    cur = ORDER[0]
    for k in ORDER:
        if C[k] <= f: cur = k
    return cur
def u(f, k):
    i = ORDER.index(k); e = C[ORDER[i + 1]] if i + 1 < len(ORDER) else N + 1
    return (f - C[k]) / max(1, e - C[k])

def CP(x, y, z=0.0):
    q = CAMP + Matrix.Rotation(CAMP_RZ, 3, 'Z') @ V((x, y, 0)); return V((q.x, q.y, gz(q.x, q.y) + z))
def CT_P(x, y, z=0.0):
    q = V((TENT.x, TENT.y, 0)) + Matrix.Rotation(-math.pi / 2, 3, 'Z') @ V((x, y, 0)); return V((q.x, q.y, gz(TENT.x, TENT.y) + z))
def gz(x, y): return h_at(x, y)
def G(x, y, dz=0.0): return V((x, y, gz(x, y) + dz))
CAMP_RZ = math.radians(200)
FIRE_C = CP(0.9, 3.0, 0)
FIRE_S = G(CLEAR.x + 0.6, CLEAR.y + 0.2)
# ================= actors (ground points per shot, used by anchors + clearing) =================
def tp(seg_i, t, path=TRAIL):
    p = path[seg_i].lerp(path[seg_i + 1], t); return G(p.x, p.y)
ACT = {
 's1': {'onoda74': tp(2, 0.66)},
 's2': {'onoda': G(0.9, shore_y(0) + 3.2), 'sol1': G(-0.8, shore_y(0) + 1.8), 'sol2': G(1.8, shore_y(0) + 2.0), 'sol3': G(2.6, shore_y(0) + 5.6)},
 's2b': {'onoda': G(2.2, -92.6), 'sol2': G(3.3, -89.4)},
 's3': {'major': CT_P(-1.0, 0.2, 0), 'onoda': CT_P(0.75, 0.25, 0)},
 's4': {'onoda': G(LOOK.x - 0.8, LOOK.y - 2.0), 'kozuka': G(LOOK.x + 0.7, LOOK.y - 1.6)},
 's4b': {'onoda': tp(1, 0.55), 'akatsu': tp(1, 0.47), 'shimada': tp(1, 0.40), 'kozuka': tp(1, 0.51) + V((-0.9, 0.0, 0))},
 's5': {'onoda': G(CLEAR.x + 1.0, CLEAR.y - 3.0), 'akatsu': G(CLEAR.x - 1.3, CLEAR.y - 2.0), 'shimada': G(CLEAR.x + 3.0, CLEAR.y - 1.2), 'kozuka': G(CLEAR.x - 0.2, CLEAR.y - 0.6)},
 's6': {'onoda': G(CLEAR.x + 1.0, CLEAR.y - 3.0), 'akatsu': G(CLEAR.x + 1.5, CLEAR.y - 0.5), 'shimada': G(CLEAR.x + 2.35, CLEAR.y - 1.3)},
 's7': {'onoda': G(CLEAR.x - 9.6, CLEAR.y - 3.4)},
 's7b': {'onoda': CP(1.0, 1.0, 0)},
 's8': {'onoda': CP(-0.4, 2.8, 0)},
 's9': {'onoda': CP(0.3, 3.8, 0), 'akatsu': CP(0.35, 2.0, 0), 'shimada': CP(1.3, 1.7, 0), 'kozuka': CP(1.65, 2.8, 0)},
 's10': {'onoda74': CP(-0.4, 2.8, 0)},
 's11': {'suzuki': G(FIRE_S.x - 0.9, FIRE_S.y - 1.0)},
 's11b': {'suzuki': G(FIRE_S.x - 0.9, FIRE_S.y - 1.0), 'onoda74': G(CLEAR.x + 6.0, CLEAR.y - 6.0)},
 's12': {'suzuki': G(CLEAR.x + 0.0, CLEAR.y - 2.3), 'onoda74': G(CLEAR.x + 1.25, CLEAR.y - 2.6)},
 's13': {'tani74': tp(5, 0.15), 'suzuki': tp(5, 0.08) + V((-0.6, 0.35, 0))},
 's14': {'tani74': G(CLEAR.x + 0.1, CLEAR.y - 2.0), 'onoda74': G(CLEAR.x + 1.3, CLEAR.y - 2.4), 'suzuki': G(CLEAR.x - 1.0, CLEAR.y - 0.6)},
 's15': {'onoda74': G(LOOK.x - 0.6, LOOK.y - 2.0), 'tani74': G(LOOK.x + 0.8, LOOK.y - 1.7)},
 's16': {'onoda74': G(CLEAR.x + 0.8, CLEAR.y - 2.6)},
}
# ================= cameras =================
def eye(p, dz=1.55): return V((p.x, p.y, gz(p.x, p.y) + dz))
def cam_at(f):
    s = shot(f); k = u(f, s); A = ACT.get(s, {})
    if s == 's1':
        a = A['onoda74']; d = V((0.25, -1, 0)).normalized()
        p = a + d * (6.5 - 2.0 * ease(k)); return eye(p, 1.2), a + V((0, 0, 1.45)), 24
    if s == 's2': return V((4.2 - 0.6 * k, -88.6 + 0.8 * k, gz(4.2, -88.6) + 1.8)), V((-0.4, -101.5, 1.0)), 22
    if s == 's2b': a = A['onoda']; return eye(a + V((1.2, -4.2 + 0.4 * k, 0)), 1.5), a + V((0.0, 1.0, 1.4)), 26
    if s == 's3': return CT_P(3.4 - 0.5 * ease(k), -2.3, 1.55), CT_P(-0.4, 0.4, 1.15), 22
    if s == 's4':
        m = (A['onoda'] + A['kozuka']) / 2; return m + V((-4.2 + 0.5 * k, 3.4, 1.4)), m + V((0.6, -1.0, 1.2)), 24
    if s == 's4b': a = A['onoda']; return eye(a + V((1.2, 4.4, 0)), 1.25), a + V((-0.3, -1.5, 0.6)), 22
    if s == 's5':
        m = A['kozuka']; return eye(m + V((1.2, -8.0, 0)), 0.6), m + V((0.3, 0, 4.6 + 1.6 * k)), 17
    if s == 's6': a = A['onoda']; return eye(a + V((0.6, -3.3 + 0.4 * k, 0)), 1.45), a + V((0.4, 1.5, 1.35)), 26
    if s == 's7': a = A['onoda']; return eye(a + V((3.6, -1.6, 0)), 0.75), a + V((0, 0, 0.7)), 30
    if s == 's7b': a = CP(0.75, 0.1, 0); return CP(1.7, 3.6, 1.35), a + V((0, 0, 0.75)), 24
    if s == 's8': return CP(2.6 - 0.4 * k, 7.6, 2.0), CP(0.2, 1.0, 1.0), 20
    if s == 's9': return CP(1.2, 7.4, 1.5 - 0.1 * k), CP(0.8, 2.4, 0.8), 24
    if s == 's10': return CP(1.6 + 0.6 * k, 6.6 + 3.0 * ease(k), 1.8 + 1.4 * k), CP(0.3, 2.0, 0.7), 22
    if s == 's11': return FIRE_S + V((2.8 - 0.4 * k, -5.6, 1.4)) + V((0, 0, gz(FIRE_S.x + 2.8, FIRE_S.y - 5.6) - FIRE_S.z)), FIRE_S + V((-0.8, 0.8, 0.9)), 24
    if s == 's11b': return FIRE_S + V((-3.6, -4.4, 1.5)), A['onoda74'] + V((-1.5, 0.5, 1.3)), 22
    if s == 's12':
        m = (A['suzuki'] + A['onoda74']) / 2; return m + V((0.5, -4.6 + 0.4 * k, 1.5)), m + V((0, 0, 1.35)), 26
    if s == 's13': a = A['tani74']; return eye(a + V((-0.6, -6.2 + 0.5 * k, 0)), 1.5), a + V((-0.2, 0, 1.3)), 26
    if s == 's14':
        m = (A['tani74'] + A['onoda74']) / 2; return m + V((0.3, -4.1 + 0.4 * ease(k), 1.45)), m + V((-0.02, 0.5, 1.12)), 24
    if s == 's15':
        m = (A['onoda74'] + A['tani74']) / 2; return m + V((4.4 + 1.2 * k, 3.0 + 0.8 * k, 1.6 + 0.4 * k)), m + V((-0.6, -1.2, 1.2)), 22
    if s == 's16': a = A['onoda74']; return eye(a + V((0.2, -3.4, 0)), 1.5), a + V((0, 1, 1.25)), 26
    return V((0, -150, 30)), V((0, 0, 0)), 30   # outro (not seen)


# ---- motion of actors (feet position per frame)
def apos(s, n, f):
    k = u(f, s); p = ACT[s].get(n); SH = shore_y(0)
    if s == 's2':
        P = {'onoda': (G(0.4, SH + 1.6), G(1.3, SH + 4.4)), 'sol1': (G(-0.6, SH + 1.0), G(-1.1, SH + 3.4)),
             'sol2': (G(1.9, SH + 2.6), G(2.3, SH + 3.6)), 'sol3': (G(2.6, SH + 5.6), G(2.6, SH + 5.6))}[n]
        return P[0].lerp(P[1], ease(k))
    if s == 's11b' and n == 'onoda74':
        P0 = G(CLEAR.x + 6.9, CLEAR.y - 6.7); P1 = G(CLEAR.x + 5.5, CLEAR.y - 5.3); return P0.lerp(P1, ease(min(1, k * 1.6)))
    if s == 's13':
        cp = cam_at(f)[0]; d = (V((cp.x, cp.y, 0)) - V((p.x, p.y, 0))).normalized(); q = p + d * 1.1 * k
        return G(q.x, q.y)
    return p
