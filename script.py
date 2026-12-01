import ctypes,os,tkinter as b2
from ctypes import wintypes as b3
from tkinter import ttk as b4
b5=ctypes.windll.user32;b6=ctypes.windll.kernel32
def b7(x,y=0xA5):return x^y
def b8(x):return x
b9=b7(0x80000000^0xA5);b10=b7(0x10000000^0xA5);b11=b7(0x00000008^0xA5);b12=b7(0x00080000^0xA5);b13=b7(0x00000020^0xA5);b14=b7(0x00000080^0xA5);b15=b7(0x0010^0xA5);b16=b7(0x0312^0xA5);b17=b7(0x0001^0xA5);b18=b7(0x2^0xA5);b19=b7(0x0^0xA5);b20=b7(0x1^0xA5);b21=b7(0x11^0xA5);b22=b7(0x1^0xA5);b23=b7(0x2^0xA5);b24=b7(0x4000^0xA5);b25=b7(0x01^0xA5);b26=b7(0x1B^0xA5);b27=b7(0x1^0xA5);b28=b7(0x2^0xA5);b29=b7(0x10^0xA5);b30=b7(0x4^0xA5);b31=b7(2^0xA5);b32=b7(0x1000^0xA5);b33=b7(0x0002^0xA5);b34=b7(0x0008^0xA5);b35=b7(0x0010^0xA5);b36=b7(0x0020^0xA5);b37=b7(0x1000^0xA5);b38=b7(0x2000^0xA5);b39=b7(0x8000^0xA5);b40=b7(0x40^0xA5)
b41=ctypes.c_ssize_t;b42=ctypes.c_size_t;b43=ctypes.WINFUNCTYPE(b41,b3.HWND,b3.UINT,b42,b3.LPARAM);b44=ctypes.WINFUNCTYPE(b3.BOOL,b3.HWND,b3.LPARAM)
class b45(ctypes.Structure):_fields_=[("x",b3.LONG),("y",b3.LONG)]
class b46(ctypes.Structure):_fields_=[("left",b3.LONG),("top",b3.LONG),("right",b3.LONG),("bottom",b3.LONG)]
class b47(ctypes.Structure):_fields_=[("style",b3.UINT),("lpfnWndProc",b43),("cbClsExtra",ctypes.c_int),("cbWndExtra",ctypes.c_int),("hInstance",b3.HINSTANCE),("hIcon",b3.HICON),("hCursor",b3.HANDLE),("hbrBackground",b3.HBRUSH),("lpszMenuName",b3.LPCWSTR),("lpszClassName",b3.LPCWSTR)]
def b48(f,r,a):f.restype=r;f.argtypes=a;return f
b48(b5.DefWindowProcW,b41,[b3.HWND,b3.UINT,b42,b3.LPARAM])
b48(b6.GetModuleHandleW,b3.HINSTANCE,[b3.LPCWSTR])
b48(b5.CreateWindowExW,b3.HWND,[b3.DWORD,b3.LPCWSTR,b3.LPCWSTR,b3.DWORD,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,b3.HWND,b3.HMENU,b3.HINSTANCE,b3.LPVOID])
b48(b5.SetLayeredWindowAttributes,b3.BOOL,[b3.HWND,b3.COLORREF,b3.BYTE,b3.DWORD])
b48(b5.SetWindowDisplayAffinity,b3.BOOL,[b3.HWND,b3.DWORD])
b48(b5.GetWindowDisplayAffinity,b3.BOOL,[b3.HWND,ctypes.POINTER(b3.DWORD)])
b48(b5.SetWindowPos,b3.BOOL,[b3.HWND,b3.HWND,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,b3.UINT])
b48(b5.GetForegroundWindow,b3.HWND,[])
b48(b5.GetWindowTextW,ctypes.c_int,[b3.HWND,b3.LPWSTR,ctypes.c_int])
b48(b5.IsWindowVisible,b3.BOOL,[b3.HWND])
b48(b5.IsWindow,b3.BOOL,[b3.HWND])
b48(b5.IsIconic,b3.BOOL,[b3.HWND])
b48(b5.EnumWindows,b3.BOOL,[b44,b3.LPARAM])
b48(b5.GetWindowRect,b3.BOOL,[b3.HWND,ctypes.POINTER(b46)])
b48(b5.GetAncestor,b3.HWND,[b3.HWND,b3.UINT])
b48(b5.GetWindowThreadProcessId,b3.DWORD,[b3.HWND,ctypes.POINTER(b3.DWORD)])
b48(b5.PeekMessageW,b3.BOOL,[b3.LPMSG,b3.HWND,b3.UINT,b3.UINT,b3.UINT])
b48(b5.TranslateMessage,b3.BOOL,[b3.LPMSG])
b48(b5.DispatchMessageW,ctypes.c_ssize_t,[b3.LPMSG])
b48(b5.RegisterHotKey,b3.BOOL,[b3.HWND,ctypes.c_int,b3.UINT,b3.UINT])
b48(b5.UnregisterHotKey,b3.BOOL,[b3.HWND,ctypes.c_int])
b48(b5.GetAsyncKeyState,ctypes.c_short,[ctypes.c_int])
b48(b5.GetCursorPos,b3.BOOL,[ctypes.POINTER(b45)])
b48(b5.WindowFromPoint,b3.HWND,[b45])
b48(b5.GetSystemMetrics,ctypes.c_int,[ctypes.c_int])
b48(b5.ShowWindow,b3.BOOL,[b3.HWND,ctypes.c_int])
b48(b6.OpenProcess,b3.HANDLE,[b3.DWORD,b3.BOOL,b3.DWORD])
b48(b6.QueryFullProcessImageNameW,b3.BOOL,[b3.HANDLE,b3.DWORD,b3.LPWSTR,ctypes.POINTER(b3.DWORD)])
b48(b6.CloseHandle,b3.BOOL,[b3.HANDLE])
b48(b6.IsWow64Process,b3.BOOL,[b3.HANDLE,ctypes.POINTER(b3.BOOL)])
b48(b6.VirtualAllocEx,ctypes.c_void_p,[b3.HANDLE,ctypes.c_void_p,ctypes.c_size_t,b3.DWORD,b3.DWORD])
b48(b6.WriteProcessMemory,b3.BOOL,[b3.HANDLE,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)])
b48(b6.CreateRemoteThread,b3.HANDLE,[b3.HANDLE,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_void_p,b3.DWORD,ctypes.POINTER(b3.DWORD)])
b48(b6.WaitForSingleObject,b3.DWORD,[b3.HANDLE,b3.DWORD])
b48(b6.VirtualFreeEx,b3.BOOL,[b3.HANDLE,ctypes.c_void_p,ctypes.c_size_t,b3.DWORD])
b49=b3.HWND(1);b50=b3.HWND(0);b51=b3.HWND(-1)
@b43
def b52(x,y,z,w):
 if y==b15:b5.DestroyWindow(x);return 0
 return b5.DefWindowProcW(x,y,z,w)
