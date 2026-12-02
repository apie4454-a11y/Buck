# Rebuild buck_report.pdf from buck_report.html using Microsoft Edge (headless).
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$html = "file:///" + ((Join-Path $here "buck_report.html") -replace '\\','/')
$pdf  = Join-Path $here "buck_report.pdf"
$tmp  = Join-Path $here "buck_report_new.pdf"
Remove-Item $tmp -ErrorAction SilentlyContinue

# Run Edge in its own profile so an open Edge window cannot take over the job, and wait for it to finish.
$profile = Join-Path $env:TEMP "edge_pdf_profile"
Start-Process -FilePath $edge -Wait -WindowStyle Hidden -ArgumentList @(
    "--headless", "--disable-gpu", "--no-pdf-header-footer",
    "--user-data-dir=`"$profile`"", "--print-to-pdf=`"$tmp`"", $html)

if (-not (Test-Path $tmp)) { "Edge did not produce a PDF."; exit 1 }
try {
    Move-Item -Force $tmp $pdf -ErrorAction Stop
    Get-Item $pdf | Select-Object Name, Length, LastWriteTime
} catch {
    "Could not replace buck_report.pdf: " + $_.Exception.Message
    "The new version was kept as buck_report_new.pdf."
}
