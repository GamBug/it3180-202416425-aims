# Lab 04 – Trả lời câu hỏi thảo luận

Sinh viên: Phạm Gia Bảo – MSSV 202416425

## Vì sao chuẩn bị phát hành trên `master` trước, không sửa trên nhánh release?

- `release/*` không bao giờ merge ngược vào `master`. Nếu nâng phiên bản hoặc viết CHANGELOG trên nhánh release, `master` sẽ không có các thay đổi đó, phải chép tay hoặc cherry-pick, dễ lệch.
- Chuẩn bị trên `master` qua PR (`topic/prepare-release-1.0.0`) thì thay đổi được review như mọi thay đổi khác, rồi `release/lab04` chỉ việc **cắt ra** từ một `master` đã sẵn sàng. Nhánh release sinh ra đã đúng, không cần sửa.
- Nhánh release là baseline đóng băng: chỉ nhận hotfix, không nhận việc chuẩn bị.

## Vì sao `release/*` không merge vào `master`? So sánh với GitFlow

- Trong Release Flow, `master` luôn đi trước mọi nhánh release. Mọi thứ trên `release/lab04` đều đã có trên `master`, **trừ** commit chỉ dành cho dòng bảo trì đó (ví dụ `chore: bump version to 1.0.1`).
  Merge release vào `master` sẽ kéo cả các commit đó về, ví dụ số phiên bản 1.0.1 đè lên 1.1.0 và gây xung đột (đúng như Lab 05 Phần D).
- Bản sửa lỗi được đưa về `master` có chọn lọc bằng `cherry-pick -x`, chỉ đúng commit cần thiết và có truy vết.
- **GitFlow** thì ngược lại: có `develop` và `main`. Nhánh `release/*` tạo từ `develop`, khi xong merge vào **cả** `main` và `develop`; `hotfix/*` tạo từ `main` cũng merge vào cả hai.
  Cách này hợp với phát hành định kỳ một dòng sản phẩm, nhưng nhiều nhánh sống lâu, nhiều merge hai chiều, và khó bảo trì nhiều phiên bản song song.
  Release Flow chỉ có một nhánh sống lâu (`master`) và các nhánh release là dòng bảo trì độc lập.

## Vì sao lên 1.0.0 mà không phải 0.4.0?

- Theo SemVer, `0.y.z` là giai đoạn phát triển ban đầu, API có thể đổi bất cứ lúc nào (Lab 01–03 = `v0.1.0`–`v0.3.0`).
- Ở Lab 04, AIMS-mini lần đầu có một **bản phát hành chính thức**: có CHANGELOG, test, nhánh release được bảo vệ, tag và GitHub Release.
  Từ đây ta cam kết giữ tương thích cho API công khai (`Cart`, `search_by_title`...), và SemVer quy định cam kết đó bắt đầu ở `1.0.0`.
- Sau 1.0.0, quy tắc tăng số có ý nghĩa: sửa lỗi tăng PATCH (`1.0.1`), thêm tính năng tương thích tăng MINOR (`1.1.0`), phá vỡ tương thích tăng MAJOR (`2.0.0`).

## Kết quả thực hành

- `release/lab04` được bảo vệ bằng rule `release/*` (bắt buộc PR, không bypass, cấm force push và xóa). Push thẳng bị chặn:

  ```
  remote: error: GH006: Protected branch update failed for refs/heads/release/lab04.
  remote: - Changes must be made through a pull request.
  ```

- Tag annotated (`git tag -n`):

  ```
  v0.1.0          Lab 01 release
  v0.2.0          Lab 02 release
  v0.3.0          Lab 03 release
  v1.0.0          AIMS-mini 1.0.0 - Lab 04 release
  ```

- `v1.0.0` trùng đầu `release/lab04` (`f533edd`). GitHub Release: https://github.com/GamBug/it3180-202416425-aims/releases/tag/v1.0.0
- `feature/sort-cart` (PR #17) merge vào `master` sau khi cắt release: `sort_by_cost` có trên `master`, không có trên `release/lab04`.

### Phần F – Status accounting (chạy sau khi merge PR #17)

```
$ git log --oneline release/lab04..master
246c602 Merge pull request #17 from GamBug/feature/sort-cart
d93a7ef feat: add sort_by_title and sort_by_cost to Cart
```

```
$ git log --oneline master..release/lab04
(rỗng)
```

```
$ git diff --stat v0.3.0 v1.0.0
CHANGELOG.md          | 25 +++++++++++++++++++++++++
 aims/__init__.py      |  2 ++
 docs/answers-lab04.md | 25 +++++++++++++++++++++++++
 main.py               |  2 ++
 4 files changed, 54 insertions(+)
```

```
$ git diff --stat v1.0.0 master
CHANGELOG.md       |  3 +++
 aims/cart.py       |  8 ++++++++
 tests/test_cart.py | 17 +++++++++++++++++
 3 files changed, 28 insertions(+)
```

```
$ git describe --tags
v1.0.0-2-g246c602
```

```
$ git log --oneline --no-merges v0.3.0..v1.0.0
bfdfe7c docs: add answers for lab 04
4f41bb8 chore: prepare release 1.0.0
```

### Phần G – Tái tạo phiên bản cũ và kiểm toán v1.0.0

- `git switch --detach v0.2.0 && python main.py` → chạy được bản Lab 02 (in giỏ hàng, `Total cost: 63.89 $`).
- `git worktree add ../aims-v1.0.0 v1.0.0` → `python -m unittest discover -s tests`: `Ran 4 tests in 0.000s OK`.
- `git archive --format=zip --prefix=aims-1.0.0/ -o ../aims-1.0.0.zip v1.0.0` → 21 mục trong zip.
- `git show v1.0.0:aims/__init__.py` → `__version__ = "1.0.0"`.
- `git ls-tree -r --name-only v1.0.0` chỉ có mã nguồn, test, tài liệu, cấu hình; **không** có `__pycache__/`, `.venv/`, `*.zip`.
- CHANGELOG ⇔ mã nguồn: mọi mục trong `[1.0.0]` đều có trong `v1.0.0` (`print_cart`, `search_by_title`, `total_cost_with_discount`, giới hạn 20 đĩa).