def b53(x):
 y=ctypes.create_unicode_buffer(256);b5.GetWindowTextW(x,y,256);return y.value
def b54(x):
 y=b46()
 if not b5.GetWindowRect(x,ctypes.byref(y)):return 0,0,0,0
 return y.left,y.top,y.right-y.left,y.bottom-y.top
def b55(x):
 y=b5.GetAncestor(x,b31);return y if y else x
def b56(x):
 y=b3.DWORD(0);return y.value if b5.GetWindowDisplayAffinity(x,ctypes.byref(y)) else None
def b57(x):
 y=b3.DWORD(0);b5.GetWindowThreadProcessId(x,ctypes.byref(y))
 if not y.value:return b8("?")
 z=b6.OpenProcess(b32,False,y.value)
 if not z:return b8("?")
 try:
  w=ctypes.create_unicode_buffer(260);v=b3.DWORD(260)
  if b6.QueryFullProcessImageNameW(z,0,w,ctypes.byref(v)):return os.path.basename(w.value)
 finally:b6.CloseHandle(z)
 return b8("?")
def b58(x):
 y=b3.DWORD(0);b5.GetWindowThreadProcessId(x,ctypes.byref(y));return y.value
def b59(x,y):
 z=b58(x)
 if not z:return False
 w=b33|b34|b35|b36|b32;v=b6.OpenProcess(w,False,z)
 if not v:return False
 try:
  u=b3.BOOL(False);b6.IsWow64Process(v,ctypes.byref(u))
  if u.value:return False
  t=ctypes.cast(b5.SetWindowDisplayAffinity,ctypes.c_void_p).value;s=bytearray()
  s+=b"\x48\x83\xEC\x28";s+=b"\x48\xB9"+(x&0xFFFFFFFFFFFFFFFF).to_bytes(8,"little");s+=b"\x48\xBA"+(y&0xFFFFFFFF).to_bytes(8,"little");s+=b"\x48\xB8"+t.to_bytes(8,"little");s+=b"\xFF\xD0\x48\x83\xC4\x28\xC3"
  r=b6.VirtualAllocEx(v,None,len(s),b37|b38,b40)
  if not r:return False
  try:
   q=ctypes.c_size_t(0)
   if not b6.WriteProcessMemory(v,r,bytes(s),len(s),ctypes.byref(q)):return False
   p=b6.CreateRemoteThread(v,None,0,r,None,0,None)
   if not p:return False
   b6.WaitForSingleObject(p,5000);b6.CloseHandle(p);return True
  finally:b6.VirtualFreeEx(v,r,0,b39)
 finally:b6.CloseHandle(v)
