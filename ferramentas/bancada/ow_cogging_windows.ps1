# Compensacao de cogging da base DD (Odrive-Wheel v1.1.4), pelo Windows. Motor SEM volante.
#   -Acao backup    le a configuracao e o mapa atual (so leitura)
#   -Acao medir     GIRA o motor devagar, ida e volta, e grava posicao/corrente em CSV. Nada fica salvo na placa.
#   -Acao gravarmapa escreve o mapa (3600 linhas, Nm) na memoria e liga (-Ligar 1) ou desliga (-Ligar 0). Nao salva.
# Em modo posicao: se o PC travar, o motor para e segura onde esta. Tudo volta ao normal no fim, mesmo com erro.
param([ValidateSet('backup','medir','gravarmapa')][string]$Acao='backup',[string]$Arquivo,
  [double]$Meia=0.6,[double]$Vel=0.05,[double]$GanhoVel=1.5,[double]$GanhoInt=8,[double]$GanhoPos=8,[double]$Corrente=5,[int]$Ligar=1,[string]$Porta='COM7')
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition @'
using System;using System.IO;using System.IO.Ports;using System.Text;using System.Diagnostics;using System.Globalization;using System.Threading;
public class Placa : IDisposable {
  static CultureInfo C=CultureInfo.InvariantCulture; SerialPort p;
  public Placa(string n){ p=new SerialPort(n,115200); p.DtrEnable=true; p.ReadTimeout=500; p.WriteTimeout=500; p.NewLine="\n"; p.Open(); Thread.Sleep(300); p.DiscardInBuffer(); }
  public void Dispose(){ p.Close(); }
  public string Q(string c){ p.DiscardInBuffer(); p.Write(c+"\n"); return p.ReadLine().Trim(); }
  public void W(string c){ p.Write(c+"\n"); }
  public static double N(string r){ int i=r.LastIndexOf('|'); if(i>=0) r=r.Substring(i+1).TrimEnd(']'); return double.Parse(r,NumberStyles.Float,C); }
  public double R(string prop){ return N(Q("r "+prop)); }
  public void Set(string prop,double v){ W("w "+prop+" "+v.ToString("G9",C)); Thread.Sleep(5); double l=R(prop); if(Math.Abs(l-v)>1e-4*Math.Max(1,Math.Abs(v))) throw new Exception("nao aceitou "+prop+"="+v+" (leu "+l+")"); }
  // Vai de a ate b em velocidade constante (partida e parada suaves). Grava t,pos,vel,Iq. Para se algo sair do normal.
  public int Anda(double a,double b,double vel,double erroMax,StreamWriter s,string fase){
    double d=Math.Abs(b-a),sg=Math.Sign(b-a),ta=0.5; if(d<1e-4) return 0; if(d<vel*ta*1.01) ta=d/vel/1.01;
    double T=d/vel+ta; var w=Stopwatch.StartNew(); int n=0; double prox=0;
    while(true){ double t=w.Elapsed.TotalSeconds; bool fim=t>=T; if(fim) t=T; double x,v;
      if(t<ta){ v=vel*t/ta; x=0.5*vel*t*t/ta; } else if(t>T-ta){ double r=T-t; v=vel*r/ta; x=d-0.5*vel*r*r/ta; } else { v=vel; x=vel*(t-ta/2); }
      double alvo=a+sg*x; p.Write(string.Format(C,"p 0 {0:F6} {1:F6}\n",alvo,sg*v));
      string[] f=Q("f 0").Split(' '); double pos=double.Parse(f[0],C), ve=double.Parse(f[1],C); double iq=R("axis0.motor.current_control.Iq_setpoint");
      if(s!=null) s.WriteLine(string.Format(C,"{0},{1:F5},{2:F6},{3:F6},{4:F6},{5:F5}",fase,w.Elapsed.TotalSeconds,alvo,pos,ve,iq)); n++;
      if(Math.Abs(ve)>0.8) throw new Exception("PAREI: velocidade "+ve);
      if(Math.Abs(pos-alvo)>erroMax) throw new Exception("PAREI: longe do alvo "+(pos-alvo)+" volta");
      if(t>=prox){ prox=t+0.25; if(R("axis0.current_state")!=8||R("axis0.error")!=0) throw new Exception("PAREI: motor soltou ou deu erro "+Q("r axis0.error")); }
      if(fim) break; }
    return n; }
}
'@
$b=New-Object Placa $Porta; $ci=[Globalization.CultureInfo]::InvariantCulture
try{
 if($Acao -eq 'backup'){
  $l=foreach($x in 'r fw_version_major','r fw_version_minor','r vbus_voltage','r axis0.error','r axis0.current_state','r axis0.motor.config.current_lim','r axis0.motor.config.torque_constant','r axis0.motor.config.pole_pairs','r axis0.motor.config.current_control_bandwidth','r axis0.motor.config.phase_resistance','r axis0.motor.config.phase_inductance','r axis0.encoder.config.cpr','r axis0.encoder.config.bandwidth','r axis0.encoder.config.use_index','r axis0.encoder.config.use_index_offset','r axis0.encoder.config.index_offset','r axis0.encoder.config.phase_offset','r axis0.encoder.config.phase_offset_float','r axis0.encoder.config.direction','r axis0.encoder.config.pre_calibrated','r axis0.controller.config.control_mode','r axis0.controller.config.input_mode','r axis0.controller.config.pos_gain','r axis0.controller.config.vel_gain','r axis0.controller.config.vel_integrator_gain','r axis0.controller.config.vel_integrator_limit','r axis0.controller.config.vel_limit','r axis0.controller.config.vel_limit_tolerance','r axis0.controller.config.circular_setpoints','r axis0.controller.config.enable_gain_scheduling','r axis0.controller.config.inertia','r axis0.controller.config.anticogging.anticogging_enabled','r axis0.controller.config.anticogging.pre_calibrated','r axis0.controller.anticogging_valid','axis.zeroofs?','axis.range?','axis.maxtorque?','axis.idlespring?','axis.axisdamper?','axis.axisfriction?','axis.axisinertia?','axis.esgain?','axis.esdamp?','axis.pos?'){ try{ "$x => $($b.Q($x))" }catch{ "$x => sem resposta" } }
  $nz=0; for($i=0;$i -lt 3600;$i+=50){ if([Placa]::N($b.Q("k $i")) -ne 0){ $nz++ } }; $l+="mapa: $nz de 72 pontos lidos diferentes de zero"
  $l | Tee-Object -FilePath $Arquivo
 }
 elseif($Acao -eq 'gravarmapa'){
  $m=@(Get-Content $Arquivo | Where-Object { $_ } | ForEach-Object { [double]::Parse($_,$ci) }); if($m.Count -ne 3600){ throw "mapa com $($m.Count) linhas" }
  if(($m | Measure-Object -Maximum).Maximum -gt 1.5 -or ($m | Measure-Object -Minimum).Minimum -lt -1.5){ throw 'mapa com valor acima de 1,5 Nm, recusado' }
  [void]$b.W('J 0'); Start-Sleep -Milliseconds 20; $ruim=0
  for($i=0;$i -lt 3600;$i++){ [void]$b.Q("K $i "+$m[$i].ToString('F6',$ci)) }
  for($i=0;$i -lt 3600;$i++){ if([math]::Abs([Placa]::N($b.Q("k $i"))-$m[$i]) -gt 2e-5){ $ruim++ } }
  "divergentes: $ruim"; if($ruim -eq 0 -and $Ligar){ $b.W('J 1'); Start-Sleep -Milliseconds 20 }; "mapa ligado: $($b.Q('j'))"
 }
 else{
  $c=[Placa]::N($b.Q('axis.zeroofs?'))/360; $p0=$b.R('axis0.encoder.pos_estimate')
  if($b.R('axis0.current_state') -ne 8 -or $b.R('axis0.error') -ne 0){ throw 'motor nao esta armado e sem erro' }
  if([math]::Abs($p0-$c) -gt 0.25){ throw "longe do centro: $(($p0-$c)*360) graus" }
  if($b.R('axis0.controller.config.control_mode') -ne 1 -or $b.R('axis0.controller.config.circular_setpoints') -ne 0){ throw 'modo inesperado' }
  if($Meia -gt 0.9 -or $Vel -gt 0.2 -or $Corrente -gt 8){ throw 'pedido acima do limite deste script' }
  $g='axis0.controller.config.'; $ant=@{}; foreach($k in "${g}pos_gain","${g}vel_gain","${g}vel_integrator_gain",'axis0.motor.config.current_lim'){ $ant[$k]=$b.R($k) }
  $sp=[Placa]::N($b.Q('axis.idlespring?')); $dp=[Placa]::N($b.Q('axis.axisdamper?'))
  "antes: $(($ant.GetEnumerator() | ForEach-Object { "$($_.Key.Split('.')[-1])=$($_.Value)" }) -join ' ') mola=$sp amort=$dp"
  $s=New-Object IO.StreamWriter $Arquivo; $s.WriteLine('fase,t,alvo,pos,vel,iq')
  try{
   [void]$b.Q('axis.idlespring=0'); [void]$b.Q('axis.axisdamper=0')
   $b.Set('axis0.motor.config.current_lim',$Corrente); $b.Set("${g}vel_gain",$GanhoVel); $b.Set("${g}vel_integrator_gain",$GanhoInt); $b.Set("${g}pos_gain",$GanhoPos)
   $p0=$b.R('axis0.encoder.pos_estimate'); $b.Set('axis0.controller.input_pos',$p0); $b.Set("${g}control_mode",3); Start-Sleep -Milliseconds 300
   [void]$b.Anda($p0,$c-$Meia,0.1,0.12,$null,'x')
   $n1=$b.Anda($c-$Meia,$c+$Meia,$Vel,0.12,$s,'ida'); $n2=$b.Anda($c+$Meia,$c-$Meia,$Vel,0.12,$s,'volta')
   [void]$b.Anda($c-$Meia,$c,0.1,0.12,$null,'x'); "amostras ida $n1 volta $n2"
  }catch{ "ERRO: $($_.Exception.Message)" }
  finally{ $s.Close()
   $b.W("w ${g}control_mode 1"); Start-Sleep -Milliseconds 50
   foreach($k in $ant.Keys){ try{ $b.Set($k,$ant[$k]) }catch{ "FALHOU AO VOLTAR $k" } }
   [void]$b.Q("axis.idlespring=$sp"); [void]$b.Q("axis.axisdamper=$dp"); Start-Sleep 1
   "depois: modo $($b.Q("r ${g}control_mode")) ganho $($b.Q("r ${g}vel_gain")) corrente $($b.Q('r axis0.motor.config.current_lim')) $($b.Q('axis.idlespring?')) $($b.Q('axis.axisdamper?')) $($b.Q('axis.pos?')) estado $($b.Q('r axis0.current_state')) erro $($b.Q('r axis0.error')) placa $($b.Q('r axis0.motor.fet_thermistor.temperature'))" }
 }
}finally{ $b.Dispose() }
