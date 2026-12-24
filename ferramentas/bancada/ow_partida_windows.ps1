# MOVE O MOTOR. Ensaia a partida automatica do Odrive-Wheel: busca o indice Z e arma 3 s sem forca. Nada e salvo.
# Base presa, sem volante, maos fora do motor, uma na chave.
param([string]$Porta='COM7')
$p=New-Object System.IO.Ports.SerialPort $Porta,115200
$p.DtrEnable=$true; $p.WriteTimeout=500
function Send-Cmd($c,$ms=250){
  $p.DiscardInBuffer(); $p.Write("$c`n"); $s=''; $k=[Diagnostics.Stopwatch]::StartNew()
  while($k.ElapsedMilliseconds -lt $ms){ $s+=$p.ReadExisting(); if($s.Contains("`n")){break}; Start-Sleep -Milliseconds 1 }
  $s.Trim() }
function Read-Num($n){ $v=0.0; if([double]::TryParse((Send-Cmd "r $n"),'Float',[Globalization.CultureInfo]::InvariantCulture,[ref]$v)){$v}else{$null} }
function Read-Axis($n){ if((Send-Cmd "$n`?") -match '\|(-?[\d.]+)\]'){[double]$Matches[1]}else{$null} }
function Read-Errors { @('error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.controller.error' | ForEach-Object { Send-Cmd "r $_" }) -join ',' }
# Acompanha um estado ate ele acabar ou o tempo passar; corta se sair do normal
function Watch-State($estado,$seg,$velMax,$voltasMax){
  $r=[Diagnostics.Stopwatch]::StartNew(); $ant=$null; $soma=0.0; $falhas=0; $vm=0.0; $im=0.0; $prox=0.0; $entrou=$false
  while($r.Elapsed.TotalSeconds -lt $seg){
    $s=Read-Num 'axis0.current_state'; $c=Read-Num 'axis0.encoder.shadow_count'; $w=Read-Num 'axis0.encoder.vel_estimate'
    $b=Read-Num 'vbus_voltage'; $i=Read-Num 'axis0.motor.current_control.Iq_measured'
    if($null -eq $s -or $null -eq $c -or $null -eq $w -or $null -eq $b){ if(++$falhas -ge 3){throw 'sem leitura'}; continue }
    $falhas=0
    if($null -ne $ant -and [math]::Abs($c-$ant) -lt 1000){ $soma+=$c-$ant }   # o salto ao achar o indice nao e movimento
    $ant=$c; $vm=[math]::Max($vm,[math]::Abs($w)); if($null -ne $i){$im=[math]::Max($im,[math]::Abs($i))}
    if($r.Elapsed.TotalSeconds -ge $prox){ '  {0:N1}s estado {1} andou {2:N2} volta vel {3:N2} {4:N2}V' -f $r.Elapsed.TotalSeconds,$s,($soma/4096),$w,$b | Out-Host; $prox+=0.4 }
    if([math]::Abs($w) -gt $velMax){throw "velocidade $w"}
    if([math]::Abs($soma/4096) -gt $voltasMax){throw "andou demais: $($soma/4096) volta"}
    if($b -gt 21.5 -or $b -lt 15){throw "tensao $b"}
    if($s -eq $estado){$entrou=$true} elseif($entrou -or $r.Elapsed.TotalSeconds -gt 0.5){break}
  }
  [pscustomobject]@{entrou=$entrou;fim=$s;voltas=$soma/4096;velMax=$vm;iqMax=$im;seg=$r.Elapsed.TotalSeconds} }
$corte=''; $armou=$false
try{
  $p.Open(); Start-Sleep -Milliseconds 400
  $v=Read-Num 'vbus_voltage'; $e=Read-Errors
  $g=@('axis0.motor.is_calibrated','axis0.current_state','axis0.controller.config.control_mode','axis0.encoder.config.pre_calibrated' | ForEach-Object { Send-Cmd "r $_" }) -join ','
  $lim=Read-Num 'axis0.motor.config.current_lim'; $ic=Read-Num 'axis0.config.calibration_lockin.current'
  $m=Read-Axis 'axis.idlespring'; $d=Read-Axis 'axis.axisdamper'
  "antes: $v V | erros $e | calibrado,estado,modo,pre $g | limite $lim A | busca $ic A | mola $m amortecedor $d"
  if($null -eq $v -or $v -le 16 -or $v -ge 20 -or $e -ne '0,0,0,0,0' -or $g -ne '1,1,1,1' -or $lim -ne 5 -or $ic -ne 5 -or $m -ne 0 -or $d -ne 0){ throw 'NAO INICIADO: fora do esperado' }
  $c1=Read-Num 'axis0.encoder.shadow_count'; Start-Sleep -Milliseconds 1000; $c2=Read-Num 'axis0.encoder.shadow_count'
  if($null -eq $c1 -or $null -eq $c2 -or [math]::Abs($c2-$c1) -gt 5){ throw 'NAO INICIADO: motor em movimento' }
  'busca do indice'
  $armou=$true; [void](Send-Cmd 'w axis0.requested_state 6' 30)
  $x=Watch-State 6 9 1.5 1.6; $x | Format-List | Out-String
  if($x.fim -eq 6){ throw 'a busca nao terminou' }
  Start-Sleep -Milliseconds 300
  $e=Read-Errors; $a=Read-Num 'axis0.encoder.index_found'; $o=Read-Num 'axis0.encoder.is_ready'; $t=Read-Num 'axis0.controller.input_torque'
  "indice $a pronto $o erros $e torque pedido $t"
  if($e -ne '0,0,0,0,0' -or $a -ne 1 -or $o -ne 1 -or $null -eq $t -or [math]::Abs($t) -gt 0.05){ throw 'nao armei: busca sem sucesso' }
  'armado, sem forca'
  [void](Send-Cmd 'w axis0.requested_state 8' 30)
  $y=Watch-State 8 3 0.5 0.3; $y | Format-List | Out-String
  if($y.fim -ne 8){ throw 'saiu da malha' }
}catch{ $corte="$_" }
finally{
  if($p.IsOpen){
    if($armou){ 1..2 | ForEach-Object { [void](Send-Cmd 'w axis0.requested_state 1' 50) }; Start-Sleep -Milliseconds 200 }
    "corte: $(if($corte){$corte}else{'nao'}) | estado final $(Send-Cmd 'r axis0.current_state') | erros $(Read-Errors) | placa $(Read-Num 'axis0.motor.fet_thermistor.temperature') C"
    $p.Close() }
  $p.Dispose()
}
