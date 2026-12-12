---
name: video-drama-game
description: Dựng video Shorts dọc 1080x1920 dài khoảng 1 phút 45 giây về chủ đề hot hoặc drama gần đây của một game bất kỳ. Hỏi người dùng làm game gì, tự tìm drama, tự viết lời, tự tìm ảnh sát lời (ưu tiên ảnh chụp bình luận người chơi), mỗi đoạn lời một ảnh sát ý nhất, không trùng ảnh, rồi dựng bằng Python + ffmpeg với giọng đọc, thẻ chương, phụ đề tô từng từ và nhạc nền.
---

# Video drama game, dùng cho mọi game

Repo này dựng video dọc kiểu "Game thủ X đang phẫn nộ vì…", "Chuyện gì đang xảy ra với…", "Drama mới nhất của…".
Màn hình gồm: tiêu đề cố định, thẻ chương, **ảnh minh họa đổi theo từng đoạn lời, mỗi đoạn một ảnh sát ý nhất**, phụ đề tô sáng từng từ, nhạc nền tự giảm khi có lời.
Repo **không có kho video nền**: người dùng gửi video gameplay riêng cho từng chủ đề. Không có video thì dựng **chỉ bằng ảnh** (nền là chính ảnh đang hiện, làm mờ).

## Khi người dùng bảo "đọc repo này" hoặc "làm video"

Làm lần lượt. Chỉ hỏi một câu, phần còn lại tự quyết.

### Bước 0. Hỏi game

Hỏi trong một tin: **"Bạn muốn làm video về game nào? Nếu có video gameplay làm nền thì gửi kèm luôn."**
Nếu người dùng đã nói tên game thì chỉ nhắc gửi video nền. Nếu họ nói thêm chủ đề cụ thể thì dùng chủ đề đó, bỏ qua bước 1.
Không chờ video nền mới làm: tìm chủ đề, viết lời, tìm ảnh luôn. Video nền chỉ cần có trước bước dựng.
Nếu môi trường cần xin quyền thư mục (ví dụ `device_request_folder_access` cho Downloads) thì xin một lần ngay lúc này.

### Bước 1. Tự tìm chủ đề hot hoặc drama gần đây

* Tìm tin trong **30 ngày gần nhất, ưu tiên 7 ngày** (WebSearch nhiều cách gõ: tên game + "drama", "phẫn nộ", "tẩy chay", "cập nhật", "bảo trì", "đền bù", "hack", "ban", "nerf", "giá", "đóng cửa", tên tiếng Anh + "controversy", "backlash", "update", "patch").
* Nguồn nên xem: báo game (GameK, Genk, ONE Esports, Dexerto, IGN, Kotaku…), trang chủ và fanpage / X / Discord của nhà phát hành, patch notes, Reddit (r/tên_game), đánh giá Steam / App Store / Google Play, group Facebook lớn, bình luận YouTube / TikTok.
* Đọc bài gốc, không chỉ đọc đoạn trích trong kết quả tìm kiếm. Ghi ngày đăng và link của từng nguồn.
* Chọn **một** chủ đề hot nhất (nhiều nguồn nói tới, nhiều bình luận, mới nhất), làm luôn và nói rõ đã chọn chủ đề nào. Kèm 2 chủ đề dự phòng, mỗi chủ đề một dòng có ngày và nguồn, để người dùng đổi nếu muốn.
* Chủ đề phải có đủ chất liệu cho **khoảng 12–16 ảnh thật khác nhau**, mỗi ảnh sát một đoạn lời. Thiếu ảnh thì chọn chủ đề khác.

### Bước 2. Viết lời, dài khoảng 1 phút 45 giây

