param([string]$Teclas='foto',[string]$Pref='p')
# ex.: "enter:1000 esc:1500 foto baixo:400"; fotos em analise\telas\<Pref>N.png
$d=(Resolve-Path "$PSScriptRoot\..").Path; . "$PSScriptRoot\win.ps1"; $F="$PSScriptRoot\foto.ps1"
$p=Get-Process -Id (Get-Content "$d\analise\pid.txt"); $h=$p.MainWindowHandle; [void][C]::SetForegroundWindow($h); Start-Sleep -Milliseconds 600
$M=@{enter=@(0x0D,0x1C,$false);esc=@(0x1B,0x01,$false);back=@(0x08,0x0E,$false);baixo=@(0x28,0x50,$true);cima=@(0x26,0x48,$true);dir=@(0x27,0x4D,$true);esq=@(0x25,0x4B,$true);espaco=@(0x20,0x39,$false);e=@(0x45,0x12,$false);tab=@(0x09,0x0F,$false);q=@(0x51,0x10,$false)}
$n=0
foreach($x in $Teclas.Split(' ')){ $a=$x.Split(':'); $w=700; if($a.Count -gt 1){$w=[int]$a[1]}
 if($a[0] -eq 'foto'){$n++; & $F -Proc MiraculousRiseOfTheSphinx -Out "$d\analise\telas\$Pref$n.png"|Out-Null}
 elseif($a[0] -eq 'espera'){Start-Sleep -Milliseconds $w}
 elseif($a[0] -like 'seg*'){ $c=[byte][char]$a[0].Substring(3).ToUpper(); [C]::keybd_event($c,0,0,[IntPtr]::Zero); Start-Sleep -Milliseconds $w; [C]::keybd_event($c,0,2,[IntPtr]::Zero); Start-Sleep -Milliseconds 800 }
 elseif($a[0].Length -eq 1){ $c=[byte][char]$a[0].ToUpper(); [C]::Tecla($c,0,$false); Start-Sleep -Milliseconds $w }
 else{ if([C]::GetForegroundWindow() -ne $h){'sem foco';break}; $k=$M[$a[0]]; [C]::Tecla($k[0],$k[1],$k[2]); Start-Sleep -Milliseconds $w } }
"fotos $n; vivo $(-not $p.HasExited)"
