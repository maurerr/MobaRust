import os,pty,sys,time,select,termios,fcntl,struct
root=sys.argv[1]; shell=sys.argv[2]; env=dict(PATH="/usr/bin:/bin",HOME=root+"/home",TERM="xterm-256color",ZDOTDIR=root+"/home")
if len(sys.argv)>3: env["LC_ALL"]=sys.argv[3]
name=root+"/sustained café 🦀.txt"
open(name,"wb").write(("MobaRust café 🦀 line\n"*5000).encode())
pid,fd=pty.fork()
if pid==0:
    os.execve(shell,["-"+os.path.basename(shell)],env)
cmd="stty -echo -onlcr; printf '\\nMOBARUST_STREAM_BEGIN\\n'; cat '%s'; printf '\\nMOBARUST_STREAM_END\\n'; exit\n"%name
os.write(fd,cmd.encode())
out=b"";start=time.time();ended=False
while time.time()-start<6:
    r,_,_=select.select([fd],[],[],0.3)
    if r:
        try: d=os.read(fd,65536)
        except OSError: ended=True;break
        if not d: ended=True;break
        out+=d
print("ended" if ended else "HUNG after 6 s",len(out),"bytes; tail:",out[-220:] if len(out)<4000 else out[-60:])
if not ended: os.kill(pid,9)
