import ctypes,os,tkinter as t
from ctypes import wintypes as w
from tkinter import ttk
def _s(*a):return''.join(map(chr,a))
u=ctypes.windll.user32;k=ctypes.windll.kernel32
class b1(ctypes.Structure):_fields_=[(_s(120),w.LONG),(_s(121),w.LONG)]
class b2(ctypes.Structure):_fields_=[(_s(108),w.LONG),(_s(116),w.LONG),(_s(114),w.LONG),(_s(98),w.LONG)]
b3=ctypes.WINFUNCTYPE(ctypes.c_ssize_t,w.HWND,w.UINT,ctypes.c_size_t,w.LPARAM)
b4=ctypes.WINFUNCTYPE(w.BOOL,w.HWND,w.LPARAM)
class b5(ctypes.Structure):_fields_=[(_s(97),w.UINT),(_s(98),b3),(_s(99),ctypes.c_int),(_s(100),ctypes.c_int),(_s(101),w.HINSTANCE),(_s(102),w.HICON),(_s(103),w.HANDLE),(_s(104),w.HBRUSH),(_s(105),w.LPCWSTR),(_s(106),w.LPCWSTR)]
def b6(f,r,a):f.restype=r;f.argtypes=a
b6(u.DefWindowProcW,ctypes.c_ssize_t,[w.HWND,w.UINT,ctypes.c_size_t,w.LPARAM])
b6(k.GetModuleHandleW,w.HINSTANCE,[w.LPCWSTR])
b6(u.CreateWindowExW,w.HWND,[w.DWORD,w.LPCWSTR,w.LPCWSTR,w.DWORD,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,w.HWND,w.HMENU,w.HINSTANCE,w.LPVOID])
b6(u.SetLayeredWindowAttributes,w.BOOL,[w.HWND,w.COLORREF,w.BYTE,w.DWORD])
b6(u.SetWindowDisplayAffinity,w.BOOL,[w.HWND,w.DWORD])
b6(u.GetWindowDisplayAffinity,w.BOOL,[w.HWND,ctypes.POINTER(w.DWORD)])
b6(u.SetWindowPos,w.BOOL,[w.HWND,w.HWND,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,w.UINT])
b6(u.GetForegroundWindow,w.HWND,[])
b6(u.GetWindowTextW,ctypes.c_int,[w.HWND,w.LPWSTR,ctypes.c_int])
b6(u.GetClassNameW,ctypes.c_int,[w.HWND,w.LPWSTR,ctypes.c_int])
b6(u.IsWindowVisible,w.BOOL,[w.HWND])
b6(u.IsWindow,w.BOOL,[w.HWND])
b6(u.IsIconic,w.BOOL,[w.HWND])
b6(u.EnumWindows,w.BOOL,[b4,w.LPARAM])
b6(u.GetWindowRect,w.BOOL,[w.HWND,ctypes.POINTER(b2)])
b6(u.GetAncestor,w.HWND,[w.HWND,w.UINT])
b6(u.GetWindow,w.HWND,[w.HWND,w.UINT])
b6(u.GetWindowThreadProcessId,w.DWORD,[w.HWND,ctypes.POINTER(w.DWORD)])
b6(u.PeekMessageW,w.BOOL,[ctypes.POINTER(w.MSG),w.HWND,w.UINT,w.UINT,w.UINT])
b6(u.TranslateMessage,w.BOOL,[ctypes.POINTER(w.MSG)])
b6(u.DispatchMessageW,ctypes.c_ssize_t,[ctypes.POINTER(w.MSG)])
b6(u.RegisterHotKey,w.BOOL,[w.HWND,ctypes.c_int,w.UINT,w.UINT])
b6(u.UnregisterHotKey,w.BOOL,[w.HWND,ctypes.c_int])
b6(u.GetAsyncKeyState,ctypes.c_short,[ctypes.c_int])
b6(u.GetCursorPos,w.BOOL,[ctypes.POINTER(b1)])
b6(u.WindowFromPoint,w.HWND,[b1])
b6(u.GetSystemMetrics,ctypes.c_int,[ctypes.c_int])
b6(u.DestroyWindow,w.BOOL,[w.HWND])
b6(u.RegisterClassW,w.BOOL,[ctypes.POINTER(b5)])
b6(k.OpenProcess,w.HANDLE,[w.DWORD,w.BOOL,w.DWORD])
b6(k.QueryFullProcessImageNameW,w.BOOL,[w.HANDLE,w.DWORD,w.LPWSTR,ctypes.POINTER(w.DWORD)])
b6(k.CloseHandle,w.BOOL,[w.HANDLE])
b6(k.IsWow64Process,w.BOOL,[w.HANDLE,ctypes.POINTER(w.BOOL)])
b6(k.VirtualAllocEx,ctypes.c_void_p,[w.HANDLE,ctypes.c_void_p,ctypes.c_size_t,w.DWORD,w.DWORD])
b6(k.WriteProcessMemory,w.BOOL,[w.HANDLE,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_size_t)])
b6(k.CreateRemoteThread,w.HANDLE,[w.HANDLE,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_void_p,w.DWORD,ctypes.POINTER(w.DWORD)])
b6(k.WaitForSingleObject,w.DWORD,[w.HANDLE,w.DWORD])
b6(k.VirtualFreeEx,w.BOOL,[w.HANDLE,ctypes.c_void_p,ctypes.c_size_t,w.DWORD])
@b3
def b7(h,m,a,b):
 if m==0x10:u.DestroyWindow(h);return 0
 return u.DefWindowProcW(h,m,a,b)
