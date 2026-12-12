#!/usr/bin/env python3
"""Kiểm tra trước khi dựng: công cụ, thư viện, font, video nền, và (nếu truyền thư mục dự án) file của dự án.
usage: python3 kiem_tra.py [thu_muc_du_an]      thoát mã 1 nếu có lỗi nặng"""
import hashlib, os, sys, json, shutil, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); ERR = []; WARN = []
def ok(m): print('  OK  ', m)
def bad(m): print('  LOI ', m); ERR.append(m)
def warn(m): print('  CANH', m); WARN.append(m)
print('Cong cu')
for t in ('ffmpeg', 'ffprobe'):
    (ok if shutil.which(t) else bad)(f'{t}' if shutil.which(t) else f'chua cai {t}')
if shutil.which('ffmpeg'):
    f = subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True).stdout
    e = subprocess.run(['ffmpeg', '-hide_banner', '-encoders'], capture_output=True, text=True).stdout
    (ok if ' ass ' in f else bad)("bo loc 'ass' (libass)" if ' ass ' in f else "ffmpeg thieu bo loc 'ass' (can ban build co libass)")
    (ok if 'libx264' in e else bad)('libx264' if 'libx264' in e else 'ffmpeg thieu libx264')
print('Thu vien Python')
for m in ('numpy', 'cv2', 'PIL'):
    try: importlib.import_module(m); ok(m)
    except Exception: bad(f'thieu {m} (pip install -r requirements.txt)')
print('Font')
try:
    sys.path.insert(0, HERE); from fontpath import find_font; ok(find_font())
except SystemExit as e: bad(str(e))
if len(sys.argv) > 1:
    D = sys.argv[1]; print('Du an', D)
    pj = os.path.join(D, 'project.json')
    if not os.path.isfile(pj): bad('khong co project.json')
    else:
        try:
            with open(pj, encoding='utf-8') as fp: P = json.load(fp)
        except Exception as e: bad(f'project.json loi cu phap: {e}'); P = None
        if P:
            p = lambda x: x if os.path.isabs(x) else os.path.join(D, x)
            v = P.get('video', 'none')
            if v == 'none': ok('che do chi anh ("video": "none"), khong dung video nen')
            elif v and v != 'random': (ok if os.path.isfile(p(v)) else warn)(f'video nen: {v}' if os.path.isfile(p(v)) else f'video nen khong ton tai: {v} (se dung che do chi anh)')
            shots = P.get('shots', [])
            for i_, s_ in enumerate(shots):
                if 'img' not in s_ or 'start' not in s_: bad(f'shot so {i_} thieu khoa "img" hoac "start": {s_}')
            shots = [s_ for s_ in shots if 'img' in s_ and 'start' in s_]
            miss = sorted({s['img'] for s in shots if not os.path.isfile(p(s['img']))})
            if miss: bad('thieu anh: ' + ', '.join(miss))
            else:
                ok(f"{len(shots)} anh trong shots deu co")
                from PIL import Image
                from anh_trung import groups
                seen_path = {}
                for idx, s in enumerate(shots):
                    ap = os.path.abspath(p(s['img']))
                    if ap in seen_path: bad(f"TRUNG ANH: shot {seen_path[ap]} va {idx} cung dung {s['img']} (moi anh chi duoc dung 1 lan)")
                    else: seen_path[ap] = idx
                    try:
                        with Image.open(ap) as im: im.verify()
                    except Exception as e:
                        bad(f"anh loi khong doc duoc ({s['img']}): {e}")
                for g in groups(list(seen_path)):
                    bad('TRUNG ANH (giong nhau du khac file): ' + '  =  '.join(os.path.relpath(x, D) for x in g))
                if len(shots) and not any('TRUNG ANH' in e for e in ERR): ok('khong co anh trung (ca trung file lan gan trung)')
            if P.get('fit') not in (None, 'contain', 'cover'): warn('"fit" chi nhan contain hoac cover')
            sp = os.path.join(D, 'script.txt')
            if not os.path.isfile(sp): bad('thieu script.txt')
            else:
                with open(sp, encoding='utf-8') as sf:
                    n = len([l for l in sf if l.strip()])
                def mx(x):
                    if isinstance(x, dict): return -1
                    return x if isinstance(x, int) else (x[0] if isinstance(x, list) else -1)
                hi = max([mx(s.get('start', -1)) for s in shots] + [mx(s.get('end', -1)) for s in shots] + [mx(c.get('at', -1)) for c in P.get('chips', [])] + [-1])
                (warn if hi >= n else ok)(f'cau so {hi} vuot so cau ({n}) trong script.txt' if hi >= n else f'script co {n} cau, moc cao nhat la cau {hi}')
print()
print('KET QUA:', 'CO LOI, sua roi chay lai' if ERR else ('OK' + (f' ({len(WARN)} canh bao)' if WARN else '')))
sys.exit(1 if ERR else 0)
