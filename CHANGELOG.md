# Changelog

Mọi thay đổi đáng chú ý của AIMS-mini được ghi ở đây.
Định dạng theo [Keep a Changelog](https://keepachangelog.com/vi/1.1.0/), đánh số theo [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-21

### Added
- `Cart.sort_by_title()` và `Cart.sort_by_cost()`.
- `search_by_category()` tìm đĩa theo thể loại.
- CI GitHub Actions chạy unit test cho mọi PR vào `master` và `release/**`.

## [1.0.1] - 2026-12-21

### Fixed
- `search_by_title()` không phân biệt hoa thường: tìm `"lion"` ra *The Lion King* (#23).

## [1.0.0] - 2026-12-21

### Added
- `Cart.print_cart()` in chi tiết giỏ hàng; giỏ trống in `The cart is empty` (#4).
- `search_by_title()` tìm đĩa theo tiêu đề (#5).
- `Cart.total_cost_with_discount()` tính tổng tiền sau giảm giá (#11).
- Thông báo thêm đĩa bằng tiếng Việt (#12).
- Pull request template, biểu đồ use case, unit test cho `Cart`.

### Changed
- Mã nguồn chuyển vào package `aims/` (#1).

### Fixed
- Giỏ hàng nhận đĩa thứ 21 (#8).
- Công thức giảm giá trả về số tiền được giảm thay vì tổng sau giảm; từ chối `percent` ngoài 0–100 (#10).

### Removed
- Hiển thị tiêu đề đĩa khi thêm vào giỏ (#13) được gỡ bằng revert (#14).
