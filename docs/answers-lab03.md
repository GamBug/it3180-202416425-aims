# Lab 03 – Trả lời câu hỏi thảo luận

Sinh viên: Phạm Gia Bảo – MSSV 202416425

## Kết quả thực hành

| Phần | Bằng chứng |
|---|---|
| A – Bugfix từ `master` | Issue #8 → nhánh `bugfix/cart-limit-off-by-one` → commit `test:` (FAIL) đứng trước `fix:` (PASS, "Fixes #8") → PR #9 merge → Issue #8 **Closed** |
| B – Bugfix từ `feature/*` | PR #10 `bugfix/discount-calculation` có base **`feature/discount`**; sau đó PR #11 đưa `feature/discount` vào `master` |
| C – Xung đột | PR #13 báo `CONFLICTING` sau khi PR #12 merge; giải quyết bằng `git merge origin/master` |
| D – Hoàn tác | Luyện `reset --soft/--mixed/--hard` + `reflog` trên nhánh nháp không push; gỡ PR #13 bằng `git revert -m 1` qua PR #14 |
| Test trên `master` | `python -m unittest discover -s tests` → `Ran 4 tests ... OK` |

Test tái hiện lỗi chạy trước khi sửa:

```
FAIL: test_add_dvd_until_full (test_cart.CartTest.test_add_dvd_until_full)
AssertionError: True is not false
```

Xung đột ở `aims/cart.py`:

```
<<<<<<< HEAD
        print(f"The disc '{dvd.title}' has been added")
=======
        print("Đã thêm đĩa vào giỏ hàng")
>>>>>>> origin/master
```

Kết hợp ý đồ của cả hai bên thành `print(f"Đã thêm đĩa '{dvd.title}' vào giỏ hàng")`, chạy lại test (4 OK), rồi `git add` + `git commit`.

Thử revert merge commit mà không có `-m`:

```
error: commit c157837232596776b853072d3e6d337229189509 is a merge but no -m option was given.
```

## Merge base là gì?

Merge base là **tổ tiên chung gần nhất** của hai nhánh (`git merge-base A B`).
Git so sánh mỗi bên với merge base (three-way merge): chỗ chỉ một bên đổi thì lấy bên đó, chỗ **cả hai bên cùng đổi khác nhau** thì báo xung đột.
Ở Phần C, merge base có dòng `print("The disc has been added")`. `master` đổi nó thành tiếng Việt, còn `feature/show-added-title` đổi nó thành câu có tiêu đề, nên Git không tự chọn được.
Đồng bộ thường xuyên với `master` giúp merge base mới hơn, nên khoảng khác biệt ngắn và ít xung đột hơn.

## Vì sao `master` / `release/*` phải dùng revert?

- `reset` dời con trỏ nhánh, tức **viết lại lịch sử**. Trên nhánh đã chia sẻ, mọi người đã có commit cũ: muốn đẩy lên phải `--force` (bị branch protection chặn), và người khác sẽ bị lệch lịch sử hoặc làm sống lại commit đã xóa.
- `revert` tạo **commit mới đảo ngược** thay đổi: lịch sử chỉ tiến lên, vẫn đi qua PR và review, và còn dấu vết ai gỡ cái gì, vì sao (truy vết SCM).
- Với merge commit phải dùng `-m 1` để chỉ rõ cha thứ nhất (`master`) là "dòng chính" cần giữ.
- `reset` chỉ dùng cho commit **chưa push** trên nhánh riêng, như nhánh nháp `topic/undo-practice`. Ở đó `reflog` vẫn tìm lại được commit "đã mất" sau `reset --hard`.

## Ghi chú về reset

| Lệnh | Commit | Thay đổi về đâu |
|---|---|---|
| `git reset --soft HEAD~1` | bỏ | staging (`M  undo-notes.txt`) |
| `git reset --mixed HEAD~1` | bỏ | working dir (` M undo-notes.txt`) |
| `git reset --hard HEAD~1` | bỏ | **xóa** thay đổi; lấy lại bằng `git reflog` + `git reset --hard <sha>` |