* Độ dài: **380–410 tiếng (âm tiết)**, khoảng **24–32 câu**. Ở tốc độ ×1.1 giọng đọc đi khoảng 3,8 tiếng mỗi giây, tức khoảng 1 phút 40 đến 1 phút 48. Sau khi có file giọng thì đo lại thời lượng thật, lệch quá 10 giây thì sửa lời.
* Bố cục:
  1. Hook khoảng 3 giây, nói ngay điều gây sốc nhất.
  2. Câu hỏi chính ("Chuyện gì đã xảy ra?").
  3. Bối cảnh: chuyện bắt đầu từ đâu, ngày nào.
  4. Diễn biến: từng mốc, từng con số.
  5. Cộng đồng phản ứng: trích ý bình luận thật của người chơi (đúng ý, không bịa).
  6. Phía nhà phát hành / người trong cuộc nói gì.
  7. Chốt lại, rồi hỏi người xem và kêu gọi bình luận.
* Mỗi phần mở bằng một câu ngắn riêng, làm mốc cho thẻ chương.
* **Mỗi câu một ý, mỗi đoạn (thường 2–4 câu) một chuyện**, để một ảnh giữ được suốt đoạn.
* **Viết lời đúng như cách giọng sẽ đọc.** Giọng TTS đọc mọi ký tự: tên tài khoản `abyssal_mlbb` bị đọc thành "abyssal gạch dưới em lờ bê bê", chữ viết thường toàn phụ âm (`mlbb`, `gg`) bị đánh vần. Nếu không cần thì viết tên dễ đọc ("tài khoản Abyssal"); nếu giữ thì bước căn câu đã tự tính thêm tiếng cho dấu gạch dưới và chữ đánh vần.
* Chỉ dùng ngày tháng, con số, phát ngôn có trong nguồn. Với cáo buộc hoặc tin đồn, nói rõ là ai nói ("nhiều game thủ cho rằng…", "theo bài đăng trên Reddit…"), không khẳng định thay. Không quy kết một cá nhân cụ thể (streamer, người chơi) khi nguồn chưa xác nhận.
* Viết số bằng chữ số, **hàng nghìn dùng dấu chấm** (7.600, 12.600), **số lẻ dùng dấu phẩy** (1,5 triệu), cùng năm và phần trăm (2026, 50%). Bước căn câu tự quy đổi chữ số ra số tiếng đọc thật: dấu chấm trước đúng 3 chữ số là hàng nghìn, còn lại là số lẻ.
* Lưu vào `script.txt`, mỗi câu một dòng. Gửi lời cho người dùng dạng văn bản thường, mỗi câu một dòng.
* Giọng đọc: nếu môi trường có công cụ TTS thì tự tạo file giọng; không có thì nhờ người dùng tạo mp3 (ví dụ trên ElevenLabs) rồi gửi lại. Giọng cần **ngắt rõ giữa các câu**, vì bước căn câu dựa vào khoảng lặng.

### Bước 3. Tìm ảnh: ít ảnh, sát nội dung nhất, không trùng

Đây là phần quan trọng nhất. Làm theo bảng, không chọn ảnh theo cảm tính.

1. **Lập bảng đoạn → ảnh** trước khi tìm: mỗi đoạn lời ghi ra *ảnh cần có* là gì, cụ thể đến mức nhìn ảnh là hiểu cả đoạn. Ví dụ câu "Giá skin tăng lên 2 triệu" cần ảnh cửa hàng trong game hiện đúng giá 2 triệu, không phải key art chung chung.
2. **Số lượng**: **mỗi đoạn lời một ảnh sát ý nhất**, tổng khoảng **12–16 ảnh** cho 1 phút 45. Ảnh giữ suốt đoạn, thường 4–10 giây; **không đổi ảnh liên tục theo từng câu**, người xem không kịp nhìn. Chỉ thêm ảnh thứ hai trong đoạn khi đoạn chuyển sang một chuyện khác hẳn. Đoạn không có ảnh thật nào sát ý thì để gameplay (khi có video nền) hoặc dùng thẻ thông tin, không chèn ảnh chung chung cho đủ số. Bước dựng cảnh báo ảnh hiện quá 12 giây.
3. **Thứ tự ưu tiên nguồn ảnh**:
   1. **Ảnh chụp bình luận / bài đăng thật của người chơi** (Reddit, Facebook, YouTube, TikTok, Steam review, App Store) cho các câu về phản ứng cộng đồng. Chụp màn hình bằng trình duyệt, cắt sát phần bình luận, giữ số lượt thích nếu có.
   2. Ảnh chụp thông báo, bài đăng, patch notes của nhà phát hành.
   3. Ảnh trong bài báo nói về drama.
   4. Ảnh ingame đúng thứ được nhắc (nhân vật, skin, chế độ, màn hình cửa hàng, thông báo lỗi), key art, trailer.
   5. Cuối cùng mới vẽ **thẻ thông tin** bằng `scripts/ve_the_thong_tin.py`, chỉ cho câu có con số hoặc mốc thời gian mà không tìm được ảnh thật. Thẻ chỉ ghi đúng nội dung nguồn, dòng cuối ghi nguồn.
