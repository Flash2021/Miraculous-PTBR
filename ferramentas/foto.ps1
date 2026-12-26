param([string]$Proc,[string]$Out)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;using System.Runtime.InteropServices;
public class W{[DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);[DllImport("user32.dll")]public static extern bool SetProcessDPIAware();public struct R{public int L,T,Rt,B;}}
"@
[void][W]::SetProcessDPIAware()
$p=Get-Process -Name $Proc -ErrorAction Stop|Where-Object{$_.MainWindowHandle -ne 0}|Select-Object -First 1
$r=New-Object W+R;[void][W]::GetWindowRect($p.MainWindowHandle,[ref]$r)
$b=New-Object Drawing.Bitmap(($r.Rt-$r.L),($r.B-$r.T));$g=[Drawing.Graphics]::FromImage($b);$g.CopyFromScreen($r.L,$r.T,0,0,$b.Size);$b.Save($Out)
"$($p.Id) '$($p.MainWindowTitle)' $($r.L),$($r.T) $($b.Width)x$($b.Height)"
