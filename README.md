# StudyFlow

Ứng dụng web quản lý công việc học tập cá nhân. Giao diện chạy trên trình duyệt,
dữ liệu được lưu bằng `localStorage`. Có thể chạy độc lập hoặc triển khai qua
Streamlit Community Cloud.

## Chạy ứng dụng

1. Mở thư mục `studyflow` trong VS Code.
2. Mở `index.html` trên trình duyệt. Nếu đã cài tiện ích Live Server, nhấn chuột phải vào `index.html` và chọn **Open with Live Server**.
3. Hoặc mở terminal tại thư mục workspace và chạy:

   ```powershell
   python -m http.server 8000 --directory studyflow
   ```

4. Truy cập <http://localhost:8000>.

Ứng dụng không cần cài thư viện ở chế độ tĩnh. Các công việc, môn học, lịch và
tên hiển thị được lưu trên trình duyệt hiện tại. Pomodoro có 25 phút học và
5 phút nghỉ.

## Triển khai Streamlit công khai

1. Tạo một repository GitHub riêng tên `studyflow` và đặt **Public**. Không
   đưa toàn bộ workspace hiện tại lên GitHub vì workspace còn chứa ứng dụng và
   dữ liệu điểm danh khác.
2. Đẩy riêng nội dung thư mục này lên repository mới.
3. Đăng nhập tại <https://share.streamlit.io/> bằng GitHub và chọn **Create app**.
4. Chọn repository vừa tạo, nhánh `main`, và tệp khởi chạy
   `streamlit_app.py` ở thư mục gốc.
5. Chọn **Deploy**. Sau khi triển khai, Streamlit cấp URL dạng
   `https://studyflow-<tên-tài-khoản>.streamlit.app`.

Tệp `streamlit_app.py` hiển thị giao diện trực tiếp trong trang Streamlit
(không nhúng iframe). JavaScript ứng dụng được tải từ bản phát hành cố định trên
jsDelivr; giao diện vẫn chạy trên origin của Streamlit để Google OAuth nhận
đúng địa chỉ ứng dụng.

Để tạo một app thứ hai từ cùng repository, chọn `streamlit_app_second.py` làm
tệp khởi chạy. Mỗi app có Secrets riêng; thêm Secrets và cập nhật OAuth origin
cùng redirect URI theo URL mới của app thứ hai.

## Đăng nhập Google an toàn

Ứng dụng Streamlit yêu cầu đăng nhập bằng Google OIDC trước khi hiển thị nội
dung. Đăng nhập thật cần một OAuth client do chủ sở hữu tạo:

1. Trong Google Cloud Console, cấu hình OAuth consent screen cho ứng dụng
   **External**. Nếu đang để chế độ Testing, thêm tài khoản Google sẽ đăng nhập
   vào danh sách test users.
2. Tạo OAuth Client ID loại **Web application**.
3. Thêm URL gốc `https://studyflow-ylzkhxuubzwjxtcnmebzui.streamlit.app` vào
   **Authorized JavaScript origins**.
4. Thêm
   `https://studyflow-ylzkhxuubzwjxtcnmebzui.streamlit.app/oauth2callback`
   vào **Authorized redirect URIs**.
5. Trong Streamlit Community Cloud, mở **App settings → Secrets** và thêm
   các khóa trong `secrets.toml.example`, thay bằng Client ID, Client Secret
   và một `cookie_secret` ngẫu nhiên do bạn tự tạo. Không commit các giá trị
   thật vào GitHub.
6. Khởi động lại ứng dụng. Người dùng chọn **Tiếp tục với Google**; nút
   **Đăng xuất** kết thúc phiên StudyFlow.

Ứng dụng đặt tên vùng lưu `localStorage` theo mã tài khoản đã băm để tách dữ
liệu giữa các tài khoản trên cùng trình duyệt. Dữ liệu học tập vẫn lưu cục bộ
trên trình duyệt, không đồng bộ giữa thiết bị và không nằm trong cơ sở dữ liệu
phía máy chủ.

