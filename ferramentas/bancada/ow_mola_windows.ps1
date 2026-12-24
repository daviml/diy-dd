# MOVE O MOTOR. Mola fraca de centro no Odrive-Wheel, pelo Windows. Nada e salvo na placa.
# Base presa, mao na chave. Sem -ManterCentro, o centro passa a ser onde o motor estiver parado.
# Com -ManterCentro usa o centro da placa, e o motor vai sozinho ate ele: maos fora.
param([string]$Porta='COM7',[double]$Dur=20,[int]$Mola=180,[int]$Amortecedor=20,[double]$VelMax=3,[switch]$ManterCentro)
$p=New-Object System.IO.Ports.SerialPort $Porta,115200
$p.DtrEnable=$true; $p.WriteTimeout=500
function Send-Cmd($c,$ms=250){
  $p.DiscardInBuffer(); $p.Write("$c`n"); $s=''; $k=[Diagnostics.Stopwatch]::StartNew()
  while($k.ElapsedMilliseconds -lt $ms){ $s+=$p.ReadExisting(); if($s.Contains("`n")){break}; Start-Sleep -Milliseconds 1 }
  $s.Trim() }
function Read-Num($n){ $v=0.0; if([double]::TryParse((Send-Cmd "r $n"),'Float',[Globalization.CultureInfo]::InvariantCulture,[ref]$v)){$v}else{$null} }
function Read-Axis($n){ if((Send-Cmd "$n`?") -match '\|(-?[\d.]+)\]'){[double]$Matches[1]}else{$null} }
function Read-Errors { @('error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.controller.error' | ForEach-Object { Send-Cmd "r $_" }) -join ',' }
$log=New-Object System.Collections.ArrayList; $corte=''; $armou=$false; $mexeu=$false
try{
  $p.Open(); Start-Sleep -Milliseconds 400
  $v=Read-Num 'vbus_voltage'; $e=Read-Errors
  $g=@('axis0.encoder.is_ready','axis0.motor.is_calibrated','axis0.current_state','axis0.controller.config.control_mode' | ForEach-Object { Send-Cmd "r $_" }) -join ','
  $lim=Read-Num 'axis0.motor.config.current_lim'
  "antes: $v V | erros $e | pronto,calibrado,estado,modo $g | limite $lim A"
  if($null -eq $v -or $v -le 16 -or $v -ge 20 -or $e -ne '0,0,0,0,0' -or $g -ne '1,1,1,1' -or $lim -ne 5){ throw 'NAO INICIADO: fora do esperado' }
  $c1=Read-Num 'axis0.encoder.shadow_count'; Start-Sleep -Milliseconds 1500; $c2=Read-Num 'axis0.encoder.shadow_count'
  if($null -eq $c1 -or $null -eq $c2 -or [math]::Abs($c2-$c1) -gt 5){ throw 'NAO INICIADO: motor em movimento' }
  $mexeu=$true
  $cmds=@('axis.maxtorque=5',"axis.idlespring=$Mola","axis.axisdamper=$Amortecedor"); if(-not $ManterCentro){ $cmds=@('axis.zeroenc?')+$cmds }
  $posMax=if($ManterCentro){330}else{3}; $tqMax=if($ManterCentro){1.0}else{0.2}
  foreach($c in $cmds){ "$c => $(Send-Cmd $c)" }
  Start-Sleep -Milliseconds 300
  $m=Read-Axis 'axis.maxtorque'; $k=Read-Axis 'axis.idlespring'; $d=Read-Axis 'axis.axisdamper'; $x=Read-Axis 'axis.pos'; $t=Read-Num 'axis0.controller.input_torque'
  "maxtorque $m mola $k amortecedor $d posicao $x torque pedido $t"
  if($m -ne 5 -or $k -ne $Mola -or $d -ne $Amortecedor -or $null -eq $x -or [math]::Abs($x) -gt $posMax -or $null -eq $t -or [math]::Abs($t) -gt $tqMax){ throw 'NAO INICIADO: ajuste nao confirmado' }
  $armou=$true; [void](Send-Cmd 'w axis0.requested_state 8' 30)
  $r=[Diagnostics.Stopwatch]::StartNew(); Start-Sleep -Milliseconds 100; $falhas=0
  while($r.Elapsed.TotalSeconds -lt $Dur){
    $s=Read-Num 'axis0.current_state'; $w=Read-Num 'axis0.encoder.vel_estimate'; $b=Read-Num 'vbus_voltage'
    if($null -eq $s -or $null -eq $w -or $null -eq $b){ if(++$falhas -ge 3){$corte='sem leitura';break}; continue }
    $falhas=0
    if($s -ne 8){$corte='saiu da malha';break}
    if([math]::Abs($w) -gt $VelMax){$corte="velocidade $w";break}
    if($b -gt 21.5 -or $b -lt 15){$corte="tensao $b";break}
    $x=Read-Axis 'axis.pos'; $i=Read-Num 'axis0.motor.current_control.Iq_measured'
    if($null -ne $x -and $null -ne $i){ [void]$log.Add([pscustomobject]@{t=$r.Elapsed.TotalSeconds;pos=$x;vel=$w;iq=$i;v=$b}) }
  }
}catch{ $corte="$_" }
finally{
  if($p.IsOpen){
    if($armou){ 1..2 | ForEach-Object { [void](Send-Cmd 'w axis0.requested_state 1' 50) }; Start-Sleep -Milliseconds 200 }
    if($mexeu){ [void](Send-Cmd 'axis.idlespring=0'); [void](Send-Cmd 'axis.axisdamper=0') }
    "corte: $(if($corte){$corte}else{'nao'}) | estado final $(Send-Cmd 'r axis0.current_state') | erros $(Read-Errors) | placa $(Read-Num 'axis0.motor.fet_thermistor.temperature') C | mola $(Read-Axis 'axis.idlespring')"
    $p.Close() }
  $p.Dispose()
}
if($log.Count){
  foreach($n in 'pos','vel','iq','v'){ $z=$log | Measure-Object $n -Minimum -Maximum; '{0}: {1:N2} a {2:N2}' -f $n,$z.Minimum,$z.Maximum }
  "$($log.Count) leituras"; $q=[math]::Max(1,[int]($log.Count/40))
  for($j=0;$j -lt $log.Count;$j+=$q){ $l=$log[$j]; '{0:N1}s pos {1:N1} vel {2:N2} Iq {3:N2} {4:N2}V' -f $l.t,$l.pos,$l.vel,$l.iq,$l.v }
}