def b8(h):
 x=ctypes.create_unicode_buffer(256);u.GetWindowTextW(h,x,256);return x.value
def b9(h):
 x=ctypes.create_unicode_buffer(256);u.GetClassNameW(h,x,256);return x.value
def b10(h):
 x=b2()
 if not u.GetWindowRect(h,ctypes.byref(x)):return 0,0,0,0
 return x.l,x.t,x.r-x.l,x.b-x.t
def b11(h):
 x=u.GetAncestor(h,2);return x if x else h
def b12(h):
 x=w.DWORD(0);return x.value if u.GetWindowDisplayAffinity(h,ctypes.byref(x)) else None
def b13(h):
 x=w.DWORD(0);u.GetWindowThreadProcessId(h,ctypes.byref(x));return x.value
def b14(h):
 p=b13(h)
 if not p:return _s(63)
 x=k.OpenProcess(0x1000,False,p)
 if not x:return _s(63)
 try:
  n=ctypes.create_unicode_buffer(260);q=w.DWORD(260)
  if k.QueryFullProcessImageNameW(x,0,n,ctypes.byref(q)):return os.path.basename(n.value)
 finally:k.CloseHandle(x)
 return _s(63)
def b15(h,a):
 p=b13(h)
 if not p:return False
 q=k.OpenProcess(0x0002|0x0008|0x0010|0x0020|0x1000,False,p)
 if not q:return False
 try:
  z=w.BOOL(False);k.IsWow64Process(q,ctypes.byref(z))
  if z.value:return False
  f=ctypes.cast(u.SetWindowDisplayAffinity,ctypes.c_void_p).value
  c=b"\x48\x83\xEC\x28\x48\xB9"+(h&0xFFFFFFFFFFFFFFFF).to_bytes(8,"little")+b"\x48\xBA"+(a&0xFFFFFFFF).to_bytes(8,"little")+b"\x48\xB8"+f.to_bytes(8,"little")+b"\xFF\xD0\x48\x83\xC4\x28\xC3"
  m=k.VirtualAllocEx(q,None,len(c),0x1000|0x2000,0x40)
  if not m:return False
  try:
   wr=ctypes.c_size_t(0)
   if not k.WriteProcessMemory(q,m,c,len(c),ctypes.byref(wr)):return False
   th=k.CreateRemoteThread(q,None,0,m,None,0,None)
   if not th:return False
   k.WaitForSingleObject(th,5000);k.CloseHandle(th);return True
  finally:k.VirtualFreeEx(q,m,0,0x8000)
 finally:k.CloseHandle(q)
def b16(x=()):
 o=[];ex=set(h for h in x if h)
 @b4
 def cb(h,_):
  if h not in ex and u.IsWindowVisible(h) and not u.IsIconic(h):
   tt=b8(h)
   if tt.strip() and tt!=_s(80,114,111,103,114,97,109,32,77,97,110,97,103,101,114):o.append(h)
  return True
 u.EnumWindows(cb,0);return o
