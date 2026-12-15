"""Disposable local signature/tamper demonstration. Requires OpenSSH ssh-keygen -Y."""
from pathlib import Path
import subprocess
import tempfile

def run(*args, **kwargs):
    return subprocess.run(args, text=True, capture_output=True, timeout=15, **kwargs)

def main():
    with tempfile.TemporaryDirectory(prefix='synthetic-signing-') as directory:
        root=Path(directory);key=root/'key';message=root/'message.txt';allowed=root/'allowed_signers'
        run('ssh-keygen','-q','-t','ed25519','-N','','-C','synthetic-demo','-f',str(key),check=True)
        message.write_text('Original synthetic message\n')
        allowed.write_text('synthetic-owner '+key.with_suffix('.pub').read_text())
        run('ssh-keygen','-Y','sign','-f',str(key),'-n','portfolio-demo',str(message),check=True)
        signature=str(message)+'.sig'
        base=('ssh-keygen','-Y','verify','-f',str(allowed),'-I','synthetic-owner','-n','portfolio-demo','-s',signature)
        original=run(*base,input=message.read_text());modified=run(*base,input='Modified synthetic message\n')
        if original.returncode!=0 or modified.returncode==0:
            raise RuntimeError('Signature/tamper expectation failed')
        print('PASS: original message signature accepted (exit 0)')
        print('PASS: modified message signature rejected (exit '+str(modified.returncode)+')')
        print('Disposable credentials removed when this demonstration exits.')

if __name__=='__main__':
    main()
