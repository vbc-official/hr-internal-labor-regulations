#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="061"
SKILL_SLUG="hr-internal-labor-regulations"
REPO_URL="https://github.com/vbc-official/hr-internal-labor-regulations.git"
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
  printf '  - %s: %s\n' "Quy mô lao động và cơ cấu ca làm việc" "Tổng số NLĐ hiện tại (dưới 10 hay từ 10 trở lên), thời giờ làm việc, nghỉ ngơi theo đặc thù ngành."
  printf '  - %s: %s\n' "Danh mục hành vi vi phạm và hình thức kỷ luật" "Các hành vi vi phạm trật tự, bảo vệ tài sản, bí mật công nghệ/kinh doanh, mức độ xử lý tương ứng (khiển trách, kéo dài nâng lương, cách chức, sa thải)."
  printf '  - %s: %s\n' "Quy định về phòng chống quấy rối tình dục" "Khái niệm, hành vi nghiêm cấm, quy trình khiếu nại, xử lý và bảo vệ người tố cáo."
  printf '  - %s: %s\n' "Thông tin đại diện NLĐ và thẩm quyền xử lý" "Có Công đoàn cơ sở hay không; chức danh người có thẩm quyền xử lý kỷ luật lao động."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Toàn văn Nội quy lao động chuẩn 9 nội dung theo Điều 118 BLLĐ 2019 và Nghị định 145/2020/NĐ-CP."
  printf '%s\n' "2. [ ] Bộ hồ sơ đăng ký NQLĐ đầy đủ (Đơn đề nghị, Quyết định ban hành, Biên bản lấy ý kiến Công đoàn)."
  printf '%s\n' "3. [ ] Biên bản xác nhận phổ biến NQLĐ đến từng người lao động."
  printf '%s\n' "4. [ ] Lịch nhắc theo dõi 07 ngày phản hồi từ cơ quan đăng ký và ngày thứ 15 NQLĐ chính thức có hiệu lực."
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
