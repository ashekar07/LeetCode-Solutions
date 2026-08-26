# SQL LeetCode Organizer

$base = "SQL"

$patterns = @{
    "Basic-SQL" = @(
        "1757", "584", "595", "620", "610", "627",
        "1527", "1683", "1084", "1148"
    )

    "Joins" = @(
        "175", "181", "183", "577", "607",
        "1378", "197", "1978", "1280"
    )

    "Aggregation" = @(
        "1050", "1068", "1075", "1211", "1251",
        "1407", "1484", "1633", "1661", "1693",
        "1729", "1731", "1741", "182", "1934",
        "2356", "511", "570", "586", "596", "619"
    )

    "Subqueries" = @(
        "1045", "1070", "176", "1789", "550"
    )

    "Date-Time" = @(
        "1141", "1174", "1193"
    )

    "String-Functions" = @(
        "1179", "1667"
    )

    "Other" = @(
        "1327", "1795"
    )
}

foreach ($pattern in $patterns.Keys) {

    $destination = Join-Path $base $pattern

    if (!(Test-Path $destination)) {
        New-Item -ItemType Directory -Path $destination | Out-Null
    }

    foreach ($id in $patterns[$pattern]) {

        $folder = Get-ChildItem $base -Directory |
                  Where-Object { $_.Name -match "^$id " }

        if ($folder) {

            $target = Join-Path $destination $folder.Name

            if (!(Test-Path $target)) {
                Move-Item -Path $folder.FullName -Destination $destination
                Write-Host "Moved: $($folder.Name) -> $pattern"
            }
            else {
                Write-Host "Already exists: $($folder.Name)"
            }
        }
        else {
            Write-Host "Not found: $id"
        }
    }
}

Write-Host ""
Write-Host "======================================"
Write-Host "SQL ORGANIZATION COMPLETE"
Write-Host "======================================"