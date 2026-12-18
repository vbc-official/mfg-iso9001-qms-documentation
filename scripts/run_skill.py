#!/usr/bin/env python3
"""Python runner and input validator for mfg-iso9001-qms-documentation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
