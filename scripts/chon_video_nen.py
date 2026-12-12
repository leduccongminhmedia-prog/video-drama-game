#!/usr/bin/env python3
"""Kiểm tra video nền của dự án trước khi dựng.

usage: chon_video_nen.py <project.json>

Repo không có kho video nền: người dùng gửi video gameplay riêng cho từng chủ đề.
- "video" trỏ tới một file có thật (ví dụ "nen.mp4" trong thư mục dự án) -> giữ nguyên.
- "video": "none" -> chế độ chỉ ảnh -> giữ nguyên.
- Trống, "random" hoặc file không tồn tại -> chuyển sang "none" (chỉ ảnh) và báo lại.
"""
import json, os, sys


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    pj = sys.argv[1]
    P = json.load(open(pj, encoding='utf-8'))
    base = os.path.dirname(os.path.abspath(pj))
    cur = P.get('video') or ''
    if cur == 'none':
        print('che do chi anh ("video": "none")'); return
    cur_path = cur if os.path.isabs(cur) else os.path.join(base, cur)
    if cur and os.path.isfile(cur_path):
        print('video nen:', cur); return
    print(f'khong thay video nen {cur!r} -> che do chi anh ("video": "none")')
    P['video'] = 'none'; P.pop('video_offset', None)
    json.dump(P, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
