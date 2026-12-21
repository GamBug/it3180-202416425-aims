# Lab 01 – Trả lời câu hỏi thảo luận

Sinh viên: Phạm Gia Bảo – MSSV 202416425

## Câu hỏi nhanh: cấu hình `--global` được lưu ở đâu? Khác gì `--local`?

- `--global` lưu trong `~/.gitconfig` (hoặc `~/.config/git/config`), áp dụng cho **mọi repo** của người dùng trên máy.
- `--local` lưu trong `.git/config` của **một repo**, chỉ có hiệu lực trong repo đó và ghi đè giá trị `--global`.
- Thứ tự ưu tiên: `--system` (`/etc/gitconfig`) < `--global` < `--local`. Lệnh `git config --list --show-origin` cho biết mỗi giá trị đến từ tệp nào.
- Trong repo này, `pull.rebase=false` và `core.autocrlf=input` được đặt ở mức `--local` để không đổi cấu hình chung của máy.

## Vì sao dùng `git mv`?

`git mv` vừa đổi tên tệp trên đĩa vừa stage thay đổi đó trong một lệnh, nên không sót bước `git rm` + `git add`.
Vì nội dung tệp không đổi trong commit đổi tên, Git nhận ra đây là đổi tên (rename) thay vì xóa và thêm:

- Tab *Files changed* của PR #1 ghi `renamed cart.py -> aims/cart.py` và `renamed dvd.py -> aims/dvd.py`.
- `git log --oneline --follow -- aims/cart.py` vẫn thấy commit `0878c7c` từ trước khi đổi tên.

Nhờ vậy định danh của Configuration Item được giữ nguyên qua lần tái cấu trúc, và `git blame` / truy vết lịch sử vẫn hoạt động.

## `release/lab01` có phải baseline không?

Có. `release/lab01` được tạo từ `master` tại thời điểm kết thúc Lab 01 và là phiên bản nộp bài đã thống nhất.
Sau đó nó chỉ được thay đổi qua quy trình (hotfix qua PR), không phát triển tiếp trên đó.
Tuy nhiên nhánh vẫn có thể di chuyển, nên để định danh *bất biến* cho baseline cần thêm annotated tag (Lab 04 gắn `v0.1.0` cho `release/lab01`).

## Vì sao không commit thẳng lên `master` dù làm một mình?

- Mỗi thay đổi đi qua PR có mục đích, mô tả và cách kiểm thử: đó là bản ghi Change Request mà commit thẳng không có.
- `master` luôn ở trạng thái tích hợp được; việc dở dang nằm trên nhánh riêng và có thể bỏ đi mà không ảnh hưởng ai.
- Tạo thói quen cho làm việc nhóm: khi có thêm người, branch protection và review chỉ hoạt động nếu mọi thay đổi đều qua PR.
- Lịch sử dễ đọc và dễ hoàn tác: một merge commit của PR có thể `git revert -m 1` để gỡ cả tính năng.
