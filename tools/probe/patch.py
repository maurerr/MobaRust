
p='crates/mobarust-ssh/tests/local_sshd.rs'
s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub(r'LogLevel ERROR\n{extra}',r'LogLevel DEBUG2\n{extra}')
sub('                sizes.push(bytes','                eprintln!("SIZE compression={compression} {} output {}", bytes.load(std::sync::atomic::Ordering::Relaxed), output.len());\n                sizes.push(bytes')
sub('                counted.fetch_add(length','                eprintln!("READ {length} {:02x?}", &buffer[..length.min(24)]);\n                counted.fetch_add(length')
open(p,'w',encoding='utf-8').write(s)
