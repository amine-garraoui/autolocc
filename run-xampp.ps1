param(
    [int]$DbPort = 3306,
    [string]$Database = 'autoloc_keyword_test',
    [string]$XamppHome = $(if ($env:XAMPP_HOME) { $env:XAMPP_HOME } else { 'C:\xampp' })
)

$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $MyInvocation.MyCommand.Path

if (-not (Get-Command java -ErrorAction SilentlyContinue)) {
    throw 'Java 17 ou plus est requis. Installez un JDK, puis relancez ce script.'
}

$javaVersion = (& java -version 2>&1 | Select-Object -First 1).ToString()
if ($javaVersion -notmatch '"(1[7-9]|[2-9][0-9])') {
    throw "Java 17 ou plus est requis. Version detectee : $javaVersion"
}

if (-not (Test-NetConnection -ComputerName localhost -Port $DbPort -InformationLevel Quiet -WarningAction SilentlyContinue)) {
    throw "MySQL/MariaDB XAMPP n'est pas joignable sur localhost:$DbPort. Demarrez MySQL dans XAMPP Control Panel, puis relancez. Pour le port 3307 : .\run-xampp.ps1 -DbPort 3307"
}

if (-not $env:DB_USERNAME) { $env:DB_USERNAME = 'root' }
if ($null -eq $env:DB_PASSWORD) { $env:DB_PASSWORD = '' }

if (-not $env:DB_URL) {
    if ($Database -notmatch '^[A-Za-z0-9_]+$') { throw 'Le nom de base doit contenir uniquement des lettres, chiffres ou soulignements.' }
    $mysql = Join-Path $XamppHome 'mysql\bin\mysql.exe'
    if (-not (Test-Path -LiteralPath $mysql)) { throw "Client MySQL XAMPP introuvable : $mysql. Corrigez le parametre XamppHome ou XAMPP_HOME." }
    $oldMysqlPassword = $env:MYSQL_PWD
    try {
        if ($env:DB_PASSWORD) { $env:MYSQL_PWD = $env:DB_PASSWORD }
        & $mysql --protocol=tcp --host=localhost --port=$DbPort --user=$env:DB_USERNAME -e "CREATE DATABASE IF NOT EXISTS $Database;"
        if ($LASTEXITCODE -ne 0) { throw "Echec de creation de la base XAMPP '$Database'. Verifiez DB_USERNAME et DB_PASSWORD." }
    } finally {
        $env:MYSQL_PWD = $oldMysqlPassword
    }
    $env:DB_URL = "jdbc:mysql://localhost:$DbPort/$Database"
}

Set-Location $project
Write-Host "Demarrage AutoLoc avec MySQL/MariaDB XAMPP sur localhost:$DbPort..." -ForegroundColor Cyan
Write-Host 'Postman : importer postman/AutoLoc-XAMPP.postman_environment.json et selectionner cet environnement.'
Write-Host 'Swagger : http://localhost:8081/swagger-ui/index.html'
Write-Host 'Arret : Ctrl+C' -ForegroundColor DarkGray
& (Join-Path $project 'mvnw.cmd') "-Dmaven.repo.local=$project\target\maven-repository" spring-boot:run '-Dspring-boot.run.profiles=xampp' '-Dspring-boot.run.arguments=--server.port=8081'
exit $LASTEXITCODE
