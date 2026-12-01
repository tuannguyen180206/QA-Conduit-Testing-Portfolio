# KẾ HOẠCH KIỂM THỬ (TEST PLAN)
**Dự án:** Realworld Conduit (Mạng xã hội bài viết)
**Giai đoạn:** Manual Testing 
**Người lập:** Nguyễn Anh Tuấn
**Vai trò:** QA/QC Engineer

---

## 1. Giới thiệu tổng quan (Overview)
Tài liệu này xác định chiến lược, phạm vi, môi trường và các tiêu chí kiểm thử thủ công cho hệ thống Realworld Conduit. Mục tiêu là đảm bảo chất lượng cho các luồng tính năng cốt lõi trước khi sản phẩm được phát hành.

## 2. Phạm vi kiểm thử (Test Scope)

### 2.1. In-Scope (Các tính năng được kiểm thử)
Quá trình kiểm thử sẽ tập trung vào 4 cụm tính năng chính của hệ thống:
1. **Authentication & Profile:**
   - Đăng ký tài khoản mới.
   - Đăng nhập/Đăng xuất.
   - Cập nhật thông tin cá nhân (Settings).
2. **Article Lifecycle (CRUD):**
   - Tạo bài viết mới.
   - Xem chi tiết bài viết.
   - Chỉnh sửa bài viết.
   - Xóa bài viết.
3. **Tương tác (Interactions):**
   - Thêm/Xóa bình luận trên bài viết.
   - Follow/Unfollow người dùng khác.
   - Favorite/Unfavorite bài viết.
4. **Global Feed & Phân trang:**
   - Hiển thị danh sách bài viết (Global Feed, Your Feed).
   - Lọc bài viết theo Tag, Tác giả, Favorite.
   - Phân trang danh sách bài viết.

### 2.2. Out-of-Scope (Các phần không kiểm thử trong giai đoạn này)
- Kiểm thử hiệu năng (Performance, Load, Stress Testing).
- Tích hợp CI/CD và Automation (Sẽ thực hiện ở Giai đoạn 4).
- Khả năng tương thích trên các thiết bị di động (Mobile App).

---

## 3. Chiến lược kiểm thử (Test Strategy)
- **Phương pháp tiếp cận:** Kiểm thử hộp đen (Black-box Testing).
- **Loại hình kiểm thử:** 
  - *Functional Testing (Kiểm thử chức năng):* Đảm bảo các luồng người dùng hoạt động đúng theo yêu cầu.
  - *UI/UX Testing:* Kiểm tra hiển thị giao diện, thông báo lỗi.
  - *Security QA (Kiểm thử bảo mật cơ bản):* Chèn payload XSS vào các trường nhập liệu Markdown (như Body của bài viết) để kiểm tra khả năng lọc dữ liệu của hệ thống.
- **Kỹ thuật thiết kế Test Case:** Phân vùng tương đương (ECP), Phân tích giá trị biên (BVA).

---

## 4. Môi trường kiểm thử (Test Environment)
- **Thiết bị:** Laptop.
- **Hệ điều hành:** Windows.
- **Trình duyệt (Browsers):** 
  - Google Chrome (Phiên bản mới nhất).
  - Mozilla Firefox (Phiên bản mới nhất).
- **Độ phân giải hiển thị:** 1920x1080 (Chuẩn Desktop).

---

## 5. Rủi ro và Biện pháp giảm thiểu (Risks & Mitigations)
| Rủi ro (Risk) | Mức độ | Biện pháp giảm thiểu (Mitigation) |
| :--- | :---: | :--- |
| **Môi trường Test/API không ổn định** gây gián đoạn quá trình thực thi test. | High | Giao tiếp ngay lập tức với Dev/DevOps để kiểm tra server; chuyển sang viết test case hoặc chuẩn bị test data trong lúc chờ đợi. |
| **Phát hiện bug Blocker/Critical** làm chặn toàn bộ luồng tạo bài viết hoặc đăng nhập. | High | Log bug với Priority cao nhất (Highest) và tag trực tiếp Developer phụ trách để hotfix ngay. |
| **Thiếu dữ liệu test (Test Data)** cho các kịch bản phân trang (cần >50 bài viết). | Medium | Viết script API ngắn để tự động tạo trước 50 bài viết thay vì tạo tay, tiết kiệm thời gian. |

---

## 6. Tiêu chí nghiệm thu (Exit Criteria)
Quá trình kiểm thử thủ công được coi là hoàn tất khi thỏa mãn các điều kiện sau:
- **100%** Test cases In-scope đã được thiết kế và review.
- **100%** Test cases đã được thực thi trên môi trường test.
- **0%** Bug ở mức độ `Blocker`, `Critical` hoặc `High` còn trạng thái Open.
- Các bug `Medium` và `Low` đã được log đầy đủ lên Jira và có kế hoạch fix ở sprint sau.