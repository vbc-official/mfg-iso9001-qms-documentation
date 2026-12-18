#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="281"
SKILL_SLUG="mfg-iso9001-qms-documentation"
REPO_URL="https://github.com/vbc-official/mfg-iso9001-qms-documentation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Sơ đồ tổ chức và phạm vi chứng nhận" "Các phòng ban, phân xưởng, địa điểm nhà máy và danh mục sản phẩm/dịch vụ nằm trong phạm vi áp dụng ISO 9001."
  printf '  - %s: %s\n' "Bản đồ quá trình hiện hữu" "Các hoạt động chính từ tiếp nhận yêu cầu khách hàng, mua hàng, sản xuất, kiểm tra chất lượng đến giao hàng và bảo hành."
  printf '  - %s: %s\n' "Chính sách và mục tiêu chất lượng" "Định hướng chiến lược của Ban giám đốc và các chỉ tiêu KPI chất lượng kỳ vọng theo từng bộ phận."
  printf '  - %s: %s\n' "Danh mục tài liệu, biểu mẫu đang dùng" "Các quy trình, hướng dẫn công việc và biểu mẫu ghi chép thực tế hiện có tại doanh nghiệp."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ hồ sơ Bối cảnh tổ chức (SWOT), Danh sách các bên quan tâm, Phạm vi QMS và Sơ đồ tương tác quá trình."
  printf '%s\n' "2. [ ] Chính sách chất lượng, Bảng theo dõi Mục tiêu chất lượng các phòng ban và Sổ đăng ký rủi ro (Risk Register)."
  printf '%s\n' "3. [ ] Danh mục tài liệu kiểm soát (Master List) kèm các SOP, Hướng dẫn công việc (WI) và Biểu mẫu cốt lõi."
  printf '%s\n' "4. [ ] Hồ sơ Đánh giá nội bộ (Kế hoạch, Checklist, Báo cáo NC/CAR) và Biên bản Xem xét của lãnh đạo (Management Review)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
