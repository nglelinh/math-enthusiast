# Nhạc nền cho reel (music credits)

| reel | file nhạc (không commit, tải lại bằng lệnh dưới) | bản nhạc | tác giả | giấy phép |
|---|---|---|---|---|
| stokes-theorem-circulation-curl_vi.mp4 | `music/stokes_bed.mp3` | "Healing" | Kevin MacLeod (incompetech.com) | Creative Commons Attribution 4.0 (CC BY 4.0) |
| rh-euler-zeta-lean_vi.mp4 | `music/stokes_bed.mp3` (cùng file) | "Healing" | Kevin MacLeod (incompetech.com) | Creative Commons Attribution 4.0 (CC BY 4.0) |
| prime-spirals-polar_vi.mp4 | `music/stokes_bed.mp3` (cùng file) | "Healing" | Kevin MacLeod (incompetech.com) | Creative Commons Attribution 4.0 (CC BY 4.0) |
| polygon-race-glow_vi.mp4 | `music/stokes_bed.mp3` (cùng file) | "Healing" | Kevin MacLeod (incompetech.com) | Creative Commons Attribution 4.0 (CC BY 4.0) |

- Nguồn tải: https://incompetech.com/music/royalty-free/mp3-royaltyfree/Healing.mp3
  (`curl -L -o music/stokes_bed.mp3 "https://incompetech.com/music/royalty-free/mp3-royaltyfree/Healing.mp3"`, sha256 `7392a8a0b9c088d640e5c28f72d9f54a74cfa9344d41040e2058b998e3fc6987`, 8 phút 40 giây)
- Trang giấy phép của incompetech: https://incompetech.com/music/royalty-free/licenses/
- Văn bản giấy phép: https://creativecommons.org/licenses/by/4.0/
- Ghi công bắt buộc (đã đặt dưới video trong bài 06_11, 07_14 và 01_11):
  "Healing" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/

Cách trộn (`stokes_vo.py`): nhạc chuẩn hoá về khoảng −24 LUFS, mở dần 3 giây, tắt dần 4 giây.
Khi có lời đọc, nhạc được nén theo lời (sidechaincompress) để nhỏ đi khi có tiếng nói; lời đọc chuẩn hoá −16 LUFS.
