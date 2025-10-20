# Windows PowerShell smoke tests
$ErrorActionPreference = "Stop"

Write-Output "[1] set/get basic"
$out = "SET a 1`nGET a`nEXIT`n" | python kvstore.py
$out
if ($out -ne "1") { throw "Expected 1, got $out" }

Write-Output "[2] overwrite last write wins"
$out = "SET a 2`nGET a`nEXIT`n" | python kvstore.py
$out
if ($out -ne "2") { throw "Expected 2, got $out" }

Write-Output "[3] nonexistent get"
$out = "GET nope`nEXIT`n" | python kvstore.py
$out
if ($out -ne "NULL") { throw "Expected NULL, got $out" }

Write-Output "[4] persistence across restarts"
"SET course IR`nEXIT`n" | python kvstore.py | Out-Null
$out = "GET course`nEXIT`n" | python kvstore.py
$out
if ($out -ne "IR") { throw "Expected IR, got $out" }

Write-Output "All smoke tests passed."
