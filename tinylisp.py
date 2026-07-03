import operator as op

def tokenize(s): return s.replace("'"," ' ").replace('(',' ( ').replace(')',' ) ').split()

def parse(ts):
    t = ts.pop(0)
    if t == "'": return ['quote', parse(ts)]
    if t == '(':
        L = []
        while ts[0] != ')': L.append(parse(ts))
        ts.pop(0); return L
    if t.lstrip('-').isdigit(): return int(t)
    try: return float(t)
    except ValueError: return t

env = {'+':op.add, '-':op.sub, '*':op.mul, '/':op.truediv, '<':op.lt, '=':op.eq,
       '>':op.gt, 'mod':op.mod, 'not':op.not_,
       'car': lambda x: x[0], 'cdr': lambda x: x[1:], 'cons': lambda a,d: [a]+d,
       'null?': lambda x: x == [], 'list': lambda *a: list(a),
       'display': lambda x: print(x, end=''), 'newline': lambda: print()}

def ev(x, e=env):
    if isinstance(x, str): return e[x]
    if not isinstance(x, list): return x
    if x[0] == 'quote':  return x[1]
    if x[0] == 'if':     return ev(x[2] if ev(x[1],e) else x[3], e)
    if x[0] == 'define': e[x[1]] = ev(x[2],e); return
    if x[0] == 'lambda': return lambda *a: ev(x[2], {**e, **dict(zip(x[1],a))})
    if x[0] == 'begin':
        r = None
        for expr in x[1:]: r = ev(expr, e)
        return r
    f = ev(x[0],e); return f(*[ev(a,e) for a in x[1:]])

def fmt(v):
    if callable(v): return '#<lambda>'
    if isinstance(v, bool): return '#t' if v else '#f'
    if isinstance(v, list): return '(' + ' '.join(map(fmt, v)) + ')'
    return str(v)

def run(s, silent=False):
    result = ev(parse(tokenize(s)))
    if result is not None and not silent:
        print(fmt(result))
    return result

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith(';'):
                    run(line)
        sys.exit(0)
    print("Tiny Lisp (exit: Ctrl-D)")
    while True:
        try:
            s = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nbye"); break
        if not s.strip(): continue
        try:
            run(s)
        except Exception as e:
            print(f"error: {e}")
