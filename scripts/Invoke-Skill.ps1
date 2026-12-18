<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-internal-labor-regulations.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-internal-labor-regulations'
)

$ErrorActionPreference = 'Stop'
$SkillId = '061'
$SkillSlug = 'hr-internal-labor-regulations'
$RepoUrl = 'https://github.com/vbc-official/hr-internal-labor-regulations.git'

$RequiredInputs = @(
    @{ Field = 'Quy mô lao động và cơ cấu ca làm việc'; Detail = 'Tổng số NLĐ hiện tại (dưới 10 hay từ 10 trở lên), thời giờ làm việc, nghỉ ngơi theo đặc thù ngành.' },
    @{ Field = 'Danh mục hành vi vi phạm và hình thức kỷ luật'; Detail = 'Các hành vi vi phạm trật tự, bảo vệ tài sản, bí mật công nghệ/kinh doanh, mức độ xử lý tương ứng (khiển trách, kéo dài nâng lương, cách chức, sa thải).' },
    @{ Field = 'Quy định về phòng chống quấy rối tình dục'; Detail = 'Khái niệm, hành vi nghiêm cấm, quy trình khiếu nại, xử lý và bảo vệ người tố cáo.' },
    @{ Field = 'Thông tin đại diện NLĐ và thẩm quyền xử lý'; Detail = 'Có Công đoàn cơ sở hay không; chức danh người có thẩm quyền xử lý kỷ luật lao động.' }
)
$Checklist = @(
    'Toàn văn Nội quy lao động chuẩn 9 nội dung theo Điều 118 BLLĐ 2019 và Nghị định 145/2020/NĐ-CP.',
    'Bộ hồ sơ đăng ký NQLĐ đầy đủ (Đơn đề nghị, Quyết định ban hành, Biên bản lấy ý kiến Công đoàn).',
    'Biên bản xác nhận phổ biến NQLĐ đến từng người lao động.',
    'Lịch nhắc theo dõi 07 ngày phản hồi từ cơ quan đăng ký và ngày thứ 15 NQLĐ chính thức có hiệu lực.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo và đăng ký Nội quy lao động tại Sở Lao động'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
