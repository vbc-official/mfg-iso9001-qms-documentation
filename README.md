# Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-iso9001-qms-documentation` | **Giấy phép:** MIT

Thiết kế cấu trúc hệ thống quản lý chất lượng (QMS) theo tiêu chuẩn ISO 9001:2015, từ Sổ tay/Bối cảnh tổ chức, Quy trình chuẩn (SOP), Quản trị rủi ro đến kế hoạch đánh giá nội bộ và xem xét của lãnh đạo.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị xây dựng mới hệ thống ISO 9001:2015 để nâng cao quản trị nội bộ hoặc đáp ứng yêu cầu đấu thầu, xuất khẩu.
- Hệ thống tài liệu ISO cũ quá rườm rà, mang tính hình thức, cần tinh gọn lại sát với vận hành thực tế của nhà máy.
- Cần chuẩn bị hồ sơ chứng minh sự tuân thủ trước kỳ đánh giá chứng nhận (Certification Audit) hoặc đánh giá giám sát hằng năm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-iso9001-qms-documentation` để thực hiện: Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Tiêu chuẩn quốc tế ISO 9001:2015 (tương đương TCVN ISO 9001:2015) cấu trúc bậc cao HLS gồm 10 điều khoản (từ điều khoản 4 đến 10).
- Tiêu chuẩn ISO 19011:2018 hướng dẫn đánh giá hệ thống quản lý.
- 7 nguyên tắc quản lý chất lượng ISO: Hướng vào khách hàng, Sự lãnh đạo, Sự tham gia của mọi người, Tiếp cận theo quá trình, Cải tiến, Quyết định dựa trên bằng chứng, Quản lý mối quan hệ.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sơ đồ tổ chức và phạm vi chứng nhận** | Các phòng ban, phân xưởng, địa điểm nhà máy và danh mục sản phẩm/dịch vụ nằm trong phạm vi áp dụng ISO 9001. |
| **Bản đồ quá trình hiện hữu** | Các hoạt động chính từ tiếp nhận yêu cầu khách hàng, mua hàng, sản xuất, kiểm tra chất lượng đến giao hàng và bảo hành. |
| **Chính sách và mục tiêu chất lượng** | Định hướng chiến lược của Ban giám đốc và các chỉ tiêu KPI chất lượng kỳ vọng theo từng bộ phận. |
| **Danh mục tài liệu, biểu mẫu đang dùng** | Các quy trình, hướng dẫn công việc và biểu mẫu ghi chép thực tế hiện có tại doanh nghiệp. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Sơ đồ tổ chức và phạm vi chứng nhận": "<Các phòng ban, phân xưởng, địa điểm nhà máy và d>",
  "Bản đồ quá trình hiện hữu": "<Các hoạt động chính từ tiếp nhận yêu cầu khách h>",
  "Chính sách và mục tiêu chất lượng": "<Định hướng chiến lược của Ban giám đốc và các ch>",
  "Danh mục tài liệu, biểu mẫu đang dùng": "<Các quy trình, hướng dẫn công việc và biểu mẫu g>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân tích bối cảnh tổ chức, các bên quan tâm và phạm vi QMS (Điều khoản 4)
  - Lập bảng phân tích bối cảnh nội bộ và bên ngoài (SWOT/PESTLE) cùng danh sách các bên quan tâm (Khách hàng, NCC, Cơ quan nhà nước, Nhân viên) và yêu cầu của họ.
  - Xây dựng Sơ đồ tương tác quá trình (Process Interaction Map) phân rõ Quá trình lãnh đạo, Quá trình tạo sản phẩm cốt lõi và Quá trình hỗ trợ.

### Bước 2: Thiết lập Chính sách, Mục tiêu chất lượng và Quản trị rủi ro (Điều khoản 5 & 6)
  - Soạn thảo Chính sách chất lượng ngắn gọn, phù hợp định hướng doanh nghiệp và phân rã thành Mục tiêu chất lượng đo lường được (SMART) cho từng phòng ban.
  - Xây dựng Sổ đăng ký rủi ro và cơ hội (Risk & Opportunity Register) cho từng quá trình kèm biện pháp kiểm soát.

### Bước 3: Chuẩn hóa cấu trúc tài liệu 3-4 cấp và viết các quy trình cốt lõi (Điều khoản 7 & 8)
  - Thiết lập cấu trúc tài liệu: Cấp 1 (Chính sách/Sổ tay tóm tắt), Cấp 2 (Quy trình liên phòng ban - SOP), Cấp 3 (Hướng dẫn công việc - WI), Cấp 4 (Biểu mẫu/Hồ sơ ghi chép).
  - Ban hành các quy trình bắt buộc theo thực tế vận hành: Kiểm soát thông tin dạng văn bản, Đào tạo năng lực, Mua hàng & Đánh giá NCC, Kiểm soát sản xuất & Truy xuất, Kiểm soát sản phẩm không phù hợp.

### Bước 4: Triển khai áp dụng, đào tạo và thu thập hồ sơ bằng chứng
  - Đào tạo nhận thức ISO 9001:2015 cho toàn thể nhân viên và hướng dẫn điền đúng biểu mẫu vận hành hằng ngày.
  - Duy trì vận hành hệ thống ít nhất 2-3 tháng để tạo đủ hồ sơ bằng chứng (Records) trước khi đánh giá.

### Bước 5: Đánh giá nội bộ (Internal Audit) và Xem xét của lãnh đạo (Điều khoản 9 & 10)
  - Lập kế hoạch và thực hiện Đánh giá nội bộ chéo giữa các phòng ban, ghi nhận điểm không phù hợp (NC) và theo dõi đóng CAPA.
  - Tổ chức cuộc họp Xem xét của lãnh đạo (Management Review) với đầy đủ đầu vào và đầu ra theo điều khoản 9.3 của tiêu chuẩn.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 'Viết những gì mình làm - Làm những gì đã viết - Lưu lại bằng chứng': Không sao chép quy trình mẫu rập khuôn nếu nhà máy không làm theo.
- Chu trình PDCA (Plan - Do - Check - Act) phải thể hiện xuyên suốt trong từng quy trình và bảng mục tiêu chất lượng.
- Mọi thông tin dạng văn bản (Documented Information) phải có mã hiệu, số phiên bản, ngày ban hành, người phê duyệt và quy tắc kiểm soát bản lỗi thời.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Sao chép bộ tài liệu ISO mẫu trên mạng quá dày đặc, không khớp với cách làm thực tế tại xưởng nên nhân viên đối phó khi có đoàn đánh giá.
- [!] Thiếu bằng chứng về 'Tư duy dựa trên rủi ro' (Risk-based Thinking) và đánh giá hiệu quả sau đào tạo nhân sự.
- [!] Họp Xem xét của lãnh đạo thiếu các nội dung đầu vào bắt buộc (hiệu suất NCC, phản hồi khách hàng, trạng thái rủi ro, kết quả đánh giá nội bộ).

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ Bối cảnh tổ chức (SWOT), Danh sách các bên quan tâm, Phạm vi QMS và Sơ đồ tương tác quá trình.
- [ ] Chính sách chất lượng, Bảng theo dõi Mục tiêu chất lượng các phòng ban và Sổ đăng ký rủi ro (Risk Register).
- [ ] Danh mục tài liệu kiểm soát (Master List) kèm các SOP, Hướng dẫn công việc (WI) và Biểu mẫu cốt lõi.
- [ ] Hồ sơ Đánh giá nội bộ (Kế hoạch, Checklist, Báo cáo NC/CAR) và Biên bản Xem xét của lãnh đạo (Management Review).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-iso9001-qms-documentation.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-iso9001-qms-documentation` (Windows) hoặc `~/.gemini/config/plugins/mfg-iso9001-qms-documentation` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-iso9001-qms-documentation/` vào `.agents/skills/mfg-iso9001-qms-documentation` hoặc `.claude/skills/mfg-iso9001-qms-documentation`.

### Cấu trúc tệp trong Repository
```text
mfg-iso9001-qms-documentation/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-iso9001-qms-documentation/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
