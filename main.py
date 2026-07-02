# **Test case 1**

# * **Dữ liệu gửi lên:** `order_id = 999`, `status = "PENDING"`
# * **Kết quả hiện tại:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "statusCode": 200,
#       "message": "Cập nhật thành công",
#       "data": null
#     }
#     ```
#   * Đồng thời in ra màn hình:

#     ```
#     Order not found!
#     ```
# * **Kết quả đúng mong muốn:**

#   * HTTP Status: **404 Not Found**
#   * Body:

#     ```json
#     {
#       "detail": "Order not found"
#     }
#     ```
# * **Lỗi phát hiện:** Khi không tìm thấy đơn hàng, chương trình chỉ `print()` thông báo mà không `raise HTTPException(404)`. Luồng xử lý vẫn tiếp tục chạy và trả về HTTP 200 OK, khiến Client hiểu nhầm rằng yêu cầu thành công.

# ---

# **Test case 2**

# * **Dữ liệu gửi lên:** `order_id = 1`, `status = "ERROR_CANCEL"`
# * **Kết quả hiện tại:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "error": "Trạng thái không hợp lệ"
#     }
#     ```
# * **Kết quả đúng mong muốn:**

#   * HTTP Status: **400 Bad Request**
#   * Body:

#     ```json
#     {
#       "detail": "Trạng thái không hợp lệ"
#     }
#     ```
# * **Lỗi phát hiện:** API xử lý lỗi bằng `return {"error": ...}` thay vì `raise HTTPException(400, ...)`, dẫn đến HTTP Status vẫn là **200 OK**, không đúng chuẩn RESTful.

# ---

# **Test case 3**

# * **Dữ liệu gửi lên:** `order_id = 1`, `status = "SHIPPING"`
# * **Kết quả hiện tại:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "statusCode": 200,
#       "message": "Cập nhật thành công",
#       "data": {
#         "id": 1,
#         "customer_name": "Nguyen Van A",
#         "status": "SHIPPING"
#       }
#     }
#     ```
# * **Kết quả đúng mong muốn:** Giống kết quả hiện tại.
# * **Lỗi phát hiện:** Không có lỗi ở trường hợp này. Tuy nhiên, danh sách trạng thái hợp lệ đang được viết trực tiếp (`["PENDING", "SHIPPING", "DELIVERED"]`), đây là **Magic Number/Magic Value**. Nên thay bằng `Enum` hoặc hằng số để dễ bảo trì và tránh sai sót khi mở rộng hệ thống.