class b17:
 def __init__(s):
  wc=b5();wc.a=0;wc.b=b7;wc.e=k.GetModuleHandleW(None);wc.j=_s(88)
  if not u.RegisterClassW(ctypes.byref(wc)):raise OSError()
  s.a=wc;s.b=wc.e;s.c=None;s.d=None;s.e=None;s.f={};s.g={};s.h=None;s.i=[];s.j={};s.k=set()
 def l(s):return(u.GetSystemMetrics(76),u.GetSystemMetrics(77),u.GetSystemMetrics(78),u.GetSystemMetrics(79))
 def m(s,x,y,w,h,top=True):
  e=0x00080000|0x00000020|0x00000080
  if top:e|=0x00000008
  hw=u.CreateWindowExW(e,_s(88),"",0x80000000|0x10000000,int(x),int(y),int(w),int(h),None,None,s.b,None)
  u.SetLayeredWindowAttributes(hw,0,1,2)
  u.SetWindowDisplayAffinity(hw,1)
  return hw
 def n(s):
  if s.d:u.DestroyWindow(s.d)
  s.d=None;s.e=None
 def o(s):
  if s.e==_s(99,111,110,116,101,110,116) and s.h:
   for hw in s.f.values():
    if hw:u.SetWindowPos(hw,s.h,0,0,0,0,0x0002|0x0001|0x0010)
   return
  ts=list(s.f.values())
  if s.e==_s(98,108,97,99,107):ts.append(s.d)
  for hw in ts:
   if hw:u.SetWindowPos(hw,-1,0,0,0,0,0x0002|0x0001|0x0010)
 def p(s):
  if s.h:s.u()
  if s.d:s.n();return _s(79,118,101,114,108,97,121,32,79,70,70)
  x,y,w,h=s.l();s.d=s.m(x,y,w,h,True);s.e=_s(98,108,97,99,107);s.o();return _s(79,118,101,114,108,97,121,32,79,78)
 def q(s,hw):
  if not hw:return _s(110,111,110,101)
  if hw==s.c:return _s(115,101,108,102)
  if s.h==hw:return _s(107,105,111,115,107)
  tt=b8(hw)
  if hw in s.g:
   how=s.g.pop(hw)
   b15(hw,0) if how==_s(105,110,106,101,99,116,101,100) else u.SetWindowDisplayAffinity(hw,0)
   return _s(82,101,115,116,111,114,101,58,32)+repr(tt)
  ov=s.f.pop(hw,None)
  if ov is not None:
   u.DestroyWindow(ov)
   if hw in s.i:s.i.remove(hw)
  if b15(hw,0x11):
   if b12(hw)==0x11:s.g[hw]=_s(105,110,106,101,99,116,101,100);return _s(69,120,99,108,58,32)+repr(tt)
   b15(hw,0)
  if u.SetWindowDisplayAffinity(hw,0x11) and b12(hw)==0x11:s.g[hw]=_s(110,97,116,105,118,101);return _s(69,120,99,108,45,110,58,32)+repr(tt)
  x,y,w,ht=b10(hw)
  if w>0 and ht>0:s.f[hw]=s.m(x,y,w,ht,True);return _s(77,97,115,107,58,32)+repr(tt)
  return _s(70,65,73,76,58,32)+repr(tt)
 def r(s,hw):
  if hw in s.g:
   how=s.g.pop(hw)
   b15(hw,0) if how==_s(105,110,106,101,99,116,101,100) else u.SetWindowDisplayAffinity(hw,0)
   return _s(82,101,115,116,111,114,101,100,58,32)+repr(b8(hw))
  if hw in s.f:
   u.DestroyWindow(s.f.pop(hw))
   if hw in s.i:s.i.remove(hw)
   return _s(82,101,115,116,111,114,101,100,58,32)+repr(b8(hw))
  return None
 def t(s,hw):
  if not hw:return _s(110,111,110,101)
  if hw==s.c:return _s(115,101,108,102)
  if s.h==hw:return _s(107,105,111,115,107)
  tt=b8(hw)
  if hw in s.g:s.r(hw)
  ov=s.f.pop(hw,None)
  if ov is not None:
   u.DestroyWindow(ov)
   if hw in s.i:s.i.remove(hw)
   return _s(82,101,115,116,111,114,101,58,32)+repr(tt)
  x,y,w,ht=b10(hw)
  if w<=0 or ht<=0:return _s(110,111,97,114,101,97)
  s.f[hw]=s.m(x,y,w,ht,True);s.o();return _s(77,97,115,107,58,32)+repr(tt)
 def u(s):
  if not s.h:return None
  for wnd,(how,prev) in list(s.j.items()):
   if u.IsWindow(wnd) and wnd not in s.g:
    p=prev if prev is not None else 0
    if how==_s(105,110,106,101,99,116,101,100):
     if not b15(wnd,p):u.SetWindowDisplayAffinity(wnd,p)
    else:u.SetWindowDisplayAffinity(wnd,p)
  s.j.clear();s.k.clear();s.h=None;s.i=[];s.n();return _s(75,105,111,115,107,32,79,70,70)
 def v(s,hw=None):
  if s.h:return s.u()
  if hw is None:hw=u.GetForegroundWindow()
  return s.w(hw)
 def w(s,hw):
  if not hw or not u.IsWindow(hw):return _s(110,111,110,101)
  if hw==s.c:return _s(115,101,108,102)
  tt=b8(hw)
  if hw in s.g:s.r(hw)
  ov=s.f.pop(hw,None)
  if ov is not None:u.DestroyWindow(ov)
  s.n()
  x,y,w,ht=s.l()
  s.d=s.m(x,y,w,ht,False);s.e=_s(99,111,110,116,101,110,116)
  u.SetWindowPos(s.d,hw,0,0,0,0,0x0001|0x0002|0x0010)
  s.h=hw;s.i=[];s.j={};s.k=set()
  if s.c:u.SetWindowDisplayAffinity(s.c,0x11)
  s.x();s.o();return _s(75,105,111,115,107,58,32)+repr(tt)
 def x(s):
  tg=s.h
  if not tg or not u.IsWindow(tg):return
  sk=set(s.f.values())|{s.d,s.c,tg};sk.discard(None)
  tp=b13(tg);tt=b8(tg);tc=b9(tg)
  wnd=u.GetWindow(tg,3)
  while wnd:
   if (wnd not in sk and wnd not in s.g and wnd not in s.j and wnd not in s.k and u.IsWindowVisible(wnd) and not u.IsIconic(wnd) and b9(wnd) not in (_s(80,114,111,103,109,97,110),_s(87,111,114,107,101,114,87)) and b8(wnd)!=_s(80,114,111,103,114,97,109,32,77,97,110,97,103,101,114) and not ((tp and b13(wnd)==tp) or (tt and b8(wnd)==tt) or (tc==_s(65,112,112,108,105,99,97,116,105,111,110,70,114,97,109,101,87,105,110,100,111,119) and b9(wnd)==_s(87,105,110,100,111,119,115,46,85,73,46,67,111,114,101,46,67,111,114,101,87,105,110,100,111,119)))):
    x,y,w,ht=b10(wnd)
    if w>0 and ht>0:
     prev=b12(wnd)
     if prev==0x11:pass
     else:
      how=None
      if b15(wnd,0x11):
       if b12(wnd)==0x11:how=_s(105,110,106,101,99,116,101,100)
       else:b15(wnd,0)
      if not how and u.SetWindowDisplayAffinity(wnd,0x11) and b12(wnd)==0x11:how=_s(110,97,116,105,118,101)
      if how:s.j[wnd]=(how,prev)
      else:s.k.add(wnd)
   wnd=u.GetWindow(wnd,3)
 def y(s):
  dl=[]
  for t_,ov in s.f.items():
   if not u.IsWindow(t_):dl.append(t_)
   else:
    x,y,w,ht=b10(t_)
    u.SetWindowPos(ov,None,int(x),int(y),int(w),int(ht),0x0010|0x0004)
  for t_ in dl:
   u.DestroyWindow(s.f.pop(t_))
   if t_ in s.i:s.i.remove(t_)
  for hw in list(s.g):
   if not u.IsWindow(hw):del s.g[hw]
  if s.h:
   if not u.IsWindow(s.h):s.u();return
   if s.d:u.SetWindowPos(s.d,s.h,0,0,0,0,0x0001|0x0002|0x0010)
   for wnd in list(s.j):
    if not u.IsWindow(wnd):s.j.pop(wnd,None)
   for wnd in list(s.k):
    if not u.IsWindow(wnd):s.k.discard(wnd)
   s.x()
 def z(s):
  s.u();s.n()
  for ov in s.f.values():u.DestroyWindow(ov)
  s.f.clear()
  for hw in list(s.g):s.r(hw)
  if s.c:u.SetWindowDisplayAffinity(s.c,0)
