import ctypes, multiprocessing as mp, os, subprocess
from pathlib import Path
def child(pipe, label):
    buf = ctypes.create_string_buffer(label)
    pipe.send((os.getpid(), ctypes.addressof(buf), len(label)))
    pipe.recv()
def main():
    for path in ['/proc/iomem','/proc/meminfo']:
        print('$ head -n 4',path)
        print('\n'.join(Path(path).read_text().splitlines()[:4]))
    print('$ pgrep -x bash (first three)', flush=True)
    print(subprocess.run(['pgrep','-x','bash'],capture_output=True,text=True).stdout.splitlines()[:3])
    for label in [b'LAB_BUFFER_ONE', b'LAB_BUFFER_TWO']:
        parent, remote = mp.Pipe()
        proc = mp.Process(target=child,args=(remote,label))
        proc.start()
        try:
            pid, address, count = parent.recv()
            print(f'$ /proc/{pid}/maps — mapping containing the test buffer')
            for line in Path(f'/proc/{pid}/maps').read_text().splitlines():
                lo, hi = [int(x,16) for x in line.split()[0].split('-')]
                if lo <= address < hi:
                    print(line); break
            with open(f'/proc/{pid}/mem','rb',buffering=0) as mem:
                mem.seek(address); data = mem.read(count)
            print(f'$ read {count} bytes from /proc/{pid}/mem at {address:#x}:', data)
            assert data == label
        finally:
            parent.send(True); proc.join()
if __name__ == '__main__': main()