## Thời hạn, nhắc nhở và Google Calendar

Hạn hoàn thành của mỗi công việc xuất hiện trên lịch ở chế độ ngày, tuần và
tháng. Mở lịch ngày/tuần để thêm riêng từng công việc hoặc sự kiện vào Google
Calendar. Nút **Xuất .ics** tải bản lịch để nhập thủ công; đây là thao tác một
lần, không tự cập nhật.

Để đồng bộ trực tiếp một chiều từ StudyFlow sang lịch chính Google Calendar:

1. Trong Google Cloud Console, bật **Google Calendar API** cho cùng project
   OAuth đang dùng để đăng nhập.
2. Ở màn hình đồng ý OAuth, thêm scope
   `https://www.googleapis.com/auth/calendar.events`. Nếu ứng dụng đang ở chế độ
   Testing, thêm tài khoản sử dụng vào danh sách test users. Google có thể yêu
   cầu xác minh ứng dụng trước khi mở quyền này cho công chúng.
3. Trong **APIs & Services → Credentials**, mở OAuth Client ID kiểu Web
   application và thêm origin triển khai
   `https://studyflow-ylzkhxuubzwjxtcnmebzui.streamlit.app` vào **Authorized
   JavaScript origins**. Giữ nguyên redirect URI đang dùng cho đăng nhập
   Streamlit.
4. Trong StudyFlow, vào **Thời gian biểu** → **Kết nối Google** và chấp thuận
   quyền tạo, sửa, xóa các sự kiện do StudyFlow tạo trên lịch Google của bạn.
   Chọn đúng tài khoản Google đang dùng cho lịch.
5. Khi kết nối còn hiệu lực, thêm/sửa/xóa công việc và lịch sẽ được đồng bộ.
   Sau khi tải lại trang hoặc khi quyền truy cập hết hạn, bấm **Kết nối lại**
   để đồng bộ tiếp. Có thể bấm nút đồng bộ để gửi lại toàn bộ dữ liệu hiện có.

StudyFlow chỉ xóa các sự kiện được chính StudyFlow đánh dấu là của ứng dụng;
sự kiện khác trong Google Calendar không bị thay đổi. Nếu trước đây đã nhập
tệp `.ics` hoặc từng thêm mục thủ công, hãy xóa các mục StudyFlow cũ trong
Google Calendar trước lần đồng bộ đầu tiên để tránh trùng lặp.

Đây là đồng bộ một chiều, không đọc thay đổi thực hiện trực tiếp trong Google
Calendar về lại StudyFlow. Dữ liệu StudyFlow vẫn được lưu trong trình duyệt
riêng của từng thiết bị; đồng bộ Google Calendar không biến các công việc đó
thành cơ sở dữ liệu dùng chung giữa các thiết bị.

StudyFlow hiện nhắc trong ứng dụng trước hạn một ngày và vào ngày đến hạn khi
trang được mở; thông báo trình duyệt cần được cấp quyền. Tệp `.ics` có kèm
nhắc trước hạn một ngày. Để nhận thông báo trên điện thoại sau khi nhập
deadline vào Google Calendar, hãy bật thông báo của lịch đó trong Google
Calendar. Gửi email Gmail tự động trực tiếp từ StudyFlow chưa được bật: Google
yêu cầu quyền OAuth gửi thư và ứng dụng cần một dịch vụ phía máy chủ có thể
lưu lịch công việc và chạy đúng thời điểm; hiện dữ liệu chỉ được lưu trong
trình duyệt của người dùng. Không cần cấp quyền Gmail để dùng đồng bộ Calendar.

### Tính năng tập trung theo deadline

Trong lịch ngày/tuần, chọn **🍅 25 phút** bên cạnh deadline để bắt đầu một phiên
Pomodoro gắn với đúng công việc đó. Cách này giúp bắt đầu việc đang đến hạn
thay vì chỉ xem danh sách nhiệm vụ.