def b18(p,tt,cmd,bg,hv,fg,fnt,h=1):
 b=t.Button(p,text=tt,command=cmd,bg=bg,fg=fg,font=fnt,height=h,relief=_s(102,108,97,116),bd=0,activebackground=hv,activeforeground=fg,cursor=_s(104,97,110,100,50),justify=_s(99,101,110,116,101,114))
 b.bind(_s(60,69,110,116,101,114,62),lambda _:b.config(bg=hv))
 b.bind(_s(60,76,101,97,118,101,62),lambda _:b.config(bg=bg))
 return b
def b19(p,title=None):
 c=t.Frame(p,bg=_s(35,70,70,70,70,70,70),highlightbackground=_s(35,69,49,69,49,69,49),highlightthickness=1)
 c.pack(fill=_s(120),padx=14,pady=5)
 i=t.Frame(c,bg=_s(35,70,70,70,70,70,70))
 i.pack(fill=_s(120),padx=14,pady=10)
 if title:t.Label(i,text=title,bg=_s(35,70,70,70,70,70,70),fg=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),11,_s(98,111,108,100))).pack(anchor=_s(119),pady=(0,6))
 return i
def b20(p,tt):
 return t.Label(p,text=tt,bg=_s(35,69,67,69,67,69,69),fg=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),9,_s(98,111,108,100)),padx=7,pady=1,highlightbackground=_s(35,67,57,67,57,67,70),highlightthickness=1)