def b60(x=()):
 y=[];z=set(h for h in x if h)
 @b44
 def w(h,_):
  if h not in z and b5.IsWindowVisible(h) and not b5.IsIconic(h):
   v=b53(h)
   if v.strip() and v!=b8("Program Manager"):y.append(h)
  return True
 b5.EnumWindows(w,0);return y
class b61:
 def __init__(s):
  x=b47();x.style=0;x.lpfnWndProc=b52;x.hInstance=b6.GetModuleHandleW(None);x.lpszClassName=b8("DispCapPolicy")
  if not b5.RegisterClassW(ctypes.byref(x)):raise OSError()
  s.a=x;s.b=x.hInstance;s.c=None;s.d=None;s.e=None;s.f={};s.g={};s.h={"hwnd":None,"covered":[]}
 def i(s):return(b5.GetSystemMetrics(76),b5.GetSystemMetrics(77),b5.GetSystemMetrics(78),b5.GetSystemMetrics(79))
 def j(s,x,y,w,h,t=True):
  z=b12|b13|b14
  if t:z|=b11
  v=b5.CreateWindowExW(z,b8("DispCapPolicy"),"",b9|b10,int(x),int(y),int(w),int(h),None,None,s.b,None)
  b5.SetLayeredWindowAttributes(v,0,1,b18);b5.SetWindowDisplayAffinity(v,b20);return v
 def k(s):
  if s.d:b5.DestroyWindow(s.d)
  s.d=None;s.e=None
 def l(s):
  x={s.d,s.c}|set(s.f)|set(s.f.values());x.discard(None);return x
 def m(s):
  if s.h["hwnd"]:s.n()
  if s.d:s.k();return b8("Privacy overlay OFF")
  x,y,w,h=s.i();s.d=s.j(x,y,w,h,True);s.e="black";s.o();return b8("Privacy overlay ON")
 def o(s):
  x=list(s.f.values())
  if s.e=="black":x.append(s.d)
  for y in x:
   if y:b5.SetWindowPos(y,b51,0,0,0,0,b28|b27|b29)
 def p(s,x):
  if not x:return b8("No window selected.")
  if x==s.c:return b8("That's the control panel.")
  if s.h["hwnd"]==x:return b8("That window is the kiosk layer.")
  y=b53(x)
  if x in s.g:
   z=s.g.pop(x)
   b59(x,b19) if z=="injected" else b5.SetWindowDisplayAffinity(x,b19)
   return b8("Restored: ")+repr(y)
  z=s.f.pop(x,None)
  if z is not None:
   b5.DestroyWindow(z)
   if x in s.h["covered"]:s.h["covered"].remove(x)
  if b59(x,b21):
   if b56(x)==b21:s.g[x]="injected";return b8("Excluded: ")+repr(y)
   b59(x,b19)
  if b5.SetWindowDisplayAffinity(x,b21) and b56(x)==b21:s.g[x]="native";return b8("Excluded (native): ")+repr(y)
  w,v,u,t=b54(x)
  if u>0 and t>0:s.f[x]=s.j(w,v,u,t,True);return b8("Masked (fallback overlay): ")+repr(y)
  return b8("FAILED: ")+repr(y)
 def q(s,x):
  if x in s.g:
   y=s.g.pop(x)
   b59(x,b19) if y=="injected" else b5.SetWindowDisplayAffinity(x,b19)
   return b8("Restored: ")+repr(b53(x))
  if x in s.f:
   b5.DestroyWindow(s.f.pop(x))
   if x in s.h["covered"]:s.h["covered"].remove(x)
   return b8("Restored: ")+repr(b53(x))
  return None
 def r(s,x):
  if not x:return b8("No window selected.")
  if x==s.c:return b8("That's the control panel.")
  if s.h["hwnd"]==x:return b8("That window is the kiosk layer.")
  y=b53(x)
  if x in s.g:s.q(x)
  z=s.f.pop(x,None)
  if z is not None:
   b5.DestroyWindow(z)
   if x in s.h["covered"]:s.h["covered"].remove(x)
   return b8("Restored: ")+repr(y)
  w,v,u,t=b54(x)
  if u<=0 or t<=0:return b8("No visible area.")
  s.f[x]=s.j(w,v,u,t,True);s.o();return b8("Masked: ")+repr(y)
 def n(s,x=None):
  if s.h["hwnd"]:
   y=s.h["covered"];s.h={"hwnd":None,"covered":[]}
   for z in y:s.q(z)
   return b8("Kiosk layer OFF")
  if x is None:x=b5.GetForegroundWindow()
  if not x or x==s.c:return b8("No window selected.")
  if x in s.g:s.q(x)
  y=b53(x);z=s.f.pop(x,None)
  if z is not None:b5.DestroyWindow(z)
  s.k();w,v,u,t=s.i();b5.SetWindowPos(x,b49,int(w),int(v),int(u),int(t),b29)
  s.d=s.j(w,v,u,t,False);s.e="content";b5.SetWindowPos(s.d,x,0,0,0,0,b27|b28|b29);s.h={"hwnd":x,"covered":[]};s.s();return b8("Kiosk layer ON: ")+repr(y)
 def s(s):
  x=s.l()|{s.h["hwnd"]};y=[]
  @b44
  def z(w,_):
   if(w not in x and w not in s.g and w not in s.f and b5.IsWindowVisible(w) and not b5.IsIconic(w)):
    v,u,t,q=b54(w)
    if t>0 and q>0:y.append((w,v,u,t,q))
   return True
  b5.EnumWindows(z,0)
  for w,v,u,t,q in y:s.f[w]=s.j(v,u,t,q,True);s.h["covered"].append(w)
 def t(s):
  x=[]
  for y,z in s.f.items():
   if not b5.IsWindow(y):x.append(y)
   else:
    w,v,u,t=b54(y);b5.SetWindowPos(z,None,int(w),int(v),int(u),int(t),b29|b30)
  for y in x:
   b5.DestroyWindow(s.f.pop(y))
   if y in s.h["covered"]:s.h["covered"].remove(y)
  for y in list(s.g):
   if not b5.IsWindow(y):del s.g[y]
  if s.h["hwnd"]:
   if not b5.IsWindow(s.h["hwnd"]):s.n();return
   x,y,w,h=s.i();b5.SetWindowPos(s.h["hwnd"],b49,int(x),int(y),int(w),int(h),b29)
   if s.d:b5.SetWindowPos(s.d,s.h["hwnd"],0,0,0,0,b27|b28|b29)
   s.s()
 def u(s):
  if s.h["hwnd"]:
   x=s.h["covered"];s.h={"hwnd":None,"covered":[]}
   for y in x:s.q(y)
  s.k()
  for x in s.f.values():b5.DestroyWindow(x)
  s.f.clear()
  for x in list(s.g):s.q(x)
  if s.c:b5.SetWindowDisplayAffinity(s.c,b19)
