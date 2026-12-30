import os,pty,select,signal,sys,threading,time,fcntl
def run(nonblocking):
    master,slave=os.openpty()
    pid=os.fork()
    if pid==0:
        os.close(master); os.setsid()
        import termios,fcntl as f
        f.ioctl(slave,termios.TIOCSCTTY,0)
        for n in (0,1,2): os.dup2(slave,n)
        os.close(slave)
        os.execvp("sh",["sh","-c","stty raw -echo; printf READY; exec sleep 60"])
    os.close(slave)
    got=b""
    while b"READY" not in got: got+=os.read(master,100)
    if nonblocking: fcntl.fcntl(master,fcntl.F_SETFL,fcntl.fcntl(master,fcntl.F_GETFL)|os.O_NONBLOCK)
    result=[]
    def write():
        data=b"x"*65536; sent=0
        try:
            while sent<len(data):
                try: sent+=os.write(master,data[sent:])
                except BlockingIOError:
                    p=select.poll(); p.register(master,select.POLLOUT)
                    ev=p.poll()[0][1]
                    if ev&(select.POLLHUP|select.POLLERR): raise OSError(5,"hang-up seen by poll, sent %d"%sent)
            result.append("wrote %d"%sent)
        except OSError as e: result.append(repr(e))
    t=threading.Thread(target=write,daemon=True); t.start()
    time.sleep(.5); print("  blocked while the child lives:",t.is_alive())
    os.kill(pid,signal.SIGHUP); os.waitpid(pid,0); start=time.time()
    t.join(8); print("  %.2f s after the child was reaped: blocked=%s result=%s"%(time.time()-start,t.is_alive(),result))
print(os.uname().release)
print("blocking write, as in 0.3.1:"); run(False)
print("O_NONBLOCK and poll:"); run(True)
sys.stdout.flush(); os._exit(0)
