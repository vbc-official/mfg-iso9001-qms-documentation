#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "281",
  "slug": "mfg-iso9001-qms-documentation",
  "title": "Xây dựng hệ thống tài liệu Quản lý chất lượng ISO 9001:2015",
  "description": "Thiết kế cấu trúc hệ thống quản lý chất lượng (QMS) theo tiêu chuẩn ISO 9001:2015, từ Sổ tay/Bối cảnh tổ chức, Quy trình chuẩn (SOP), Quản trị rủi ro đến kế hoạch đánh giá nội bộ và xem xét của lãnh đạo.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sơ đồ tổ chức và phạm vi chứng nhận",
      "detail": "Các phòng ban, phân xưởng, địa điểm nhà máy và danh mục sản phẩm/dịch vụ nằm trong phạm vi áp dụng ISO 9001."
    },
    {
      "field": "Bản đồ quá trình hiện hữu",
      "detail": "Các hoạt động chính từ tiếp nhận yêu cầu khách hàng, mua hàng, sản xuất, kiểm tra chất lượng đến giao hàng và bảo hành."
    },
    {
      "field": "Chính sách và mục tiêu chất lượng",
      "detail": "Định hướng chiến lược của Ban giám đốc và các chỉ tiêu KPI chất lượng kỳ vọng theo từng bộ phận."
    },
    {
      "field": "Danh mục tài liệu, biểu mẫu đang dùng",
      "detail": "Các quy trình, hướng dẫn công việc và biểu mẫu ghi chép thực tế hiện có tại doanh nghiệp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tích bối cảnh tổ chức, các bên quan tâm và phạm vi QMS (Điều khoản 4)",
      "actions": [
        "Lập bảng phân tích bối cảnh nội bộ và bên ngoài (SWOT/PESTLE) cùng danh sách các bên quan tâm (Khách hàng, NCC, Cơ quan nhà nước, Nhân viên) và yêu cầu của họ.",
        "Xây dựng Sơ đồ tương tác quá trình (Process Interaction Map) phân rõ Quá trình lãnh đạo, Quá trình tạo sản phẩm cốt lõi và Quá trình hỗ trợ."
      ]
    },
    {
      "stepTitle": "Thiết lập Chính sách, Mục tiêu chất lượng và Quản trị rủi ro (Điều khoản 5 & 6)",
      "actions": [
        "Soạn thảo Chính sách chất lượng ngắn gọn, phù hợp định hướng doanh nghiệp và phân rã thành Mục tiêu chất lượng đo lường được (SMART) cho từng phòng ban.",
        "Xây dựng Sổ đăng ký rủi ro và cơ hội (Risk & Opportunity Register) cho từng quá trình kèm biện pháp kiểm soát."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa cấu trúc tài liệu 3-4 cấp và viết các quy trình cốt lõi (Điều khoản 7 & 8)",
      "actions": [
        "Thiết lập cấu trúc tài liệu: Cấp 1 (Chính sách/Sổ tay tóm tắt), Cấp 2 (Quy trình liên phòng ban - SOP), Cấp 3 (Hướng dẫn công việc - WI), Cấp 4 (Biểu mẫu/Hồ sơ ghi chép).",
        "Ban hành các quy trình bắt buộc theo thực tế vận hành: Kiểm soát thông tin dạng văn bản, Đào tạo năng lực, Mua hàng & Đánh giá NCC, Kiểm soát sản xuất & Truy xuất, Kiểm soát sản phẩm không phù hợp."
      ]
    },
    {
      "stepTitle": "Triển khai áp dụng, đào tạo và thu thập hồ sơ bằng chứng",
      "actions": [
        "Đào tạo nhận thức ISO 9001:2015 cho toàn thể nhân viên và hướng dẫn điền đúng biểu mẫu vận hành hằng ngày.",
        "Duy trì vận hành hệ thống ít nhất 2-3 tháng để tạo đủ hồ sơ bằng chứng (Records) trước khi đánh giá."
      ]
    },
    {
      "stepTitle": "Đánh giá nội bộ (Internal Audit) và Xem xét của lãnh đạo (Điều khoản 9 & 10)",
      "actions": [
        "Lập kế hoạch và thực hiện Đánh giá nội bộ chéo giữa các phòng ban, ghi nhận điểm không phù hợp (NC) và theo dõi đóng CAPA.",
        "Tổ chức cuộc họp Xem xét của lãnh đạo (Management Review) với đầy đủ đầu vào và đầu ra theo điều khoản 9.3 của tiêu chuẩn."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 'Viết những gì mình làm - Làm những gì đã viết - Lưu lại bằng chứng': Không sao chép quy trình mẫu rập khuôn nếu nhà máy không làm theo.",
    "Chu trình PDCA (Plan - Do - Check - Act) phải thể hiện xuyên suốt trong từng quy trình và bảng mục tiêu chất lượng.",
    "Mọi thông tin dạng văn bản (Documented Information) phải có mã hiệu, số phiên bản, ngày ban hành, người phê duyệt và quy tắc kiểm soát bản lỗi thời."
  ],
  "pitfalls": [
    "Sao chép bộ tài liệu ISO mẫu trên mạng quá dày đặc, không khớp với cách làm thực tế tại xưởng nên nhân viên đối phó khi có đoàn đánh giá.",
    "Thiếu bằng chứng về 'Tư duy dựa trên rủi ro' (Risk-based Thinking) và đánh giá hiệu quả sau đào tạo nhân sự.",
    "Họp Xem xét của lãnh đạo thiếu các nội dung đầu vào bắt buộc (hiệu suất NCC, phản hồi khách hàng, trạng thái rủi ro, kết quả đánh giá nội bộ)."
  ],
  "checklist": [
    "Bộ hồ sơ Bối cảnh tổ chức (SWOT), Danh sách các bên quan tâm, Phạm vi QMS và Sơ đồ tương tác quá trình.",
    "Chính sách chất lượng, Bảng theo dõi Mục tiêu chất lượng các phòng ban và Sổ đăng ký rủi ro (Risk Register).",
    "Danh mục tài liệu kiểm soát (Master List) kèm các SOP, Hướng dẫn công việc (WI) và Biểu mẫu cốt lõi.",
    "Hồ sơ Đánh giá nội bộ (Kế hoạch, Checklist, Báo cáo NC/CAR) và Biên bản Xem xét của lãnh đạo (Management Review)."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
