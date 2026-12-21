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

## Kết quả thực hành

| Mục checklist | Bằng chứng |
|---|---|
| Hotfix tạo từ bản đã phát hành | `git switch -c hotfix/search-case-insensitive origin/release/lab04` → `python main.py` in `AIMS-mini v1.0.0` |
| Tái hiện lỗi trên `v1.0.0` (worktree) | `search_by_title([D('The Lion King')], 'lion')` → `[]` |
| `v1.0.1` trên `release/lab04`, `v1.1.0` trên `release/lab05` | PR #24 (base `release/lab04`), PR #26 (base `release/lab05`) |
| `diff --stat v1.0.0 v1.0.1` chỉ 4 tệp | xem bên dưới |
| 2 commit có `(cherry picked from ...)` | PR #25 (`master`), PR #26 (`release/lab05`) |
| Issue #23 Closed | PR #24 chỉ ghi `Refs #23` nên Issue vẫn mở; PR #25 vào `master` với `Fixes #23` thì Issue tự đóng |
| Vòng lặp kiểm tra in 1 cho cả 3 phiên bản | xem bên dưới |
| CI | PR #19 thêm `.github/workflows/ci.yml`; rule `master` bắt buộc check `test`. PR #20 (`bugfix/ci-demo`, cố ý làm hỏng `total_cost`): `test` **fail**, `mergeStateStatus = BLOCKED`, merge bị từ chối ("the base branch policy prohibits the merge"), nên PR bị đóng không merge |

### Xung đột khi cherry-pick

Cả `master` và `release/lab05` đã có `tests/test_search.py` (test `search_by_category` từ PR #21), còn bản sửa trên `release/lab04` cũng *tạo mới* tệp này, nên cherry-pick báo:

```
CONFLICT (add/add): Merge conflict in tests/test_search.py
```

`aims/search.py` tự merge được, vì `search_by_category` đã được đặt **phía trên** `search_by_title`, đúng lưu ý của bài.
Đã giải quyết xung đột bằng cách giữ cả hai lớp test, chạy lại `python -m unittest discover -s tests -v` (8 tests OK), rồi `git add` + `git cherry-pick --continue`.

### Phần F – Kiểm toán đa phiên bản

```
$ git log --all --oneline --grep "cherry picked from commit 0f108cfbeb9dd765faf4e48be91c571dec602795"
cce4458 fix: make search_by_title case-insensitive
a46e64d fix: make search_by_title case-insensitive
```

```
$ git tag --contains 0f108cfbeb9dd765faf4e48be91c571dec602795
v1.0.1
```

```
$ git cherry -v origin/master origin/release/lab04
+ 0f108cfbeb9dd765faf4e48be91c571dec602795 fix: make search_by_title case-insensitive
+ 3795ab2631d85b5987f1d96cf7805a452dae2af6 chore: bump version to 1.0.1
```

```
$ vòng lặp kiểm tra hành vi
v1.0.1   1
v1.1.0   1
master   1
```

```
$ git diff --stat v1.0.0 v1.0.1
CHANGELOG.md         |  5 +++++
 aims/__init__.py     |  2 +-
 aims/search.py       |  2 +-
 tests/test_search.py | 15 +++++++++++++++
 4 files changed, 22 insertions(+), 2 deletions(-)
```

```
$ git tag -n
v0.1.0          Lab 01 release
v0.2.0          Lab 02 release
v0.3.0          Lab 03 release
v1.0.0          AIMS-mini 1.0.0 - Lab 04 release
v1.0.1          AIMS-mini 1.0.1 - hotfix search_by_title
v1.1.0          AIMS-mini 1.1.0 - Lab 05 release
```

**Nhận xét về `git cherry`:** slide kỳ vọng dấu `-` cho commit sửa lỗi, nhưng ở đây là `+`.
`git cherry` so sánh *patch-id* (nội dung diff). Do phải giải quyết xung đột ở `tests/test_search.py`, diff của bản cherry-pick trên `master` khác diff gốc, nên Git không nhận ra hai commit tương đương.
Vì vậy dấu `+` của `git cherry` chỉ là *gợi ý* cần kiểm tra. Bằng chứng chắc chắn là dòng `(cherry picked from commit <FIX_SHA>)` do `-x` ghi lại (lệnh `git log --grep` ra đúng 2 commit), cộng với vòng lặp kiểm tra hành vi trên từng phiên bản.
