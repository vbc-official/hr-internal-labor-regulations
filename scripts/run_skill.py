#!/usr/bin/env python3
"""Python runner and input validator for hr-internal-labor-regulations."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "061",
  "slug": "hr-internal-labor-regulations",
  "title": "Soạn thảo và đăng ký Nội quy lao động tại Sở Lao động",
  "description": "Soạn thảo Nội quy lao động (NQLĐ) đầy đủ 9 nội dung bắt buộc theo Bộ luật Lao động 2019 và thực hiện thủ tục đăng ký NQLĐ tại cơ quan chuyên môn về lao động cấp tỉnh đúng thời hạn.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Quy mô lao động và cơ cấu ca làm việc",
      "detail": "Tổng số NLĐ hiện tại (dưới 10 hay từ 10 trở lên), thời giờ làm việc, nghỉ ngơi theo đặc thù ngành."
    },
    {
      "field": "Danh mục hành vi vi phạm và hình thức kỷ luật",
      "detail": "Các hành vi vi phạm trật tự, bảo vệ tài sản, bí mật công nghệ/kinh doanh, mức độ xử lý tương ứng (khiển trách, kéo dài nâng lương, cách chức, sa thải)."
    },
    {
      "field": "Quy định về phòng chống quấy rối tình dục",
      "detail": "Khái niệm, hành vi nghiêm cấm, quy trình khiếu nại, xử lý và bảo vệ người tố cáo."
    },
    {
      "field": "Thông tin đại diện NLĐ và thẩm quyền xử lý",
      "detail": "Có Công đoàn cơ sở hay không; chức danh người có thẩm quyền xử lý kỷ luật lao động."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Soạn thảo đủ 9 nhóm nội dung chủ yếu của NQLĐ",
      "actions": [
        "Bao gồm: Thời giờ làm việc nghỉ ngơi; Trật tự tại nơi làm việc; An toàn vệ sinh lao động; Phòng chống quấy rối tình dục; Bảo vệ tài sản và bí mật kinh doanh/công nghệ/SHTT; Trường hợp tạm thời chuyển NLĐ làm việc khác; Các hành vi vi phạm kỷ luật và hình thức xử lý; Trách nhiệm vật chất; Người có thẩm quyền xử lý kỷ luật.",
        "Chi tiết hóa rõ các hành vi có thể bị áp dụng hình thức sa thải (vì không có trong NQLĐ thì không được phép xử lý kỷ luật)."
      ]
    },
    {
      "stepTitle": "Lấy ý kiến của tổ chức đại diện người lao động tại cơ sở",
      "actions": [
        "Gửi dự thảo NQLĐ cho Ban chấp hành Công đoàn cơ sở (nếu có) để góp ý.",
        "Lập Biên bản góp ý hoặc văn bản xác nhận ý kiến của tổ chức đại diện NLĐ."
      ]
    },
    {
      "stepTitle": "Ban hành và chuẩn bị hồ sơ đăng ký NQLĐ",
      "actions": [
        "Người đại diện theo pháp luật ký Quyết định ban hành Nội quy lao động.",
        "Chuẩn bị bộ hồ sơ gồm: Văn bản đề nghị đăng ký NQLĐ, Nội quy lao động (bản chính), Văn bản góp ý của đại diện NLĐ (nếu có), và các văn bản quy định liên quan đến kỷ luật/trách nhiệm vật chất (nếu có dẫn chiếu)."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ đăng ký tại Sở Lao động (hoặc Ban quản lý KCN)",
      "actions": [
        "Nộp hồ sơ trong thời hạn 10 ngày kể từ ngày ban hành NQLĐ (trực tiếp, qua bưu chính hoặc cổng dịch vụ công trực tuyến).",
        "Theo dõi phản hồi trong 07 ngày làm việc: nếu Sở Lao động thông báo có điều khoản trái pháp luật thì sửa đổi, bổ sung và đăng ký lại."
      ]
    },
    {
      "stepTitle": "Công bố hiệu lực và phổ biến đến toàn thể NLĐ",
      "actions": [
        "NQLĐ có hiệu lực sau 15 ngày kể từ ngày cơ quan chuyên môn nhận được đầy đủ hồ sơ đăng ký.",
        "Thông báo toàn văn NQLĐ đến tất cả NLĐ, niêm yết tại nơi làm việc và lưu chữ ký xác nhận đã đọc/hiểu NQLĐ."
      ]
    }
  ],
  "rules": [
    "Ngưỡng bắt buộc đăng ký: Doanh nghiệp sử dụng từ 10 NLĐ trở lên bắt buộc có NQLĐ bằng văn bản và phải đăng ký với Sở Lao động trong 10 ngày kể từ ngày ban hành.",
    "Hiệu lực của NQLĐ = Ngày cơ quan nhà nước nhận đủ hồ sơ đăng ký hợp lệ + 15 ngày.",
    "Nguyên tắc vàng: Mọi hình thức xử lý kỷ luật lao động (nhất là sa thải) đều vô hiệu nếu hành vi vi phạm đó chưa được quy định cụ thể trong NQLĐ đã đăng ký hợp lệ."
  ],
  "pitfalls": [
    "Áp dụng NQLĐ để sa thải nhân viên khi NQLĐ chưa từng được đăng ký tại Sở Lao động hoặc chưa hết thời hạn 15 ngày chờ hiệu lực.",
    "Thiếu nội dung 'Phòng, chống quấy rối tình dục tại nơi làm việc' hoặc thiếu quy định 'Người có thẩm quyền xử lý kỷ luật' khiến hồ sơ bị trả về.",
    "Quy định hình thức kỷ luật phạt tiền, cắt lương thay cho 4 hình thức luật định (khiển trách, kéo dài thời hạn nâng lương, cách chức, sa thải)."
  ],
  "checklist": [
    "Toàn văn Nội quy lao động chuẩn 9 nội dung theo Điều 118 BLLĐ 2019 và Nghị định 145/2020/NĐ-CP.",
    "Bộ hồ sơ đăng ký NQLĐ đầy đủ (Đơn đề nghị, Quyết định ban hành, Biên bản lấy ý kiến Công đoàn).",
    "Biên bản xác nhận phổ biến NQLĐ đến từng người lao động.",
    "Lịch nhắc theo dõi 07 ngày phản hồi từ cơ quan đăng ký và ngày thứ 15 NQLĐ chính thức có hiệu lực."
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