b62,b63,b64,b65,b66=1,2,3,4,5
class b67:
 def __init__(s):
  s.a=b61();s.b=False;s.c="exclude";s.d=[];s.e=[]
  s.f=b2.Tk();s.f.title(b8("Display Capture Policy Manager"));s.f.attributes("-topmost",True);s.f.resizable(False,False);s.f.protocol("WM_DELETE_WINDOW",s.z)
  s.g();s.h=[]
  for x,y in[(b62,0x42),(b63,0x57),(b64,0x45),(b65,0x56),(b66,0x51)]:
   if not b5.RegisterHotKey(None,x,b23|b22|b24,y):raise OSError()
   s.h.append(x)
  s.f.after(100,s.i);s.j=None;s.k();s.ae();s.l();s.m();s.o(b8("Ready."))
 def g(s):
  s.p=b2.StringVar(value=b8("FULL-SCREEN PRIVACY OVERLAY: OFF"))
  b2.Button(s.f,textvariable=s.p,command=lambda:(s.o(s.a.m()),s.m()),bg=b8("#c0392b"),fg="white",font=("Segoe UI",11,"bold"),height=2).pack(padx=10,pady=(10,2),fill="x")
  x=b2.Frame(s.f);x.pack(padx=10,pady=(8,2),fill="x");b2.Label(x,text=b8("Filter:")).pack(side="left")
  s.q=b2.StringVar();s.q.trace_add("write",lambda *_:s.r());b2.Entry(x,textvariable=s.q,width=38).pack(side="left",padx=4)
  y=("prog","title");s.s=b4.Treeview(s.f,columns=y,show="headings",height=9,selectmode="extended")
  s.s.heading("prog",text=b8("Program"));s.s.heading("title",text=b8("Window title"));s.s.column("prog",width=130,anchor="w");s.s.column("title",width=330,anchor="w");s.s.pack(padx=10,pady=(2,2),fill="x")
  b2.Button(s.f,text=b8("Refresh window list"),command=s.k).pack(padx=10,pady=(0,4),fill="x")
  b2.Button(s.f,text=b8("Exclude selected from screen capture\n(window hidden from recording tools)"),command=lambda:s.t("exclude"),bg=b8("#1f6f43"),fg="white",height=2).pack(padx=10,pady=2,fill="x")
  b2.Button(s.f,text=b8("Mask selected in screen capture\n(window area becomes solid overlay)"),command=lambda:s.t("cover"),bg=b8("#8a5a00"),fg="white",height=2).pack(padx=10,pady=2,fill="x")
  b2.Button(s.f,text=b8("Kiosk mode (capture sees only selected window)"),command=lambda:s.t("content"),bg=b8("#123e63"),fg="white",height=1).pack(padx=10,pady=2,fill="x")
  z=b2.Frame(s.f);z.pack(padx=10,pady=4,fill="x");b2.Label(z,text=b8("Or pick by clicking:")).pack(side="left")
  b2.Button(z,text=b8("exclude"),width=11,command=lambda:s.u("exclude")).pack(side="left",padx=2)
  b2.Button(z,text=b8("mask"),width=9,command=lambda:s.u("cover")).pack(side="left",padx=2)
  b2.Label(s.f,text=b8("Active policies:"),fg="#555").pack(padx=10,anchor="w",pady=(6,0))
  s.v=b2.Listbox(s.f,height=4,width=58,selectmode=b2.EXTENDED);s.v.pack(padx=10,fill="x")
  w=b2.Frame(s.f);w.pack(padx=10,pady=(4,0),fill="x")
  b2.Button(w,text=b8("Restore selected"),command=s.x).pack(side="left",fill="x",expand=True)
  b2.Button(w,text=b8("Restore ALL"),command=s.y,bg=b8("#2c3e50"),fg="white").pack(side="left",padx=(4,0),fill="x",expand=True)
  b2.Button(s.f,text=b8("Quit"),command=s.z).pack(padx=10,pady=(4,8),fill="x")
 def k(s):
  x=[s.a.c,s.a.d];y=b60(x);z=[(b57(w),b53(w) or b8("(no title)"),w) for w in y];z.sort(key=lambda r:(r[0].lower(),r[1].lower()));s.e=z;s.r()
 def r(s):
  s.s.delete(*s.s.get_children());s.d=[];x=s.q.get().strip().lower()
  for y,z,w in s.e:
   if x and x not in f"{y} {z}".lower():continue
   s.s.insert("","end",iid=str(len(s.d)),values=(y,z[:60]));s.d.append(w)
 def w(s):return[s.d[int(i)] for i in s.s.selection()]
 def t(s,x):
  y=s.w()
  if not y:s.o(b8("Select one or more rows first."));return
  if x=="content":s.o(s.a.n(y[-1]))
  else:
   for z in y:s.o(s.a.p(z) if x=="exclude" else s.a.r(z))
  s.m()
 def i(s):
  try:
   if not s.a.c:s.a.c=b55(s.f.winfo_id())
   if s.a.c and b5.SetWindowDisplayAffinity(s.a.c,b21):s.o(b8("Control panel excluded from capture."))
  except b2.TclError:pass
 def o(s,x):print("[DCP] "+x)
 def m(s):
  try:
   s.p.set(b8("FULL-SCREEN PRIVACY OVERLAY: ON") if s.a.e=="black" else b8("FULL-SCREEN PRIVACY OVERLAY: OFF"));s.v.delete(0,b2.END);s.ab=[]
   for x,y in s.a.g.items():
    z="excluded (inj)" if y=="injected" else "excluded";s.v.insert(b2.END,f"  {b53(x)[:44]:46} [{z}]");s.ab.append(x)
   for x in s.a.f:
    z="kiosk-hidden" if x in s.a.h["covered"] else "masked";s.v.insert(b2.END,f"  {b53(x)[:44]:46} [{z}]");s.ab.append(x)
   if s.a.h["hwnd"]:s.v.insert(b2.END,f"  {b53(s.a.h['hwnd'])[:44]:46} [KIOSK]");s.ab.append(s.a.h["hwnd"])
  except b2.TclError:pass
 def u(s,x):
  if s.b:return
  s.b=True;s.c=x
  def y():
   if not s.b:return
   if b5.GetAsyncKeyState(b26)&0x8000:s.ac();return
   if b5.GetAsyncKeyState(b25)&0x8000:
    z=b45();b5.GetCursorPos(ctypes.byref(z));w=b55(b5.WindowFromPoint(z))
    if w and w!=s.a.c:s.ad(w);return
   s.j=s.f.after(40,y)
  s.j=s.f.after(400,y)
 def ad(s,x):
  s.b=False
  if s.c=="content":s.o(s.a.n(x))
  elif s.c=="exclude":s.o(s.a.p(x))
  else:s.o(s.a.r(x))
  s.m()
 def ac(s,*x):
  s.b=False
  if s.j:s.f.after_cancel(s.j);s.j=None
  s.o(b8("Selection cancelled."))
 def x(s):
  x=s.v.curselection()
  if not x:s.o(b8("Nothing selected."));return
  for y in x:
   z=s.ab[y]
   if s.a.h["hwnd"]==z:s.o(s.a.n())
   else:s.o(s.a.q(z) or b8("Already restored."))
  s.m()
 def y(s):
  if s.b:s.ac()
  s.a.u();s.o(b8("All policies restored."));s.m()
 def ae(s):
  try:
   x=b3.MSG()
   while b5.PeekMessageW(ctypes.byref(x),None,0,0,b17):
    if x.message==b16 and x.hWnd is None:s.af(int(x.wParam))
    else:b5.TranslateMessage(ctypes.byref(x));b5.DispatchMessageW(ctypes.byref(x))
  except Exception as e:s.o(f"pump error: {e}")
  try:s.f.after(20,s.ae)
  except b2.TclError:pass
 def l(s):
  try:s.a.t();s.a.o()
  except Exception as e:s.o(f"tick error: {e}")
  try:s.f.after(200,s.l)
  except b2.TclError:pass
 def af(s,x):
  if x==b62:s.o(s.a.m());s.m()
  elif x==b63:
   y=s.w() or[b5.GetForegroundWindow()]
   for z in y:s.o(s.a.r(z))
   s.m()
  elif x==b64:
   y=s.w() or[b5.GetForegroundWindow()]
   for z in y:s.o(s.a.p(z))
   s.m()
  elif x==b65:
   y=s.w();s.o(s.a.n(y[-1] if y else None));s.m()
  elif x==b66:s.z()
 def z(s):
  if s.b:s.ac()
  s.a.u()
  for x in s.h:b5.UnregisterHotKey(None,x)
  s.f.destroy();s.f.quit()
if __name__=="__main__":
 x=b67();x.f.mainloop()