#!/usr/bin/env python3
"""Làm mờ (pixel hóa) các vùng trong ảnh, dùng để che tên và ảnh đại diện của người bình luận.

usage:
  python3 che_ten.py <anh_vao> <anh_ra> x0,y0,x1,y1 [x0,y0,x1,y1 ...]

Tọa độ tính theo pixel của ảnh gốc. Mở ảnh xem trước để lấy tọa độ.
"""
import sys
from PIL import Image

if len(sys.argv) < 4: sys.exit(__doc__)
src, dst, boxes = sys.argv[1], sys.argv[2], sys.argv[3:]
im = Image.open(src).convert('RGB')
for b in boxes:
    x0, y0, x1, y1 = [int(v) for v in b.split(',')]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)
    if x1 <= x0 or y1 <= y0: print('bo qua vung loi:', b); continue
    reg = im.crop((x0, y0, x1, y1)); k = max(6, min(reg.width, reg.height) // 6)
    reg = reg.resize((max(1, reg.width // k), max(1, reg.height // k)), Image.BILINEAR).resize(reg.size, Image.NEAREST)
    im.paste(reg, (x0, y0))
im.save(dst); print('da che', len(boxes), 'vung ->', dst)