4. **Không bịa bình luận**: ảnh bình luận phải là ảnh chụp thật. Không dựng ảnh giả trông như bình luận, không dùng thẻ vẽ để giả bình luận.
5. **Che thông tin cá nhân**: tên và ảnh đại diện của người bình luận bình thường (không phải nhà phát hành, báo chí, người nổi tiếng) thì làm mờ bằng `python3 scripts/che_ten.py vao.png ra.png x0,y0,x1,y1`.
6. **Tải ảnh**: lưu vào `du_an/<ten_du_an>/anh/`, đặt tên theo số câu và nội dung (`07_binh_luan_reddit.png`, `07b_phan_hoi_nph.png`) để dễ ghép. Khi lấy ảnh qua trình duyệt tích hợp (fetch → blob → thẻ `a[download]`), **mỗi lần gọi chỉ tải 1 ảnh** (tải nhiều ảnh một lần chỉ nhận 2 ảnh đầu), rồi đưa đúng đường dẫn từng file vào thư mục dự án.
7. **Kiểm tra trùng**: chạy `python3 scripts/anh_trung.py du_an/<ten>/anh`. Công cụ bắt ảnh trùng file, resize, đổi định dạng, nén lại. Sau đó **xem bằng mắt toàn bộ ảnh**: hai ảnh chụp cùng một cảnh, cùng một bài đăng dù khác nguồn hoặc khác khung cắt cũng tính là trùng, bỏ một. Mỗi ảnh chỉ xuất hiện **một lần** trong `shots`; `kiem_tra.py` báo LỖI và dừng dựng nếu có ảnh trùng.
8. **Kiểm tra watermark từng ảnh trước khi dựng**: logo, chữ tên trang (ví dụ `timesaver.gg`), thanh tên kênh YouTube hoặc fanpage chèn ở mép ảnh, khung chèn của kênh. Nằm ở mép thì cắt bằng khóa `crop` (hoặc cắt sẵn file ảnh); nằm đè lên nội dung thì xóa (ví dụ `cv2.inpaint` trên vùng chữ) hoặc chọn ảnh khác. Logo chính thức của game và nhà phát hành thì giữ. Ảnh quá nhỏ (dưới khoảng 450 px chiều ngang) sẽ mờ khi phóng, tìm bản lớn hơn.
9. Không chèn đoạn gameplay của game khác thay cho ảnh còn thiếu.

### Bước 4. Video nền

* **Cách nhận file video**: máy dựng thường không tải được link Google Drive, và ứng dụng chat có thể không nhận file video gửi thẳng. Nhờ người dùng gửi **file đính kèm Gmail dưới 12 MB**, hoặc **đưa lên một repo GitHub** rồi gửi link để `git clone` (nhắc họ repo công khai thì ai cũng xem được). Giọng đọc mp3 cũng nhận theo cách này.
* Người dùng gửi video gameplay cho chủ đề này: chép vào thư mục dự án, đặt tên `nen.mp4` (hoặc giữ tên gốc), rồi khai `"video": "nen.mp4"` trong `project.json`. Không cần mã hóa lại; video nặng thì có thể thu nhỏ cho dựng nhanh hơn:
  `ffmpeg -i vao.mp4 -an -vf scale=960:-2 -c:v libx264 -crf 28 du_an/<ten>/nen.mp4`
