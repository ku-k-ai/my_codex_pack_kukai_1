$ErrorActionPreference = "Stop"

$required = @(
    "AGENTS.md",
    ".codex\config.toml",
    ".codex\config.default.toml",
    ".codex\config.budget.toml",
    ".codex\config.unelevated.toml",
    ".agents\skills\architect\SKILL.md",
    ".agents\skills\plan\SKILL.md",
    ".agents\skills\explore\SKILL.md",
    ".agents\skills\executor\SKILL.md",
    ".agents\skills\verify\SKILL.md",
    ".agents\skills\code-change-verification\SKILL.md",
    ".agents\skills\code-change-verification\scripts\detect_verification_commands.py",
    ".agents\skills\git-safety\SKILL.md",
    ".agents\skills\git-safety\scripts\summarize_git_state.py",
    ".agents\skills\deep-interview\SKILL.md",
    ".agents\skills\lessons\SKILL.md",
    ".agents\skills\openai-knowledge\SKILL.md",
    ".agents\skills\pr-draft-summary\SKILL.md",
    ".agents\skills\session-summary\SKILL.md",
    ".omx\tasks\todo.md",
    ".omx\tasks\lessons.md",
    ".omx\SESSION_SUMMARY.md",
    ".omx\SESSION_SUMMARY_TEMPLATE.md",
    ".omx\COMMIT_DRAFT.md",
    ".omx\COMMIT_DRAFT_TEMPLATE.md",
    ".omx\PR_DRAFT.md",
    ".omx\PR_DRAFT_TEMPLATE.md",
    "pyproject.toml"
)

$ok = $true

Write-Host ""
Write-Host "=== Python uv Codex pack check ===" -ForegroundColor Cyan

foreach ($file in $required) {
    if (Test-Path $file) {
        Write-Host "[OK]  $file" -ForegroundColor Green
    } else {
        Write-Host "[NG]  $file" -ForegroundColor Red
        $ok = $false
    }
}

if (Test-Path "uv.lock") {
    Write-Host "[OK]  uv.lock" -ForegroundColor Green
} else {
    Write-Host "[WARN] uv.lock was not found. This is fine right after project init." -ForegroundColor Yellow
}

if (Test-Path ".git") {
    Write-Host "[OK]  .git" -ForegroundColor Green
} else {
    Write-Host "[WARN] .git was not found. The pack still works, but repo root detection is easier with it." -ForegroundColor Yellow
}

Write-Host ""
if ($ok) {
    Write-Host "Required files are present." -ForegroundColor Green
    Write-Host "Next, ask Codex to read AGENTS.md and the skills, then summarize the Python project rules in 3 lines." -ForegroundColor Green
} else {
    Write-Host "Some required files are missing. Copy the template contents to the project root again." -ForegroundColor Red
    exit 1
}
