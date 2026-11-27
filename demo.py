import re
import subprocess
from pathlib import Path
from PIL import Image

# Usa o c2patool instalado ou o executável na pasta.
local = next((p for p in map(Path, ['c2patool', 'c2patool.exe']) if p.is_file()), None)
tool = str(local.resolve()) if local else 'c2patool'

# Prepara uma cópia sem credenciais anteriores.
imagem = Image.open('original.png').convert('RGB')
imagem.info.clear()
imagem.save('base.png')

# Assina com certificado de teste e manifesto separado.
subprocess.run([tool, 'base.png', '-s', '-m', 'manifest.json', '-f', '-o', 'assinada.png'],
               check=True, stdout=subprocess.DEVNULL)

# Valida as duas imagens contra o mesmo manifesto.
def validar(arquivo):
    print('\nValidando:', arquivo, flush=True)
    resultado = subprocess.run([tool, arquivo, '--external-manifest', 'assinada.c2pa'],
                               capture_output=True, text=True, encoding='utf-8')
    codigos = re.findall(r'"code"\s*:\s*"([^"]+)"', resultado.stdout)
    relevantes = [c for c in codigos if 'Hash.' in c or c.startswith(('claimSignature.', 'signingCredential.'))]
    print('\n'.join(dict.fromkeys(relevantes)) or resultado.stdout or resultado.stderr or 'Sem resultado de validação')

validar('assinada.png')

# Altera um pixel sem assinar novamente.
imagem = Image.open('assinada.png').convert('RGB')
r, g, b = imagem.getpixel((0, 0))
imagem.putpixel((0, 0), (r ^ 1, g, b))
imagem.save('alterada.png')

validar('alterada.png')
