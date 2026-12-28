# Olho na base durante a corrida: SO LE (comando "r") e avisa. Nunca solta o motor, nao faz forca e nao salva nada.
# Avisos urgentes saem direto no fone pelo LMU Companion (-Voz) e em uma linha na saida, para o engenheiro (Claude).
# Quem corta de verdade e a placa (3 volta/s). O motor NAO tem sensor: so da para inferir pela corrente RMS do minuto.
param([string]$Porta='COM7',[string]$Csv='olho.csv',[double]$Dur=1770,[double]$PlacaAviso=48,[double]$PlacaAlarme=58,
  [double]$RmsAviso=10,[double]$VMin=17,[double]$VMax=20,[double]$VelAviso=2.3,[double]$ResumoMin=5,[switch]$Voz)
$ci=[Globalization.CultureInfo]::InvariantCulture
$dll='D:\Git\Davi\REPOS\LMU\src\Lmu.Cli\bin\Debug\net10.0-windows\lmu.dll'
function Say($m){ [Console]::Out.WriteLine($m); [Console]::Out.Flush() }
function Speak($f){ if($Voz){ try{ Start-Process dotnet -ArgumentList "`"$dll`" falar --agora `"$f`"" -WindowStyle Hidden }catch{} } }
$ultimo=@{}
function Alert($chave,$linha,$fala,$cada=60){
  $a=$k.Elapsed.TotalSeconds
  if($ultimo.ContainsKey($chave) -and $a-$ultimo[$chave] -lt $cada){ return }
  $ultimo[$chave]=$a; Say "BASE $linha"; if($fala){ Speak $fala }
}
function Open-Port{ $x=New-Object System.IO.Ports.SerialPort $Porta,115200; $x.DtrEnable=$true; $x.ReadTimeout=300; $x.WriteTimeout=300; $x.NewLine="`n"; $x.Open(); Start-Sleep -Milliseconds 300; $x }
function Read-Raw($n){ try{ $p.DiscardInBuffer(); $p.Write("r $n`n"); $p.ReadLine().Trim() }catch{ $null } }
function Read-Num($n){ $r=Read-Raw $n; $v=0.0; if($null -ne $r -and [double]::TryParse($r,[Globalization.NumberStyles]::Float,$ci,[ref]$v)){ $v }else{ $null } }
$k=[Diagnostics.Stopwatch]::StartNew(); $p=$null
$w=New-Object IO.StreamWriter $Csv; $w.WriteLine('t,estado,vel,torque_pedido,iq,vbus,placa_C')
$n=0;$falha=0;$perdida=$false;$estAnt=$null;$errAnt='';$cT=$null;$primeira=$true
$soma=0.0;$cont=0;$rms=0.0;$minIni=0.0;$resIni=0.0;$bmin=99.0;$bmax=0.0;$tmax=0.0;$vm=0.0;$im=0.0;$rmsMax=0.0
try{
  while($k.Elapsed.TotalSeconds -lt $Dur){
    if($null -eq $p){
      try{ $p=Open-Port }catch{ Alert 'porta' "SEM LEITURA: nao abri a $Porta ($($_.Exception.Message))" $(if(-not $primeira){'Davi, perdi a leitura da base.'}) 300; $perdida=$true; Start-Sleep 3; continue }
    }
    $s=Read-Num 'axis0.current_state'; $v=Read-Num 'axis0.encoder.vel_estimate'; $q=Read-Num 'axis0.controller.input_torque'
    $i=Read-Num 'axis0.motor.current_control.Iq_measured'; $b=Read-Num 'vbus_voltage'
    if($null -in $s,$v,$q,$i,$b){
      if(++$falha -ge 8){ $falha=0; $perdida=$true; Alert 'leitura' 'SEM LEITURA: a serial parou de responder' 'Davi, perdi a leitura da base.' 120; try{$p.Close();$p.Dispose()}catch{}; $p=$null; Start-Sleep 1 }
      continue
    }
    $falha=0; if($perdida){ $perdida=$false; Say 'BASE leitura voltou' }
    $t=$k.Elapsed.TotalSeconds
    if($n%40 -eq 0){
      $x=Read-Num 'axis0.motor.fet_thermistor.temperature'; if($null -ne $x){ $cT=$x; $tmax=[math]::Max($tmax,$x) }
      $e=('error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.controller.error' | ForEach-Object { $r=Read-Raw $_; if($r){$r}else{'?'} }) -join ','
      $temErro=($e -split ',' | Where-Object { $_ -ne '?' -and $_ -notmatch '^(0x)?0+$' }).Count -gt 0
      if($temErro -and $e -ne $errAnt){ $errAnt=$e; Alert 'erro' "ERRO na placa: $e (geral,eixo,motor,encoder,controle)" 'Davi, a base acusou erro. Segura firme e tira o pé.' 5 }
      if(-not $temErro){ $errAnt='' }
    }
    $n++; $w.WriteLine([string]::Format($ci,'{0:F3},{1},{2:F3},{3:F3},{4:F3},{5:F2},{6:F1}',$t,$s,$v,$q,$i,$b,$cT)); if($n%200 -eq 0){ $w.Flush() }
    $av=[math]::Abs($v); $vm=[math]::Max($vm,$av); $im=[math]::Max($im,[math]::Abs($i)); $bmin=[math]::Min($bmin,$b); $bmax=[math]::Max($bmax,$b); $soma+=$i*$i; $cont++
    if($s -ne $estAnt){
      if($null -ne $estAnt -and $s -ne 8){ Alert 'solto' "MOTOR SOLTO: estado $estAnt -> $s, vel $([math]::Round($v,2)), $b V, erros $errAnt" 'Davi, a base soltou o motor! Está sem força no volante.' 5 }
      elseif($null -ne $estAnt){ Say "BASE motor armado de novo (estado $s)" }
      elseif($s -ne 8){ Say "BASE motor nao esta armado (estado $s)" }
      $estAnt=$s
    }
    if($null -ne $cT){
      if($cT -ge $PlacaAlarme){ Alert 'quente' "ALARME placa a $cT C" "Davi, a placa da base passou de $([int][math]::Floor($cT)) graus. Encosta e desliga a base." 45 }
      elseif($cT -ge $PlacaAviso){ Alert 'morna' "AVISO placa a $cT C (normal ate 41)" "Davi, a placa da base está em $([int][math]::Round($cT)) graus, acima do normal. Estou acompanhando." 180 }
    }
    if($b -lt $VMin){ Alert 'vbaixa' "AVISO tensao baixa: $b V (normal 17,9 a 18,6)" 'Davi, a tensão da fonte da base caiu.' 120 }
    if($b -gt $VMax){ Alert 'valta' "AVISO tensao alta: $b V (normal 17,9 a 18,6)" 'Davi, a tensão da base subiu demais. Evita batida.' 120 }
    if($av -gt $VelAviso){ Alert 'vel' "volante rapido: $([math]::Round($v,2)) volta/s (a placa corta em 3)" $null 30 }
    if($t-$minIni -ge 60){
      $rms=[math]::Sqrt($soma/[math]::Max(1,$cont)); $rmsMax=[math]::Max($rmsMax,$rms); $soma=0.0; $cont=0; $minIni=$t
      if($rms -gt $RmsAviso){ Alert 'rms' "AVISO corrente media alta: $([math]::Round($rms,1)) A RMS no minuto (visto antes: ate 9,4); motor sem sensor" 'Davi, a base está fazendo muita força. Na próxima parada, põe a mão no motor.' 300 }
    }
    if($primeira -and $t -gt 6 -or $t-$resIni -ge $ResumoMin*60){
      Say ([string]::Format($ci,'BASE resumo | placa {0:F1} C (max {1:F1}) | {2:F1} A RMS no ultimo minuto, pico {3:F1} A | {4:F1} a {5:F1} V | vel max {6:F2} | estado {7} | erros {8} | {9:F0} leituras/s',$cT,$tmax,$rms,$im,$bmin,$bmax,$vm,$s,$e,($n/$t)))
      $primeira=$false; $resIni=$t; $bmin=99.0; $bmax=0.0; $vm=0.0; $im=0.0
    }
    Start-Sleep -Milliseconds 10
  }
  Say ([string]::Format($ci,'BASE fim da vigia (religar) | placa max {0:F1} C | RMS max {1:F1} A | {2} leituras',$tmax,$rmsMax,$n))
}catch{ Say "BASE vigia PAROU: $_" }
finally{ $w.Flush(); $w.Close(); if($p){ try{$p.Close();$p.Dispose()}catch{} } }
