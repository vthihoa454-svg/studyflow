# StudyFlow — Chính sách quyền riêng tư

Cập nhật lần cuối: 12 tháng 12, 2026

Chính sách này mô tả thông tin StudyFlow xử lý khi bạn đăng nhập và sử dụng hệ thống quản lý công việc học tập.

## Thông tin được xử lý

- **Đăng nhập Google:** Khi bạn chọn đăng nhập, StudyFlow nhận mã định danh tài khoản, tên và địa chỉ email do Google cung cấp. Tên và email được dùng để hiển thị tài khoản; mã định danh được dùng để tách dữ liệu của từng tài khoản. StudyFlow không nhận hoặc lưu mật khẩu Google của bạn.
- **Dữ liệu học tập:** Công việc, môn học, lịch học, lịch kiểm tra, mô tả, hạn hoàn thành, trạng thái và mức ưu tiên được lưu trong bộ nhớ cục bộ của trình duyệt trên thiết bị bạn sử dụng. Dữ liệu này không tự đồng bộ giữa các trình duyệt hoặc thiết bị.
- **Đồng bộ Google Calendar (tùy chọn):** Chỉ khi bạn chủ động kết nối Google Calendar, StudyFlow yêu cầu quyền `calendar.events`. Ứng dụng tạo, cập nhật hoặc xóa các sự kiện do StudyFlow quản lý trong lịch chính của bạn. Nội dung đồng bộ có thể gồm tiêu đề, mô tả, môn học, mức ưu tiên và ngày/giờ. Ứng dụng chỉ tìm các sự kiện đã được đánh dấu là do StudyFlow tạo và thuộc tài khoản hiện tại; không dùng chức năng này để đọc các sự kiện khác của bạn. Mã truy cập Calendar chỉ được giữ trong bộ nhớ của trang trong phiên hiện tại.

## Cách sử dụng và lưu trữ thông tin

Thông tin tài khoản được dùng để xác thực, hiển thị hồ sơ và giữ dữ liệu học tập riêng biệt giữa các tài khoản. Dữ liệu học tập được lưu bằng `localStorage` trong trình duyệt, không được gửi tới máy chủ StudyFlow để lưu trữ. Nếu bạn bật đồng bộ Calendar, những nội dung cần thiết sẽ được gửi trực tiếp từ trình duyệt tới Google Calendar để thực hiện thao tác bạn yêu cầu.

Google xử lý thông tin đăng nhập và dữ liệu Calendar theo [Chính sách quyền riêng tư của Google](https://policies.google.com/privacy). StudyFlow được lưu trữ trên Streamlit Cloud; việc sử dụng dịch vụ này cũng tuân theo [Chính sách quyền riêng tư của Streamlit](https://streamlit.io/privacy-policy).

## Lưu giữ và xóa dữ liệu

Dữ liệu học tập cục bộ được giữ trong trình duyệt cho đến khi bạn xóa dữ liệu trang web hoặc xóa các mục trong StudyFlow. Đăng xuất không tự xóa dữ liệu đó. Dữ liệu đã đồng bộ cần được xóa trong Google Calendar; bạn cũng có thể thu hồi quyền Calendar của StudyFlow trong phần quản lý kết nối ứng dụng của Tài khoản Google.

## Liên hệ

Nếu có câu hỏi về quyền riêng tư hoặc muốn yêu cầu hỗ trợ, hãy liên hệ **vthihoa454@gmail.com**.
