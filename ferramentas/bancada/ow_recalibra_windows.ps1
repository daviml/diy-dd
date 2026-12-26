# MOVE O MOTOR. Refaz o alinhamento do encoder (estado 7) e compara com o valor antigo. Nao salva: religar a base desfaz.
# Base presa, maos fora, uma na chave. No fim o motor fica solto.
param([string]$Porta='COM7')
$ci=[Globalization.CultureInfo]::InvariantCulture; $A='axis0.'
$p=New-Object System.IO.Ports.SerialPort $Porta,115200; $p.DtrEnable=$true; $p.ReadTimeout=400; $p.WriteTimeout=400; $p.NewLine="`n"
function Read-Num($n){ $p.DiscardInBuffer(); $p.Write("r $n`n"); try{[double]::Parse($p.ReadLine().Trim(),$ci)}catch{$null} }
function Read-Err{ ('error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.controller.error' | ForEach-Object { Read-Num $_ }) -join ',' }
function Set-State($e){ $p.Write("w axis0.requested_state $e`n"); Start-Sleep -Milliseconds 20 }
$corte=''; $girou=$false
try{
  $p.Open(); Start-Sleep -Milliseconds 400
  Set-State 1; Start-Sleep -Milliseconds 700
  $v=Read-Num 'vbus_voltage'; $e=Read-Err
  $g=('current_state','encoder.index_found','motor.is_calibrated','motor.config.pole_pairs','encoder.config.cpr','motor.config.calibration_current' | ForEach-Object { Read-Num "$A$_" }) -join ','
  $o1=Read-Num "${A}encoder.config.phase_offset"; $f1=Read-Num "${A}encoder.config.phase_offset_float"; $d1=Read-Num "${A}encoder.config.direction"
  $c1=Read-Num "${A}encoder.shadow_count"; Start-Sleep -Milliseconds 800; $c2=Read-Num "${A}encoder.shadow_count"
  "antes: $v V erros $e estado,indice,motor,polos,cpr,corrente $g | offset $o1 + $f1 sentido $d1 | contagem $c2"
  if($null -eq $v -or $v -le 16 -or $v -ge 20 -or $e -ne '0,0,0,0,0' -or $g -ne '1,1,1,15,4096,5' -or $null -eq $c1 -or [math]::Abs($c2-$c1) -gt 5){ throw 'NAO INICIADO: fora do esperado' }
  $girou=$true; Set-State 7; $r=[Diagnostics.Stopwatch]::StartNew(); $ant=$c2; $soma=0.0; $mn=0.0; $mx=0.0; $falhas=0; $entrou=$false; $prox=0.0; $s=$null
  while($true){
    if($r.Elapsed.TotalSeconds -gt 25){ throw 'demorou demais' }
    $s=Read-Num "${A}current_state"; $c=Read-Num "${A}encoder.shadow_count"; $b=Read-Num 'vbus_voltage'
    if($null -eq $s -or $null -eq $c -or $null -eq $b){ if(++$falhas -ge 3){ throw 'sem leitura' }; continue }; $falhas=0
    $dc=$c-$ant; $ant=$c; $dc-=4096*[math]::Round($dc/4096)   # salto de voltas inteiras no comeco e no fim nao e movimento
    $soma+=$dc; $mn=[math]::Min($mn,$soma); $mx=[math]::Max($mx,$soma)
    if($r.Elapsed.TotalSeconds -ge $prox){ '  {0:N1}s estado {1} andou {2:N3} volta {3:N2}V' -f $r.Elapsed.TotalSeconds,$s,($soma/4096),$b; $prox+=1.0 }
    if([math]::Abs($soma) -gt 3700){ throw 'passou de 0,9 volta' }
    if($b -gt 21.5 -or $b -lt 15){ throw "tensao $b" }
    if($s -eq 7){$entrou=$true} elseif($entrou -or $r.Elapsed.TotalSeconds -gt 1){break}
  }
  $e=Read-Err; $o2=Read-Num "${A}encoder.config.phase_offset"; $f2=Read-Num "${A}encoder.config.phase_offset_float"; $d2=Read-Num "${A}encoder.config.direction"; $q=Read-Num "${A}encoder.calib_scan_response"
  "faixa $([math]::Round($mn/4096,3)) a $([math]::Round($mx/4096,3)) volta, fim $([math]::Round($soma/4096,3)) | resposta $q (esperado 2184.5) | erros $e pronto $(Read-Num "${A}encoder.is_ready")"
  "offset novo $o2 + $f2 sentido $d2"
  if($e -eq '0,0,0,0,0'){
    $per=4096/15; $dif=($o2+$f2)-($o1+$f1); $dif-=$per*[math]::Round($dif/$per)
    "diferenca de fase: $([math]::Round($dif,1)) contagens = $([math]::Round($dif*360/4096,2)) graus do motor = $([math]::Round($dif/$per*360,1)) graus eletricos | forca antiga $([math]::Round(100*[math]::Cos($dif/$per*2*[math]::PI)))% da ideal"
  } else { throw 'a calibracao deu erro' }
}catch{ $corte="$_" }
finally{
  if($p.IsOpen){ if($girou){ Set-State 1; Set-State 1 }; Start-Sleep -Milliseconds 200
    "corte: $(if($corte){$corte}else{'nao'}) | estado $(Read-Num "${A}current_state") | erros $(Read-Err) | placa $(Read-Num "${A}motor.fet_thermistor.temperature") C"; $p.Close() }
  $p.Dispose()
}
