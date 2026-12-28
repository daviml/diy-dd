# Grava a base durante o jogo e SOLTA o motor (requested_state 1) se ele disparar ou se a forca empurrar para fora do centro.
# Para encerrar antes, criar o arquivo <Csv>.parar: grava tudo e sai (o motor continua como esta).
# Nao faz forca nem salva nada. Nao substitui a mao na chave. Centro: contagem 3307 (zeroofs 290.654, desde 26/12).
param([string]$Porta='COM7',[string]$Csv='lmu.csv',[double]$Dur=570,[double]$VelMax=3,[double]$ForaNm=0.4,[double]$ForaSeg=0.7,[int]$Centro=3307)
$parar="$Csv.parar"; if(Test-Path $parar){ Remove-Item $parar }
$ci=[Globalization.CultureInfo]::InvariantCulture
$p=New-Object System.IO.Ports.SerialPort $Porta,115200; $p.DtrEnable=$true; $p.ReadTimeout=300; $p.WriteTimeout=300; $p.NewLine="`n"
function Read-Num($n){ $p.DiscardInBuffer(); $p.Write("r $n`n"); try{[double]::Parse($p.ReadLine().Trim(),$ci)}catch{$null} }
function Stop-Motor{ 1..3 | ForEach-Object { $p.Write("w axis0.requested_state 1`n"); Start-Sleep -Milliseconds 5 } }
$log=New-Object System.Collections.Generic.List[string]; $log.Add('t,estado,pos_graus,vel,torque_pedido,iq,vbus,placa_C')
$mv=0.0;$mi=0.0;$mt=0.0;$bmin=99.0;$bmax=0.0;$tmax=0.0;$n=0;$falha=0;$fora=0;$total=0;$cT=0;$fim='tempo acabou';$desde=$null;$solto=$null;$cortei=$false
try{
  $p.Open(); Start-Sleep -Milliseconds 300; $k=[Diagnostics.Stopwatch]::StartNew()
  while($k.Elapsed.TotalSeconds -lt $Dur){
    $w=Read-Num 'axis0.encoder.vel_estimate'; $c=Read-Num 'axis0.encoder.shadow_count'; $q=Read-Num 'axis0.controller.input_torque'
    $s=Read-Num 'axis0.current_state'; $i=Read-Num 'axis0.motor.current_control.Iq_measured'; $b=Read-Num 'vbus_voltage'
    if($n%50 -eq 0){ if(Test-Path $parar){ $fim='encerrada a pedido'; break }; $x=Read-Num 'axis0.motor.fet_thermistor.temperature'; if($null -ne $x){$cT=$x} }
    if($null -in $w,$c,$q,$s,$i,$b){ if(++$falha -ge 5){ $fim='perdi a leitura e mandei soltar'; Stop-Motor; break }; continue }
    $falha=0; $n++; $t=$k.Elapsed.TotalSeconds; $g=($c-$Centro)*360/4096
    $log.Add([string]::Format($ci,'{0:F3},{1},{2:F1},{3:F3},{4:F3},{5:F3},{6:F2},{7:F1}',$t,$s,$g,$w,$q,$i,$b,$cT))
    $mv=[math]::Max($mv,[math]::Abs($w)); $mi=[math]::Max($mi,[math]::Abs($i)); $mt=[math]::Max($mt,[math]::Abs($q)); $bmin=[math]::Min($bmin,$b); $bmax=[math]::Max($bmax,$b); $tmax=[math]::Max($tmax,$cT)
    if($s -eq 8){
      $praFora=[math]::Abs($g) -gt 20 -and $q*$g -gt 0
      if([math]::Abs($g) -gt 20 -and [math]::Abs($q) -gt 0.05){ $total++; if($praFora){$fora++} }
      $girando=$q*$w -gt 0 -and [math]::Abs($w) -gt 0.1  # so conta com o volante girando para fora; parado ou freando nao e disparo
      if($praFora -and $girando -and [math]::Abs($q) -gt $ForaNm){ if($null -eq $desde){$desde=$t} } else { $desde=$null }
      $porque=if([math]::Abs($w) -gt $VelMax){"velocidade $([math]::Round($w,2))"} elseif($null -ne $desde -and $t-$desde -gt $ForaSeg){"forca para fora por $ForaSeg s"} elseif($cT -gt 60){"placa a $cT C"} else {$null}
      if($porque -and -not $cortei){ Stop-Motor; $cortei=$true; $fim="EU SOLTEI aos $([math]::Round($t,1)) s: $porque" }
    } else {
      if($null -eq $solto){ $solto=$t; if(-not $cortei){ $fim="a placa soltou aos $([math]::Round($t,1)) s" } }
      if($t-$solto -gt 1){ break }
    }
  }
  $e='error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.controller.error' | ForEach-Object { $p.DiscardInBuffer(); $p.Write("r $_`n"); try{$p.ReadLine().Trim()}catch{'?'} }
  "fim: $fim | erros $($e -join ',')"
}catch{ "PAROU: $_" }
finally{ [IO.File]::WriteAllLines($Csv,$log); try{ $p.Close(); $p.Dispose() }catch{}; if(Test-Path $parar){ Remove-Item $parar } }
"$n leituras | vel max $($mv.ToString('F2',$ci)) volta/s | torque pedido max $($mt.ToString('F2',$ci)) Nm | Iq max $($mi.ToString('F2',$ci)) A | $bmin a $bmax V | placa max $tmax C"
"forca para fora em $(if($total){[math]::Round(100*$fora/$total)}else{'?'})% de $total leituras fora do centro"
