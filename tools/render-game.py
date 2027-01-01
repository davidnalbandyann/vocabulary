"""Renders the game-dev and 3d examples. Usage: .venv/bin/python tools/render-game.py [filter ...]"""
import glob, importlib.util, os, sys, traceback
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); sys.path[:0] = [f'{R}/tools/game', f'{R}/game-dev/examples', f'{R}/3d/examples']
import kit
want = [a for a in sys.argv[1:] if a != '--missing']; missing = '--missing' in sys.argv  # --missing: only images that don't exist yet
for f in sorted(glob.glob(f'{R}/game-dev/examples/*.py')+glob.glob(f'{R}/3d/examples/*.py')):
    n = os.path.basename(f)[:-3]
    if n in ('scenes', 'props') or want and not any(w.split('/')[0].replace('-', '_') in n or '/' not in w for w in want): continue
    s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m)
bad = 0
for k in list(kit.REG):
    if want and not any(w in k for w in want): continue
    if missing and glob.glob(f"{R}/{kit.REG[k]['folder']}/images/{k}.*"): continue
    try: kit.save(k); sys.stdout.flush()
    except Exception: bad = 1; print('FAILED', k); traceback.print_exc()
sys.stdout.flush(); sys.exit(bad)
