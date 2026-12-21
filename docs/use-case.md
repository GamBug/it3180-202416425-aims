# AIMS-mini – Biểu đồ use case

```mermaid
flowchart LR
    customer([Khách hàng])
    subgraph AIMS-mini
        uc1((Thêm đĩa vào giỏ))
        uc2((Bỏ đĩa khỏi giỏ))
        uc3((Xem giỏ hàng))
        uc4((Tìm đĩa theo tiêu đề))
        uc5((Xem tổng tiền))
    end
    customer --- uc1
    customer --- uc2
    customer --- uc3
    customer --- uc4
    uc3 -. include .-> uc5
```

| Use case | Hiện thực |
|---|---|
| Thêm đĩa vào giỏ | `Cart.add_dvd` (tối đa 20 đĩa) |
| Bỏ đĩa khỏi giỏ | `Cart.remove_dvd` |
| Xem giỏ hàng | `Cart.print_cart` |
| Tìm đĩa theo tiêu đề | `aims.search.search_by_title` |
| Xem tổng tiền | `Cart.total_cost` |
