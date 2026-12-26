# cool.py   pauses this film's own Blender process when the chip is too hot, continues it when cooler. Ends when no render is left for 5 minutes
import ctypes, subprocess, time
HOT, OK = 85, 79
k, n = ctypes.windll.kernel32, ctypes.windll.ntdll
k.OpenProcess.restype = ctypes.c_void_p
def temp(): return float(subprocess.run(['nvidia-smi', '--query-gpu=temperature.gpu', '--format=csv,noheader'], capture_output=True, text=True).stdout.strip())
def mine():
    r = subprocess.run(['powershell', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \"Name='blender.exe'\" | Where-Object { $_.CommandLine -match 'rough.py' } | ForEach-Object { $_.ProcessId }"], capture_output=True, text=True).stdout.split()
    return [int(x) for x in r]
def do(pids, f):
    for p in pids:
        h = k.OpenProcess(0x0800, False, p)
        if h: f(ctypes.c_void_p(h)); k.CloseHandle(ctypes.c_void_p(h))
gone = 0
while gone < 60:
    try: t = temp()
    except ValueError: t = 0
    if t >= HOT:
        p = mine(); t0 = time.time()
        if p:
            do(p, n.NtSuspendProcess)
            try:
                while time.time()-t0 < 90:
                    time.sleep(2)
                    if temp() <= OK: break
            finally: do(p, n.NtResumeProcess)
            print(time.strftime('%H:%M:%S'), 'paused', p, '%.0f s from %.0f' % (time.time()-t0, t), flush=True)
    elif t < 65: gone = gone+1 if not mine() else 0
    else: gone = 0
    time.sleep(5)
