# video-drama-game

Dựng video Shorts dọc 1080×1920, dài khoảng 1 phút 45 giây, về chủ đề hot hoặc drama gần đây của **một game bất kỳ**.
Thư mục này là một Claude skill (`SKILL.md`): bảo Claude "đọc repo này", nó sẽ hỏi bạn làm game gì, tự tìm drama, viết lời, tìm ảnh sát lời (ưu tiên ảnh chụp bình luận người chơi), mỗi đoạn lời một ảnh sát ý nhất, không trùng ảnh, rồi dựng video.

Tách ra từ [edit-video-nhanh](https://github.com/leduccongminhmedia-prog/edit-video-nhanh) (bản riêng cho CFL).

## Chạy tay

```bash
pip install -r requirements.txt            # cần thêm ffmpeg có libass, libx264
cp -r templates du_an/thu                   # sửa du_an/thu/script.txt, project.json, ảnh trong du_an/thu/anh/
python3 scripts/anh_trung.py du_an/thu/anh  # kiểm tra ảnh trùng
bash scripts/build.sh du_an/thu giong.mp3 1.1
python3 scripts/compose.py du_an/thu/project.json test 0 5 10   # xem thử khung hình (sau khi đã căn câu)
```

`templates/` chạy được ngay với 12 ảnh mẫu, dùng để thử máy.

## Khác với repo gốc

- **Không gắn một game**: SKILL.md viết lại cho mọi game: hỏi tên game, tự tìm drama trong 30 ngày gần nhất, lời 380–410 tiếng (khoảng 1 phút 45), bảng đoạn → ảnh, khoảng 12–16 ảnh, mỗi đoạn một ảnh sát ý nhất.
- **Bỏ kho ảnh CFL / Free Fire** (`assets/cu`, `moi`, `trung`, `ff`, khoảng 46 MB) và **bỏ kho video nền** (`assets/video_nen`, khoảng 87 MB). Chỉ giữ font và nhạc nền.
- **Video nền theo từng chủ đề**: người dùng gửi video gameplay cho mỗi video, đặt trong thư mục dự án (`"video": "nen.mp4"`). Không có thì dựng chỉ bằng ảnh.
- **Chế độ chỉ ảnh** `"video": "none"` (mặc định): nền là ảnh đang hiện làm mờ, giữa hai ảnh thì giữ ảnh trước.
- **Chặn trùng ảnh**: `kiem_tra.py` báo lỗi và dừng dựng khi một ảnh dùng hai lần hoặc hai file giống nhau (so bằng dHash, bắt cả resize, đổi định dạng). Công cụ riêng `scripts/anh_trung.py`.
- **Cảnh báo mật độ ảnh** sau bước căn câu: ảnh hiện quá 12 giây, đoạn không có ảnh quá 1,2 giây (chỉ ảnh) hoặc quá 15 giây (có video nền).
- **Căn câu đúng cách đọc**: tên có dấu gạch dưới (`abyssal_mlbb`) tính cả "gạch dưới", chữ viết thường toàn phụ âm (`mlbb`) tính theo đánh vần, số `7.600` hiểu là bảy nghìn sáu trăm (dấu chấm hàng nghìn), `1,5` là số lẻ.
- **Che tên người bình luận**: `scripts/che_ten.py`.

## Sửa lỗi nhỏ so với repo gốc

- `chon_video_nen.py` không còn ghi đường dẫn tuyệt đối vào `project.json` (video nền nằm ngay trong thư mục dự án), nên chuyển máy vẫn chạy.
- `templates/` trước đây trỏ tới ảnh mẫu không tồn tại (`assets/anh_mo_dau.png`…); nay có 12 ảnh mẫu thật trong `templates/anh/`.
- README gốc ghi video nền rộng 1320 px còn SKILL.md ghi 960; kho video đã bỏ nên không còn mâu thuẫn này. SKILL.md có lệnh thu nhỏ video người dùng gửi về rộng 960 nếu cần.
- SKILL.md gốc ghi hai con số thời gian dựng mâu thuẫn; nay chỉ ghi một số tham khảo đo được và dặn dùng ước tính `build.sh` in ra.
- `ve_the_thong_tin.py`: thẻ ví dụ không còn nội dung CFL, có hướng dẫn cách dùng.

## Kho tài nguyên (`assets/`)

| Thư mục | Nội dung |
|---|---|
| `fonts/` | Anton, Inter Black (đều theo giấy phép SIL OFL 1.1, xem `OFL.txt`) |
| `nhac_nen/nhac_nen.mp3` | nhạc nền mặc định |
