# Lab 02 – Trả lời câu hỏi thảo luận

Sinh viên: Phạm Gia Bảo – MSSV 202416425

## Thiết lập đã làm

- Branch protection cho `master`: bắt buộc PR, *Dismiss stale approvals*, *Do not allow bypassing* (áp cả cho admin).
  Làm một mình nên *Require approvals = 0*; mọi thay đổi vẫn bắt buộc đi qua PR.
- Push thẳng bị chặn:

  ```
  remote: error: GH006: Protected branch update failed for refs/heads/master.
  remote: - Changes must be made through a pull request.
  ```

- Bật cả 3 kiểu merge và *Automatically delete head branches*.
- Dev 2 được mô phỏng bằng bản clone thứ hai `aims-dev2`.
- Không có partner nên review ở PR #4 là review comment trên dòng `def print_cart`
  (tác giả PR không thể tự *Request changes* hoặc *Approve*). Comment được trả lời, sửa bằng commit mới, rồi *Resolve conversation*.

## Lịch sử thể hiện đủ 3 kiểu merge

```
* dccd433 docs: add use case diagram
* 6133a7b feat: add search_by_title (#5)
*   ee5a3e9 Merge pull request #4 from GamBug/feature/cart-print
|\  
| * 5935582 feat: handle empty cart in print_cart
| * 58c3815 feat: show cart details in demo program
| * 71f3edd feat: add print_cart to Cart
|/  
*   bd6a555 Merge pull request #3 from GamBug/topic/pr-template
|\  
| * 8b92e64 docs: add pull request template
```

- PR #3, #4: *Create a merge commit*. Commit chi tiết được giữ và có merge commit.
- PR #5: *Squash and merge*, gộp thành một commit `feat: add search_by_title (#5)`.
- PR #6: *Rebase and merge*. Commit được chép lên đầu `master` với SHA mới, lịch sử tuyến tính.

## Vì sao phải đồng bộ `master` trước khi gửi PR?

Nhánh `feature/search-by-title` được tạo từ `master` cũ, khi chưa có `print_cart`.
Merge `origin/master` vào nhánh trước khi PR giúp:

- phát hiện và giải quyết xung đột ngay trên nhánh của mình, không phải trên `master`;
- kiểm tra **bản tích hợp thật** (mã của mình cộng với mã mới nhất của người khác): `python main.py` vẫn in `Total cost: 63.89 $`;
- reviewer xem đúng thứ sẽ được merge: "thứ được duyệt = thứ được tích hợp".

## Khi nào không được rebase?

Không rebase commit **đã chia sẻ**, tức đã push lên nhánh mà người khác đang dùng hoặc đã dựa vào (`master`, `release/*`, nhánh làm chung).
Rebase tạo SHA mới, buộc phải `push --force`, làm lịch sử của người khác lệch và có thể làm mất commit của họ.
Chỉ rebase nhánh riêng chưa ai dùng; nếu buộc phải đẩy lại thì dùng `--force-with-lease`.

## `feature/*` khác `topic/*` ra sao?

- `feature/<tên>`: một **tính năng** của sản phẩm, có thay đổi hành vi người dùng thấy (ví dụ `feature/cart-print`).
- `topic/<mô-tả>`: một **chủ đề** không phải tính năng, như tài liệu, template, cấu hình hay chuẩn bị phát hành (ví dụ `topic/pr-template`, `topic/use-case-diagram`).
- Cả hai đều tạo từ `master`, merge về `master` qua PR và xóa sau khi merge. Khác nhau ở mục đích, nên tên nhánh cho biết ngay loại thay đổi.