* Người dùng không gửi video: để `"video": "none"` (mặc định trong `templates/`), video dựng chỉ bằng ảnh.
* Không dùng video gameplay của game khác hoặc của chủ đề cũ thay cho video người dùng chưa gửi.
* Video nền nằm trong `du_an/`, không được đẩy lên GitHub (`.gitignore` đã chặn `du_an/` và mọi file video).

### Bước 5. Dựng, xem lại, bàn giao

1. `cp -r templates du_an/<ten>`; thay `script.txt`, ảnh trong `anh/`, video nền (nếu có), sửa `project.json` (xem mục project.json). Thư mục `du_an/` không được đẩy lên GitHub (.gitignore).
2. `bash scripts/build.sh du_an/<ten> giong.mp3 1.1` (tham số thứ tư là file nhạc, bỏ trống thì dùng `assets/nhac_nen/nhac_nen.mp3`).
3. Đọc phần in ra sau bước căn câu: số ảnh, trung bình mỗi ảnh mấy giây, các dòng `CANH BAO` (ảnh hiện quá lâu, đoạn trống, ảnh trùng). Sửa hết cảnh báo rồi dựng lại.
4. Xem khung hình: `python3 scripts/compose.py du_an/<ten>/project.json test 0 5 10 15 20 25` tạo `render/contact.jpg` (không có phụ đề). Kiểm tra ảnh có đúng câu, thẻ chương có đè ảnh không, chữ có lỗi ô vuông không. Trích thêm vài khung từ `output.mp4` để đối chiếu phụ đề với ảnh.
5. Gửi video kèm: thời lượng; bảng **đoạn → ảnh → nguồn** (đoạn nào ảnh thật, đoạn nào thẻ vẽ hoặc chỉ gameplay); chủ đề đã chọn và 2 chủ đề dự phòng; nhắc rằng thời điểm đổi ảnh căn theo khoảng lặng, có thể lệch khoảng nửa giây.
6. Việc đăng video và đẩy dự án lên GitHub do người dùng tự quyết.

## Phong cách mặc định (dùng nếu người dùng không nói khác)

**Vàng đen + glitch chuyển cảnh + 2.5D**: tiêu đề trắng/vàng nổi khối, thẻ chương vàng, ảnh lật 3D khi vào, chớp trắng / tách màu RGB mỗi lần đổi ảnh, hạt sáng trôi chậm. Dùng `templates/project.json` (đã bật `"glitch": true, "d3": true`, `accent` vàng 255,214,60), không thêm `style`, `font`, `bg_tint`, `panel_style`, `chip_style`.
Chỉ đổi khi người dùng yêu cầu: `"style": "esport"` (đỏ-thép, xem `templates/project_esport.json`), hoặc tắt hiệu ứng bằng `"glitch": false` / `"d3": false`.

## project.json

* `game`: tên game (để ghi chú).
* `video`: đường dẫn video gameplay người dùng gửi (tương đối so với thư mục dự án, ví dụ `"nen.mp4"`), hoặc `"none"` (chỉ ảnh). File không tồn tại thì `build.sh` tự chuyển sang `"none"`. Tùy chọn: `video_offset` (giây bắt đầu).
  * Khi có video: video tạm dừng lúc ảnh che lên (`pause_footage_on_shots`, mặc định bật); hết video thì lặp với zoom và điểm bắt đầu khác (`loop_variants`).
  * `fit`: `"cover"` (mặc định, cắt cho đầy khung) hoặc `"contain"`. `crop_video`: `"auto"` (tự cắt viền đen), `"off"`, hoặc `"x:y:w:h"`.
  * Khi `"none"`: giữa hai ảnh (nếu có khoảng trống) ảnh trước được giữ lại trên màn hình, nền là ảnh đang hiện làm mờ.
