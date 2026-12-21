# Lab 05 – Trả lời câu hỏi thảo luận

Sinh viên: Phạm Gia Bảo – MSSV 202416425

## Vì sao ở Phần A chưa gắn tag `v1.1.0`?

Tag là định danh **bất biến** của một baseline; tag đã chia sẻ thì không xóa, không di chuyển.
Khi cắt `release/lab05`, lỗi `search_by_title` phân biệt hoa thường (có từ Lab 02) vẫn còn trong bản 1.1.0.
Nếu gắn `v1.1.0` ngay thì bản sửa lỗi đưa vào `release/lab05` sau đó sẽ nằm *sau* tag, và ta phải phát hành `v1.1.1`.
Chờ đến khi cherry-pick bản sửa vào `release/lab05` (Phần E) rồi mới gắn `v1.1.0`, nên bản 1.1.0 đầu tiên người dùng nhận được đã có bản sửa.

## Upstream first và release first: ưu, nhược điểm

| | Upstream first (Microsoft Release Flow) | Release first (Release Flow của học phần) |
|---|---|---|
| Cách làm | Sửa trên `master` trước, rồi cherry-pick sang `release/*` | Tạo `hotfix/*` từ `release/*`, sửa, rồi cherry-pick về `master` và các release khác |
| Ưu điểm | Không bao giờ quên đưa bản sửa về `master`, nên lỗi không tái xuất ở bản sau; bản sửa được viết và test trên mã mới nhất | Sửa và test ngay trên đúng mã khách hàng đang chạy (`v1.0.0`); phát hành bản vá nhanh, ít rủi ro kéo theo thay đổi khác |
| Nhược điểm | Mã trên `master` có thể đã khác xa bản release nên cherry-pick dễ xung đột; bản sửa trên release chưa được test trong đúng ngữ cảnh khi viết | Dễ **quên lan truyền** về `master` hoặc release mới hơn, khiến lỗi quay lại ở bản sau; phải kiểm toán (Phần F) để chắc đã lan truyền đủ |

## Nếu quên lan truyền bản sửa sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện?

- `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"` chỉ còn **1** dòng thay vì 2.
- Vòng lặp kiểm tra hành vi in `0` cho `v1.1.0` (hoặc `release/lab05`) thay vì `1`.
- `git cherry -v origin/release/lab05 origin/release/lab04` hiện dấu `+` cho commit `fix: make search_by_title case-insensitive`: `release/lab05` chưa có bản tương đương.
