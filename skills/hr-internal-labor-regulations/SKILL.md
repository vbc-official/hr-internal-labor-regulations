---
name: hr-internal-labor-regulations
description: >-
  Kích hoạt khi: Khi doanh nghiệp sử dụng từ 10 người lao động trở lên (bắt buộc phải ban hành NQLĐ bằng văn bản và đăng ký). Soạn thảo Nội quy lao động (NQLĐ) đầy đủ 9 nội dung bắt buộc theo Bộ luật Lao động 2019 và thực hiện thủ tục đăng ký NQLĐ tại cơ quan chuyên môn về lao động cấp tỉnh đúng thời hạn. Đầu ra: Toàn văn Nội quy lao động chuẩn 9 nội dung theo Điều 118 BLLĐ 2019 và Nghị định 145/2020/NĐ-CP.
---

# Soạn thảo và đăng ký Nội quy lao động tại Sở Lao động

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Repository:** `vbc-official/hr-internal-labor-regulations`

## 1. Khi nào kích hoạt
- Khi doanh nghiệp sử dụng từ 10 người lao động trở lên (bắt buộc phải ban hành NQLĐ bằng văn bản và đăng ký).
- Khi doanh nghiệp có sửa đổi, bổ sung NQLĐ hoặc cập nhật quy định mới về phòng chống quấy rối tình dục, bảo vệ tài sản và bí mật kinh doanh.
- Khi doanh nghiệp cần cơ sở pháp lý vững chắc để xử lý kỷ luật lao động và sa thải.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Bộ luật Lao động 2019 (Điều 118 đến Điều 121 về Nội quy lao động, đăng ký và hiệu lực của Nội quy lao động).
- Nghị định 145/2020/NĐ-CP (Điều 69 hướng dẫn chi tiết nội dung NQLĐ, đặc biệt là phòng chống quấy rối tình dục tại nơi làm việc).
- Nghị định 12/2022/NĐ-CP (quy định xử phạt vi phạm hành chính khi doanh nghiệp từ 10 lao động trở lên không có NQLĐ bằng văn bản hoặc không đăng ký).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Quy mô lao động và cơ cấu ca làm việc** | Tổng số NLĐ hiện tại (dưới 10 hay từ 10 trở lên), thời giờ làm việc, nghỉ ngơi theo đặc thù ngành. |
| **Danh mục hành vi vi phạm và hình thức kỷ luật** | Các hành vi vi phạm trật tự, bảo vệ tài sản, bí mật công nghệ/kinh doanh, mức độ xử lý tương ứng (khiển trách, kéo dài nâng lương, cách chức, sa thải). |
| **Quy định về phòng chống quấy rối tình dục** | Khái niệm, hành vi nghiêm cấm, quy trình khiếu nại, xử lý và bảo vệ người tố cáo. |
| **Thông tin đại diện NLĐ và thẩm quyền xử lý** | Có Công đoàn cơ sở hay không; chức danh người có thẩm quyền xử lý kỷ luật lao động. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Soạn thảo đủ 9 nhóm nội dung chủ yếu của NQLĐ
  - Bao gồm: Thời giờ làm việc nghỉ ngơi; Trật tự tại nơi làm việc; An toàn vệ sinh lao động; Phòng chống quấy rối tình dục; Bảo vệ tài sản và bí mật kinh doanh/công nghệ/SHTT; Trường hợp tạm thời chuyển NLĐ làm việc khác; Các hành vi vi phạm kỷ luật và hình thức xử lý; Trách nhiệm vật chất; Người có thẩm quyền xử lý kỷ luật.
  - Chi tiết hóa rõ các hành vi có thể bị áp dụng hình thức sa thải (vì không có trong NQLĐ thì không được phép xử lý kỷ luật).

### Bước 2: Lấy ý kiến của tổ chức đại diện người lao động tại cơ sở
  - Gửi dự thảo NQLĐ cho Ban chấp hành Công đoàn cơ sở (nếu có) để góp ý.
  - Lập Biên bản góp ý hoặc văn bản xác nhận ý kiến của tổ chức đại diện NLĐ.

### Bước 3: Ban hành và chuẩn bị hồ sơ đăng ký NQLĐ
  - Người đại diện theo pháp luật ký Quyết định ban hành Nội quy lao động.
  - Chuẩn bị bộ hồ sơ gồm: Văn bản đề nghị đăng ký NQLĐ, Nội quy lao động (bản chính), Văn bản góp ý của đại diện NLĐ (nếu có), và các văn bản quy định liên quan đến kỷ luật/trách nhiệm vật chất (nếu có dẫn chiếu).

### Bước 4: Nộp hồ sơ đăng ký tại Sở Lao động (hoặc Ban quản lý KCN)
  - Nộp hồ sơ trong thời hạn 10 ngày kể từ ngày ban hành NQLĐ (trực tiếp, qua bưu chính hoặc cổng dịch vụ công trực tuyến).
  - Theo dõi phản hồi trong 07 ngày làm việc: nếu Sở Lao động thông báo có điều khoản trái pháp luật thì sửa đổi, bổ sung và đăng ký lại.

### Bước 5: Công bố hiệu lực và phổ biến đến toàn thể NLĐ
  - NQLĐ có hiệu lực sau 15 ngày kể từ ngày cơ quan chuyên môn nhận được đầy đủ hồ sơ đăng ký.
  - Thông báo toàn văn NQLĐ đến tất cả NLĐ, niêm yết tại nơi làm việc và lưu chữ ký xác nhận đã đọc/hiểu NQLĐ.

## 5. Công thức & Quy tắc kiểm soát
- Ngưỡng bắt buộc đăng ký: Doanh nghiệp sử dụng từ 10 NLĐ trở lên bắt buộc có NQLĐ bằng văn bản và phải đăng ký với Sở Lao động trong 10 ngày kể từ ngày ban hành.
- Hiệu lực của NQLĐ = Ngày cơ quan nhà nước nhận đủ hồ sơ đăng ký hợp lệ + 15 ngày.
- Nguyên tắc vàng: Mọi hình thức xử lý kỷ luật lao động (nhất là sa thải) đều vô hiệu nếu hành vi vi phạm đó chưa được quy định cụ thể trong NQLĐ đã đăng ký hợp lệ.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Áp dụng NQLĐ để sa thải nhân viên khi NQLĐ chưa từng được đăng ký tại Sở Lao động hoặc chưa hết thời hạn 15 ngày chờ hiệu lực.
- [!] Thiếu nội dung 'Phòng, chống quấy rối tình dục tại nơi làm việc' hoặc thiếu quy định 'Người có thẩm quyền xử lý kỷ luật' khiến hồ sơ bị trả về.
- [!] Quy định hình thức kỷ luật phạt tiền, cắt lương thay cho 4 hình thức luật định (khiển trách, kéo dài thời hạn nâng lương, cách chức, sa thải).

### Checklist đầu ra bắt buộc
- [ ] Toàn văn Nội quy lao động chuẩn 9 nội dung theo Điều 118 BLLĐ 2019 và Nghị định 145/2020/NĐ-CP.
- [ ] Bộ hồ sơ đăng ký NQLĐ đầy đủ (Đơn đề nghị, Quyết định ban hành, Biên bản lấy ý kiến Công đoàn).
- [ ] Biên bản xác nhận phổ biến NQLĐ đến từng người lao động.
- [ ] Lịch nhắc theo dõi 07 ngày phản hồi từ cơ quan đăng ký và ngày thứ 15 NQLĐ chính thức có hiệu lực.
