# Diário de Laboratório — 17/10/2026

## Atividades realizadas

- Estrutura inicial do projeto TCC2 criada e organizada no Kali Linux.
- Diretórios definidos para `corpus`, `manifests`, `tools`, `analyzer`, `experiments`, `results`, `docs` e `paper`.
- Códigos fornecidos pelo professor identificados:
  - `geraEsteganografiaHospdeiroImagemEscondidoAudio.c`
  - `entropia.py`
- Definida a estrutura do corpus experimental:
  - 5 arquivos JPEG;
  - 5 arquivos PNG;
  - 5 arquivos PDF;
  - 1 MP3 curto;
  - 1 MP3 longo;
  - variantes limpas, com MP3 curto, com MP3 longo e com excedente não-MP3.
- Definido o uso de SHA-256 para registro e comparação da integridade das amostras.
- `ffmpeg` foi verificado no Kali (versão 9.0.2-1).
- Foi realizada uma tentativa de criação do `MP3_SHORT.mp3` com `ffmpeg`, porém a execução falhou porque o comando foi executado fora do diretório `~/Documentos/TCC2`. Nenhum MP3 foi criado nessa tentativa.
- Ainda não foram registrados hashes de amostras, pois os arquivos de referência ainda não foram gerados.

## Próximo passo

Executar a geração dos dois arquivos MP3 de referência dentro de `~/Documentos/TCC2`, validar os arquivos e registrar seus SHA-256.
