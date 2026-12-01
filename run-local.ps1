$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $MyInvocation.MyCommand.Path

if (-not (Get-Command java -ErrorAction SilentlyContinue)) {
    throw 'Java 17 ou plus est requis. Installez un JDK, puis relancez ce script.'
}

$javaVersion = (& java -version 2>&1 | Select-Object -First 1).ToString()
if ($javaVersion -notmatch '"(1[7-9]|[2-9][0-9])') {
    throw "Java 17 ou plus est requis. Version detectee : $javaVersion"
}

Set-Location $project
Write-Host 'Demarrage AutoLoc en mode local (base H2 temporaire)...' -ForegroundColor Cyan
Write-Host 'Swagger : http://localhost:8080/swagger-ui/index.html'
Write-Host 'Arret : Ctrl+C' -ForegroundColor DarkGray
& (Join-Path $project 'mvnw.cmd') "-Dmaven.repo.local=$project\target\maven-repository" spring-boot:run '-Dspring-boot.run.profiles=local'
exit $LASTEXITCODE
