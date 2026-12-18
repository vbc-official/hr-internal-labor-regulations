import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
