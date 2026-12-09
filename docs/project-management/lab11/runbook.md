# Lab10 backend қолжетімсіз болғанда

Белгілері — 8001 портындағы сұраудың үзілуі, /health күйінің healthy мәнінен ауытқуы немесе каталогтың 5xx қайтаруы. Алдымен PowerShell ішінде `curl.exe -s -o NUL -w '%{http_code}' --max-time 3 http://127.0.0.1:8001/health` орындаңыз. 000 байланыс орнамағанын білдіреді. Каталог бос болса да HTTP 200 келуі мүмкін.

Төмендегі блокта PostgreSQL дайын болғаннан кейін ғана тест backend қайта іске қосылады. Алғашқы диагностика үшін блокты `docker restart` жолына дейін орындаңыз.

```powershell
$ErrorActionPreference = 'Stop'
$b = 'techstore-backend-lab10'
$db = 'techstore-db-lab10'
foreach ($name in $b,$db) {
    $project = docker inspect -f '{{index .Config.Labels "com.docker.compose.project"}}' $name
    if ($LASTEXITCODE -ne 0 -or $project -ne 'techstore-lab10') { throw 'Lab10 контейнері расталмады' }
    docker inspect -f '{{.Name}} {{.State.Status}}' $name
}
# Журнал мәтінінің орнына қате жолдарының санын шығару.
$errors = @(docker logs --tail 100 $b 2>&1 | Select-String 'ERROR|Traceback|CRITICAL')
"Қате белгілері бар жолдар: $($errors.Count)"
docker exec $db pg_isready -U techstore_test -d techstore_lab10_test
if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL дайын емес' }
docker restart $b
if ($LASTEXITCODE -ne 0) { throw 'Backend қайта іске қосылмады' }
$ready = $false
foreach ($attempt in 1..20) {
    try {
        $h = Invoke-RestMethod 'http://127.0.0.1:8001/health' -TimeoutSec 3
        $r = Invoke-WebRequest 'http://127.0.0.1:8001/api/products' -TimeoutSec 3
        if ($h.status -eq 'healthy' -and $r.StatusCode -eq 200 -and $r.Content.TrimStart().StartsWith('[')) {
            $ready = $true
            break
        }
    } catch { Start-Sleep -Seconds 1 }
}
if (-not $ready) { throw 'Lab10 API қалпына келмеді' }
'Backend healthy, каталог HTTP 200'
```

Егер тексеріс өтпесе, қайта іске қосуды қайталамай, DevOps жауаптысына контейнер күйін, уақытын, HTTP кодтарын және қате жолдарының санын беріңіз. Инцидентке басталу, анықталу және алғашқы сәтті тексеріс уақытын, орындалған командаларды, ықпалын жазыңыз. Токендер мен толық журналдарды көшірмеңіз.

2026-12-09 техникалық сынақта екі контейнер running, PostgreSQL дайын, соңғы 100 жолда қате белгісі 0 болды. Тек Lab10 backend қайта іске қосылды, /health healthy және /api/products HTTP 200 қайтарды. Бұл жоспарлы тексеріс. Жүйені бұрын көрмеген сыртқы адамның тексерісі ашық.
