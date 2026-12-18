"""Create a portable, self-contained HTML preview of the generated site."""
from pathlib import Path
import re,base64,mimetypes,sys
root=Path(__file__).resolve().parent
s=(root/'index.html').read_text()
s=s.replace('<link rel="stylesheet" href="styles.css">','<style>'+ (root/'styles.css').read_text()+'</style>')
s=s.replace('<script src="filters.js" defer></script>','')
s=s.replace('</body>','<script>'+ (root/'filters.js').read_text()+'</script>\n</body>')
s=s.replace("img-src 'self'; script-src 'self';","img-src 'self' data:; script-src 'unsafe-inline';")
def embed(m):
 path=root/m.group(1);mime=mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
 return '="'+ 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()+'"'
s=re.sub(r'="(assets/[^"]+)"',embed,s)
dest=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Hybrid-Jobs-in-Chennai-preview.html'
dest.write_text(s)
