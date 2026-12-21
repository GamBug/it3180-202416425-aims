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
