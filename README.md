# Demo C2PA

1. Baixe o [c2patool](https://github.com/contentauth/c2patool/releases/latest) e coloque o executável nesta pasta.
2. Instale Pillow: `python -m pip install Pillow`.
3. Coloque a imagem gerada por IA na pasta como `original.png`.
4. Execute `python demo.py`.

Resultado esperado: `assertion.dataHash.match` (ou `assertion.boxesHash.match`) na imagem assinada e `assertion.dataHash.mismatch` (ou `assertion.boxesHash.mismatch`) após alterar um pixel. O aviso `signingCredential.untrusted` pode aparecer por causa do certificado de teste.

O script mantém o manifesto separado para validar ambas as imagens. A imagem original é preservada; os arquivos de saída são sobrescritos a cada execução. Não confunda ausência dos códigos esperados com validação bem-sucedida.

Fonte: https://github.com/contentauth/c2patool/blob/main/docs/usage.md