* `title`: chuỗi, hoặc danh sách `[chữ, "w"|"a"|[r,g,b]]` ("a" là màu nhấn).
* `chips`: `{"at": mốc, "text": "..."}`. Chữ rỗng thì ẩn thẻ.
* `shots`: `{"img": "anh/x.png", "start": mốc, "end": mốc?, "crop": [x0, y0, x1, y1]?}`. Không có `end` thì ảnh hiện hết câu bắt đầu. Mỗi `img` chỉ được dùng một lần.
* **Mốc thời gian**:
  * số câu `k` (đếm từ 0): đầu câu k, hoặc hết câu k nếu dùng cho `end`;
  * `[k, "từ khóa"]`: lúc giọng đọc bắt đầu từ khóa trong câu k (dùng cho cả `end`: đổi ảnh ngay tại từ khóa);
  * `{"t": giây}`: số giây cụ thể.
* Một ảnh cho cả đoạn: đặt `start` là câu đầu đoạn và `end` là câu cuối đoạn (ví dụ `{"img": "anh/03_bai_dang.png", "start": 3, "end": 6}`).
* Kiểm tra mật độ ảnh: `max_shot_s` (mặc định 12) là số giây tối đa một ảnh được hiện trước khi bị cảnh báo; `max_gap_s` là khoảng trống tối đa không có ảnh (mặc định 1.2 khi dựng chỉ ảnh, 15 khi có video nền vì khoảng trống là gameplay).
* Khóa phụ: `accent`, `music_gain` (mặc định 0.2), `tail` (giây thêm sau câu cuối), `panel_cy`, `card_box`, `title_y`, `chip_y`, `sub_y`, `threads`.
* Hiệu ứng: `glitch`, `d3` (đều mặc định bật). Phong cách esport và các khóa màu (`bg_tint`, `bg_dim`, `card_border`, `chip_text`, `title_stroke`, `sub_hi`, `sub_spoken`, `sub_upcoming`, `sub_outline`, `sub_font_name`, `font`, `panel_style`, `chip_style`): xem `templates/project_esport.json`.

## Công cụ trong `scripts/`

| File | Việc |
|---|---|
| `build.sh` | chạy cả quy trình: kiểm tra, tăng tốc giọng, chọn video nền, căn câu, phụ đề, trộn âm, dựng |
| `kiem_tra.py` | kiểm tra ffmpeg, thư viện, font, ảnh thiếu, **ảnh trùng** (lỗi nặng, dừng dựng) |
| `anh_trung.py` | tìm ảnh trùng / gần trùng trong một thư mục |
| `che_ten.py` | làm mờ tên, ảnh đại diện trong ảnh chụp bình luận |
| `ve_the_thong_tin.py` | vẽ thẻ thông tin khi không có ảnh thật |
| `chon_video_nen.py` | kiểm tra video nền của dự án, không có thì chuyển sang chỉ ảnh |
| `align.py` | căn từng câu theo khoảng lặng của giọng (không dùng nhận dạng giọng nói) |
| `subs.py` | phụ đề ASS một dòng tối đa 5 từ, tô sáng từng từ |
| `compose.py` | dựng khung hình và mã hóa; `timeline` in cảnh báo mật độ ảnh, `test` xuất contact sheet, `estimate` ước tính thời gian dựng |
| `mix.py` | trộn giọng, nhạc nền có ducking, tiếng vút khi đổi ảnh, tiếng đập khi đổi chương |

## Lưu ý

* Thời gian từng từ là ước lượng theo khoảng lặng, nên điểm đổi ảnh có thể lệch khoảng nửa giây.
* Font Anton có tiếng Việt nhưng thiếu một số ký hiệu (▸, ✓, ★). Dùng chữ hoặc dấu hai chấm thay thế.
* Ảnh nhỏ được phóng tối đa 2,2 lần.
* Thời gian dựng: `build.sh` in ước tính trước khi dựng và đếm ngược khi dựng. Tham khảo: máy 4 nhân dựng video 1 phút 45 mất khoảng 2 phút.

## Yêu cầu

Python 3 với numpy, opencv-python, Pillow (`pip install -r requirements.txt`); ffmpeg có libass và libx264. Font Anton và Inter kèm sẵn trong `assets/fonts/`.