class b21:
 def __init__(s):
  s.a=b17();s.b=False;s.c=_s(101,120,99,108,117,100,101);s.d=[];s.e=[];s.f=[];s.g=[]
  s.h=t.Tk();s.h.title(_s(68,105,115,112,108,97,121,32,67,97,112,116,117,114,101,32,80,111,108,105,99,121,32,77,97,110,97,103,101,114))
  s.h.attributes(_s(45,116,111,112,109,111,115,116),True);s.h.resizable(False,False);s.h.configure(bg=_s(35,70,51,70,51,70,51))
  s.h.protocol(_s(87,77,95,68,69,76,69,84,69,95,87,73,78,68,79,87),s.u)
  s.i()
  for hid,vk in [(1,0x42),(2,0x57),(3,0x45),(4,0x56),(5,0x51)]:
   if not u.RegisterHotKey(None,hid,0x0002|0x0001|0x4000,vk):raise OSError()
   s.g.append(hid)
  s.h.after(100,s.y);s.k();s.r();s.l()
 def i(s):
  st=ttk.Style(s.h)
  try:st.theme_use(_s(99,108,97,109))
  except t.TclError:pass
  st.configure(_s(67,46,84,114,101,101,118,105,101,119),background=_s(35,70,70,70,70,70,70),fieldbackground=_s(35,70,70,70,70,70,70),foreground=_s(35,49,66,49,66,49,66),rowheight=28,font=(_s(83,101,103,111,101,32,85,73),10),borderwidth=0)
  st.configure(_s(67,46,84,114,101,101,118,105,101,119,46,72,101,97,100,105,110,103),background=_s(35,70,57,70,57,70,57),foreground=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),10),relief=_s(102,108,97,116),borderwidth=0,padding=(6,6))
  st.map(_s(67,46,84,114,101,101,118,105,101,119,46,72,101,97,100,105,110,103),background=[(_s(97,99,116,105,118,101),_s(35,70,48,70,48,70,48))])
  st.map(_s(67,46,84,114,101,101,118,105,101,119),background=[(_s(115,101,108,101,99,116,101,100),_s(35,67,67,69,52,70,55))],foreground=[(_s(115,101,108,101,99,116,101,100),_s(35,49,66,49,66,49,66))])
  hd=t.Frame(s.h,bg=_s(35,70,51,70,51,70,51));hd.pack(fill=_s(120))
  hl=t.Frame(hd,bg=_s(35,70,51,70,51,70,51));hl.pack(side=_s(108,101,102,116),padx=(18,0),pady=(14,6))
  t.Label(hl,text=_s(68,105,115,112,108,97,121,32,67,97,112,116,117,114,101,32,80,111,108,105,99,121,32,77,97,110,97,103,101,114),bg=_s(35,70,51,70,51,70,51),fg=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),15,_s(98,111,108,100))).pack(anchor=_s(119))
  t.Label(hl,text=_s(72,105,100,101,32,119,105,110,100,111,119,115,32,102,114,111,109,32,115,99,114,101,101,110,32,114,101,99,111,114,100,105,110,103,32,38,32,115,104,97,114,105,110,103,46),bg=_s(35,70,51,70,51,70,51),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(anchor=_s(119),pady=(2,0))
  b18(hd,_s(81,117,105,116),s.u,_s(35,69,70,69,70,69,70),_s(35,69,50,69,50,69,50),_s(35,49,66,49,66,49,66),(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(114,105,103,104,116),anchor=_s(110),padx=18,pady=(16,6),ipadx=14,ipady=2)
  sb=t.Frame(s.h,bg=_s(35,70,65,70,65,70,65),highlightbackground=_s(35,69,49,69,49,69,49),highlightthickness=1);sb.pack(side=_s(98,111,116,116,111,109),fill=_s(120))
  s.dt=t.Label(sb,text=_s(9679),bg=_s(35,70,65,70,65,70,65),fg=_s(35,57,65,57,65,57,65),font=(_s(83,101,103,111,101,32,85,73),12));s.dt.pack(side=_s(108,101,102,116),padx=(14,4),pady=4)
  s.sv=t.StringVar(value=_s(83,116,97,114,116,105,110,103,46,46,46))
  t.Label(sb,textvariable=s.sv,bg=_s(35,70,65,70,65,70,65),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10),anchor=_s(119)).pack(side=_s(108,101,102,116),fill=_s(120),expand=True)
  s.cv=t.StringVar(value=_s(48,32,97,99,116,105,118,101))
  t.Label(sb,textvariable=s.cv,bg=_s(35,70,65,70,65,70,65),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(114,105,103,104,116),padx=14)
  inn=b19(s.h)
  s.ov=t.StringVar(value=_s(70,85,76,76,45,83,67,82,69,69,78,32,80,82,73,86,65,67,89,32,79,86,69,82,76,65,89,58,32,79,70,70))
  bt=b18(inn,None,lambda:(s.q(s.a.p()),s.m()),_s(35,67,52,50,66,49,67),_s(35,68,49,51,66,50,66),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),11,_s(98,111,108,100)),2)
  bt.config(textvariable=s.ov);bt.pack(fill=_s(120),pady=(0,4))
  t.Label(inn,text=_s(84,104,101,32,119,104,111,108,101,32,115,99,114,101,101,110,32,116,117,114,110,115,32,98,108,97,99,107,32,105,110,32,114,101,99,111,114,100,105,110,103,115,46),bg=_s(35,70,70,70,70,70,70),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(anchor=_s(119))
  inn=b19(s.h,_s(87,105,110,100,111,119,115))
  rw=t.Frame(inn,bg=_s(35,70,70,70,70,70,70));rw.pack(fill=_s(120),pady=(0,6))
  t.Label(rw,text=_s(70,105,108,116,101,114,58),bg=_s(35,70,70,70,70,70,70),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116))
  s.fv=t.StringVar();s.fv.trace_add(_s(119,114,105,116,101),lambda *_:s.j())
  t.Entry(rw,textvariable=s.fv,width=40,font=(_s(83,101,103,111,101,32,85,73),10),relief=_s(102,108,97,116),highlightthickness=1,highlightbackground=_s(35,69,49,69,49,69,49),highlightcolor=_s(35,48,48,54,55,67,48)).pack(side=_s(108,101,102,116),padx=8,ipady=3)
  s.tree=ttk.Treeview(inn,columns=(_s(112,114,111,103),_s(116,105,116,108,101)),show=_s(104,101,97,100,105,110,103,115),height=6,selectmode=_s(101,120,116,101,110,100,101,100),style=_s(67,46,84,114,101,101,118,105,101,119))
  s.tree.heading(_s(112,114,111,103),text=_s(80,114,111,103,114,97,109));s.tree.heading(_s(116,105,116,108,101),text=_s(87,105,110,100,111,119,32,116,105,116,108,101))
  s.tree.column(_s(112,114,111,103),width=150,anchor=_s(119));s.tree.column(_s(116,105,116,108,101),width=360,anchor=_s(119))
  s.tree.pack(fill=_s(120))
  b18(inn,_s(82,101,102,114,101,115,104,32,119,105,110,100,111,119,32,108,105,115,116),s.k,_s(35,69,70,69,70,69,70),_s(35,69,50,69,50,69,50),_s(35,49,66,49,66,49,66),(_s(83,101,103,111,101,32,85,73),10)).pack(fill=_s(120),pady=(8,0))
  inn=b19(s.h,_s(65,112,112,108,121,32,116,111,32,115,101,108,101,99,116,101,100,32,119,105,110,100,111,119,40,115,41))
  b18(inn,_s(69,120,99,108,117,100,101,32,115,101,108,101,99,116,101,100,32,102,114,111,109,32,115,99,114,101,101,110,32,99,97,112,116,117,114,101,10,40,119,105,110,100,111,119,32,104,105,100,100,101,110,32,102,114,111,109,32,114,101,99,111,114,100,105,110,103,32,116,111,111,108,115,41),lambda:s.n(_s(101,120,99,108,117,100,101)),_s(35,48,70,55,66,48,70),_s(35,50,49,56,65,50,49),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),11,_s(98,111,108,100)),2).pack(fill=_s(120),pady=(0,6))
  b18(inn,_s(77,97,115,107,32,115,101,108,101,99,116,101,100,32,105,110,32,115,99,114,101,101,110,32,99,97,112,116,117,114,101,10,40,119,105,110,100,111,119,32,97,114,101,97,32,98,101,99,111,109,101,115,32,115,111,108,105,100,32,111,118,101,114,108,97,121,41),lambda:s.n(_s(99,111,118,101,114)),_s(35,66,52,53,52,48,65),_s(35,67,52,54,53,49,56),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),11,_s(98,111,108,100)),2).pack(fill=_s(120),pady=(0,6))
  b18(inn,_s(75,105,111,115,107,32,109,111,100,101,32,40,99,97,112,116,117,114,101,32,115,101,101,115,32,111,110,108,121,32,115,101,108,101,99,116,101,100,32,119,105,110,100,111,119,41),lambda:s.n(_s(99,111,110,116,101,110,116)),_s(35,48,48,54,55,67,48),_s(35,49,69,55,66,67,56),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),11,_s(98,111,108,100)),1).pack(fill=_s(120),pady=(0,8))
  pr=t.Frame(inn,bg=_s(35,70,70,70,70,70,70));pr.pack(fill=_s(120))
  t.Label(pr,text=_s(79,114,32,112,105,99,107,32,98,121,32,99,108,105,99,107,105,110,103,58),bg=_s(35,70,70,70,70,70,70),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116))
  b18(pr,_s(101,120,99,108,117,100,101),lambda:s.o(_s(101,120,99,108,117,100,101)),_s(35,48,70,55,66,48,70),_s(35,50,49,56,65,50,49),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116),padx=(8,2),ipadx=6)
  b18(pr,_s(109,97,115,107),lambda:s.o(_s(99,111,118,101,114)),_s(35,66,52,53,52,48,65),_s(35,67,52,54,53,49,56),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116),padx=2,ipadx=6)
  inn=b19(s.h,_s(65,99,116,105,118,101,32,112,111,108,105,99,105,101,115))
  s.pl=t.Listbox(inn,height=4,width=58,selectmode=t.EXTENDED,bg=_s(35,70,70,70,70,70,70),fg=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),10),relief=_s(102,108,97,116),highlightthickness=1,highlightbackground=_s(35,69,49,69,49,69,49),selectbackground=_s(35,67,67,69,52,70,55),selectforeground=_s(35,49,66,49,66,49,66),activestyle=_s(110,111,110,101))
  s.pl.pack(fill=_s(120))
  rw=t.Frame(inn,bg=_s(35,70,70,70,70,70,70));rw.pack(fill=_s(120),pady=(8,0))
  b18(rw,_s(82,101,115,116,111,114,101,32,115,101,108,101,99,116,101,100),s.p,_s(35,69,70,69,70,69,70),_s(35,69,50,69,50,69,50),_s(35,49,66,49,66,49,66),(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116),fill=_s(120),expand=True)
  b18(rw,_s(82,101,115,116,111,114,101,32,65,76,76),s.v,_s(35,52,65,52,65,52,65),_s(35,53,65,53,65,53,65),_s(119,104,105,116,101),(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116),padx=(8,0),fill=_s(120),expand=True)
  inn=b19(s.h,_s(75,101,121,98,111,97,114,100,32,115,104,111,114,116,99,117,116,115))
  for keys,desc in [((_s(67,116,114,108),_s(65,108,116),_s(66)),_s(70,117,108,108,45,115,99,114,101,101,110,32,111,118,101,114,108,97,121,32,111,110,47,111,102,102)),((_s(67,116,114,108),_s(65,108,116),_s(69)),_s(69,120,99,108,117,100,101,32,115,101,108,101,99,116,101,100,32,119,105,110,100,111,119)),((_s(67,116,114,108),_s(65,108,116),_s(87)),_s(77,97,115,107,32,115,101,108,101,99,116,101,100,32,119,105,110,100,111,119)),((_s(67,116,114,108),_s(65,108,116),_s(86)),_s(75,105,111,115,107,32,109,111,100,101)),((_s(67,116,114,108),_s(65,108,116),_s(81)),_s(81,117,105,116,32,38,32,114,101,115,116,111,114,101,32,97,108,108))]:
   ln=t.Frame(inn,bg=_s(35,70,70,70,70,70,70));ln.pack(anchor=_s(119),pady=2)
   for i_,ky in enumerate(keys):
    if i_:t.Label(ln,text=_s(43),bg=_s(35,70,70,70,70,70,70),fg=_s(35,54,66,54,66,54,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116),padx=3)
    b20(ln,ky).pack(side=_s(108,101,102,116))
   t.Label(ln,text=_s(32,32,32)+desc,bg=_s(35,70,70,70,70,70,70),fg=_s(35,49,66,49,66,49,66),font=(_s(83,101,103,111,101,32,85,73),10)).pack(side=_s(108,101,102,116))
 def j(s):
  s.tree.delete(*s.tree.get_children());s.e=[]
  nd=s.fv.get().strip().lower()
  for p,tt,hw in s.d:
   if nd and nd not in f"{p} {tt}".lower():continue
   s.tree.insert("", "end", iid=str(len(s.e)), values=(p, tt[:60]))
   s.e.append(hw)
 def k(s):
  sk=[s.a.c,s.a.d];hws=b16(sk)
  rows=[(b14(x),b8(x) or _s(40,110,111,32,116,105,116,108,101,41),x) for x in hws]
  rows.sort(key=lambda r:(r[0].lower(),r[1].lower()))
  s.d=rows;s.j()
 def l(s):
  try:
   s.ov.set(_s(70,85,76,76,45,83,67,82,69,69,78,32,80,82,73,86,65,67,89,32,79,86,69,82,76,65,89,58,32,79,78) if s.a.e==_s(98,108,97,99,107) else _s(70,85,76,76,45,83,67,82,69,69,78,32,80,82,73,86,65,67,89,32,79,86,69,82,76,65,89,58,32,79,70,70))
   s.pl.delete(0,t.END);s.f=[]
   for hw,how in s.a.g.items():
    tag=_s(101,120,99,108,117,100,101,100,32,40,105,110,106,41) if how==_s(105,110,106,101,99,116,101,100) else _s(101,120,99,108,117,100,101,100)
    s.pl.insert(t.END,f"  {b8(hw)[:44]:46} [{tag}]");s.f.append(hw)
   for hw in s.a.f:
    tag=_s(107,105,111,115,107,45,104,105,100,100,101,110) if hw in s.a.i else _s(109,97,115,107,101,100)
    s.pl.insert(t.END,f"  {b8(hw)[:44]:46} [{tag}]");s.f.append(hw)
   if s.a.h:
    s.pl.insert(t.END,f"  {b8(s.a.h)[:44]:46} [{_s(75,73,79,83,75)}]");s.f.append(s.a.h)
   n_=len(s.f);s.cv.set(f"{n_} {_s(97,99,116,105,118,101)}" if n_!=1 else _s(49,32,97,99,116,105,118,101))
   s.dt.config(fg=_s(35,67,52,50,66,49,67) if s.a.e==_s(98,108,97,99,107) else (_s(35,48,48,54,55,67,48) if s.a.h else _s(35,57,65,57,65,57,65)))
  except t.TclError:pass
 def m(s):
  sel=s.pl.curselection()
  if not sel:s.q(_s(78,111,116,104,105,110,103));return
  for i_ in sel:
   hw=s.f[i_]
   if s.a.h==hw:s.q(s.a.v())
   else:s.q(s.a.r(hw) or _s(97,108,114,101,97,100,121))
  s.l()
 def n(s,md):
  tg=[s.e[int(x)] for x in s.tree.selection()]
  if not tg:s.q(_s(83,101,108,101,99,116,32,114,111,119,115));return
  if md==_s(99,111,110,116,101,110,116):s.q(s.a.v(tg[-1]))
  else:
   for hw in tg:s.q(s.a.q(hw) if md==_s(101,120,99,108,117,100,101) else s.a.t(hw))
  s.l()
 def o(s,md):
  if s.b:return
  s.b=True;s.c=md;s.sv.set(_s(67,108,105,99,107,32,116,97,114,103,101,116,32,102,111,114,32)+md+_s(32,45,32,69,83,67,32,99,97,110,99,101,108,115))
  def poll():
   if not s.b:return
   if u.GetAsyncKeyState(0x1B)&0x8000:s.w();return
   if u.GetAsyncKeyState(0x01)&0x8000:
    p=b1();u.GetCursorPos(ctypes.byref(p));hw=b11(u.WindowFromPoint(p))
    if hw and hw!=s.a.c:s.x(hw);return
   s.pt=s.h.after(40,poll)
  s.pt=s.h.after(400,poll)
 def w(s,*_a):
  s.b=False
  if s.pt:s.h.after_cancel(s.pt);s.pt=None
  s.q(_s(67,97,110,99,101,108,108,101,100))
 def x(s,hw):
  s.b=False
  if s.c==_s(99,111,110,116,101,110,116):s.q(s.a.v(hw))
  elif s.c==_s(101,120,99,108,117,100,101):s.q(s.a.q(hw))
  else:s.q(s.a.t(hw))
  s.l()
 def p(s):
  sel=s.pl.curselection()
  if not sel:s.q(_s(78,111,116,104,105,110,103));return
  for i_ in sel:
   hw=s.f[i_]
   if s.a.h==hw:s.q(s.a.v())
   else:s.q(s.a.r(hw) or _s(97,108,114,101,97,100,121))
  s.l()
 def q(s,m):print(_s(91,68,67,80,93,32)+m);s.sv.set(m)
 def r(s):
  try:
   m=w.MSG()
   while u.PeekMessageW(ctypes.byref(m),None,0,0,0x0001):
    if m.message==0x0312 and m.hWnd is None:s.t(int(m.wParam))
    else:u.TranslateMessage(ctypes.byref(m));u.DispatchMessageW(ctypes.byref(m))
  except Exception as e:s.q(_s(112,117,109,112,32)+str(e))
  try:s.h.after(20,s.r)
  except t.TclError:pass
 def s(s):
  try:s.a.y();s.a.o()
  except Exception as e:s.q(_s(116,105,99,107,32)+str(e))
  try:s.h.after(200,s.s)
  except t.TclError:pass
 def t(s,i):
  if i==1:s.q(s.a.p());s.l()
  elif i==2:
   for hw in ([s.e[int(x)] for x in s.tree.selection()] or [u.GetForegroundWindow()]):s.q(s.a.t(hw))
   s.l()
  elif i==3:
   for hw in ([s.e[int(x)] for x in s.tree.selection()] or [u.GetForegroundWindow()]):s.q(s.a.q(hw))
   s.l()
  elif i==4:
   tg=[s.e[int(x)] for x in s.tree.selection()];s.q(s.a.v(tg[-1] if tg else None));s.l()
  elif i==5:s.u()
 def u(s):
  if s.b:s.w()
  s.a.z()
  for hid in s.g:u.UnregisterHotKey(None,hid)
  s.h.destroy();s.h.quit()
 def v(s):
  if s.b:s.w()
  s.a.z();s.q(_s(65,108,108,32,114,101,115,116,111,114,101,100));s.l()
 def y(s):
  try:
   if not s.a.c:s.a.c=b11(s.h.winfo_id())
   if s.a.c and u.SetWindowDisplayAffinity(s.a.c,0x11):s.q(_s(80,97,110,101,108,32,101,120,99,108,117,100,101,100))
  except t.TclError:pass
if __name__=="__main__":
 x=b21()
 try:x.h.mainloop()
 finally:
  try:x.a.z()
  except:pass
