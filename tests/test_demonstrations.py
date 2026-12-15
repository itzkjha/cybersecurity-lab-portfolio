"""New synthetic demonstrations, not historical coursework reproductions."""
import base64, hashlib, hmac, http.server, json, socket, struct, tempfile, threading, unittest
from pathlib import Path
class Demonstrations(unittest.TestCase):
 def test_local_service_metadata_is_not_vulnerability_confirmation(self):
  class Handler(http.server.BaseHTTPRequestHandler):
   def do_GET(self):
    self.send_response(200);self.end_headers();self.wfile.write(b'Synthetic local service')
   def log_message(self,*args):pass
  server=http.server.HTTPServer(('127.0.0.1',0),Handler);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
  try:
   with socket.create_connection(server.server_address,timeout=2) as conn:
    conn.sendall(b'GET / HTTP/1.0\r\nHost: localhost\r\n\r\n');response=conn.recv(4096)
   self.assertIn(b'200',response);self.assertNotIn(b'confirmed-vulnerable',response)
  finally:server.shutdown();server.server_close();thread.join()
 def test_password_kdf_salt_and_verification(self):
  synthetic=b'synthetic fixture only';a=hashlib.pbkdf2_hmac('sha256',synthetic,b'fixture-salt-A',10000);b=hashlib.pbkdf2_hmac('sha256',synthetic,b'fixture-salt-B',10000)
  self.assertFalse(hmac.compare_digest(a,b));self.assertTrue(hmac.compare_digest(a,hashlib.pbkdf2_hmac('sha256',synthetic,b'fixture-salt-A',10000)))
  # Iterations are a short test fixture, not a recommended production work factor.
 def test_steganography_synthetic_bitmap_roundtrip(self):
  payload=b'Original harmless note';message=struct.pack('>H',len(payload))+payload;pixels=bytearray([128]*32*32*3)
  bits=[(x>>shift)&1 for x in message for shift in range(7,-1,-1)]
  for i,bit in enumerate(bits):pixels[i]=(pixels[i]&254)|bit
  recovered=bytes(sum((pixels[i*8+j]&1)<<(7-j)for j in range(8))for i in range(len(message)))
  self.assertEqual(recovered[2:],payload)
  header=b'BM'+struct.pack('<IHHI',54+len(pixels),0,0,54)+struct.pack('<IIIHHIIIIII',40,32,32,1,24,0,len(pixels),2835,2835,0,0)
  self.assertEqual(len(header),54);self.assertNotEqual(pixels,bytearray([128]*len(pixels)))
  # This demonstrates concealment, not encryption or undetectability.
 def test_advisory_applicability_requires_more_than_port(self):
  metadata={'service':'ssh','product':'unknown','version':None,'platform':None,'confirmed_vulnerabilities':[]}
  self.assertEqual(metadata['confirmed_vulnerabilities'],[]);self.assertIsNone(metadata['version'])
  windows_advisory={'cve':'CVE-2024-3566','required_platform':'Windows'}
  self.assertNotEqual(metadata['platform'],windows_advisory['required_platform'])
 def test_ctf_reasoning_uses_new_fixture(self):
  raw=b'An original learning example';encoded=base64.b64encode(raw);self.assertEqual(base64.b64decode(encoded,validate=True),raw)
  with self.assertRaises(Exception):base64.b64decode(b'not valid!',validate=True)
 def test_metadata_json_roundtrip_and_no_inferred_vulnerabilities(self):
  value={'label':'synthetic-service','ports':[443],'version_verified':False,'confirmed_vulnerabilities':[]};self.assertEqual(json.loads(json.dumps(value)),value)
if __name__=='__main__':unittest.main(verbosity=2)
