Add-Type @"
using System;using System.Text;using System.Runtime.InteropServices;
public class C{public delegate bool F(IntPtr h,IntPtr l);[DllImport("user32.dll")]public static extern bool EnumChildWindows(IntPtr p,F f,IntPtr l);[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetWindowText(IntPtr h,StringBuilder s,int n);[DllImport("user32.dll")]public static extern IntPtr SendMessage(IntPtr h,int m,IntPtr w,IntPtr l);[DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,int m,IntPtr w,IntPtr l);
[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);[DllImport("user32.dll")]public static extern IntPtr GetForegroundWindow();[DllImport("user32.dll")]public static extern void keybd_event(byte v,byte s,int f,IntPtr e);
public static IntPtr Ache(IntPtr p,string t){IntPtr r=IntPtr.Zero;EnumChildWindows(p,(h,l)=>{var s=new StringBuilder(200);GetWindowText(h,s,200);if(s.ToString()==t)r=h;return true;},IntPtr.Zero);return r;}
public static void Tecla(byte v,byte s,bool ext){int e=ext?1:0;keybd_event(v,s,e,IntPtr.Zero);System.Threading.Thread.Sleep(90);keybd_event(v,s,e|2,IntPtr.Zero);}}
"@
