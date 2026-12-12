#!/usr/bin/env python3
"""Tìm ảnh trùng hoặc gần trùng (cùng ảnh nhưng khác cỡ, khác định dạng, cắt nhẹ, nén lại).

usage:
  python3 anh_trung.py <thu_muc_anh | anh1 anh2 ...> [--nguong 8]

In ra từng nhóm ảnh giống nhau. Thoát mã 1 nếu có nhóm trùng, để dùng được trong kiểm tra tự động.
So sánh bằng dHash 16x16 (256 bit): khoảng cách Hamming <= ngưỡng thì coi là trùng.
Ngưỡng mặc định 8/256 bắt được ảnh resize, đổi jpg/png, nén lại; ảnh chụp khác góc thì vẫn phải xem bằng mắt.
"""
import os, sys
from PIL import Image

EXT = ('.png', '.jpg', '.jpeg', '.webp', '.bmp', '.gif')


def dhash(path, n=16):
    with Image.open(path) as im:
        g = im.convert('L').resize((n + 1, n), Image.LANCZOS)
        px = list(g.tobytes())
    bits = 0
    for y in range(n):
        row = px[y * (n + 1):(y + 1) * (n + 1)]
        for x in range(n):
            bits = (bits << 1) | (row[x] > row[x + 1])
    return bits


def ham(a, b): return bin(a ^ b).count('1')


def groups(paths, nguong=8):
    """[(path, ...)] nhóm các ảnh trùng/gần trùng; ảnh không đọc được bị bỏ qua (in cảnh báo)."""
    hs = []
    for p in paths:
        try: hs.append((p, dhash(p)))
        except Exception as e: print(f'CANH BAO: khong doc duoc anh {p}: {e}', file=sys.stderr)
    parent = list(range(len(hs)))
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            if ham(hs[i][1], hs[j][1]) <= nguong: parent[find(j)] = find(i)
    out = {}
    for i, (p, _) in enumerate(hs): out.setdefault(find(i), []).append(p)
    return [tuple(g) for g in out.values() if len(g) > 1]


def list_images(args):
    paths = []
    for a in args:
        if os.path.isdir(a):
            paths += sorted(os.path.join(r, f) for r, _, fs in os.walk(a) for f in fs if f.lower().endswith(EXT))
        elif os.path.isfile(a): paths.append(a)
        else: print(f'CANH BAO: khong thay {a}', file=sys.stderr)
    return paths


if __name__ == '__main__':
    args = sys.argv[1:]; nguong = 8
    if '--nguong' in args:
        i = args.index('--nguong'); nguong = int(args[i + 1]); del args[i:i + 2]
    if not args: sys.exit(__doc__)
    paths = list_images(args)
    gs = groups(paths, nguong)
    for g in gs: print('TRUNG:', '  =  '.join(g))
    print(f'{len(paths)} anh, {len(gs)} nhom trung' + ('' if gs else ' -> khong co anh trung'))
    sys.exit(1 if gs else 0)
