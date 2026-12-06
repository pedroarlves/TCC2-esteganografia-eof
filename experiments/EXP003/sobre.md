# EXP003: anexos de e-mail (MIME) em mensagens EML locais

> **Numeração:** em 19/11/2026 os experimentos foram renumerados para coincidir com o artigo. Este experimento foi executado como **EXP005**; o `log.txt` e os registros do diário de 21/10 mostram o número antigo.

**Data:** 21/10/2026
**Pergunta:** o empacotamento e o desempacotamento MIME preservam os bytes do anexo, incluindo o MP3 depois do fim lógico? E dá para detectar o MP3 olhando a mensagem sem decodificá-la?
**Execução:** `python3 experiments/EXP003/executa.py`
**Arquivos:** `executa.py`, `resultados.csv`, `metricas.md`, `log.txt`, `extraidos/python/` e `extraidos/base64/` (anexos extraídos, `chmod 444`).

## Amostras
- 60 mensagens em `corpus/eml/`, uma por amostra das variantes clean, mp3_short, mp3_long e non_mp3. Geradas com `tools/custom/gera_eml_corpus.sh`, que chama `tools/custom/gera_eml.py`.
- Cada mensagem tem um corpo de texto e **um anexo em base64**, com o tipo MIME deduzido pela extensão (`image/jpeg`, `image/png`, `application/pdf`).
- Remetente e destinatário usam o domínio reservado `.invalid`. **Nenhuma mensagem foi enviada**: os arquivos .eml foram só gravados em disco.
- As mensagens estão registradas em `manifests/` (variante `eml`), com uma ficha em `corpus/eml/sobre/`.

## Procedimento
1. Extração com o parser `email` da biblioteca padrão do Python (`tools/custom/extrai_eml.py`).
2. Extração independente: `awk` seleciona as linhas base64 da parte anexada e `base64 -d` (coreutils) decodifica.
3. SHA-256 dos dois extraídos comparado com o do arquivo original (`manifests/hashes.csv`).
4. Análise estrutural do extraído comparada com a do original: excedente, MP3 e SHA-256 do MP3.
5. Busca de assinatura na mensagem bruta, sem decodificar: presença de `ID3` e `entropia.py`.

## Resultados
| Verificação | Resultado |
|---|---:|
| Extraído (parser email) com SHA-256 igual ao original | **60 / 60** |
| Extraído (awk + base64 -d) com SHA-256 igual ao original | **60 / 60** |
| Análise estrutural do extraído igual à do original | **60 / 60** |
| Tamanho médio da mensagem / tamanho do anexo | 1,351 |

| Busca de `ID3` na mensagem bruta | Encontrou | `entropia.py` aponta MP3 |
|---|---:|---:|
| Mensagens com MP3 | 27 / 30 | 27 / 30 |
| Mensagens sem MP3 (clean, non_mp3) | **16 / 30** | **16 / 30** |

## Análise
- **O transporte MIME preserva os bytes.** O anexo extraído é idêntico ao original nos 60 casos, pelos dois métodos, e o MP3 depois do fim lógico continua lá, recuperável com o mesmo SHA-256. Por isso a análise pode ser feita no anexo extraído, preservando a mensagem EML original como evidência.
- **Buscar assinatura na mensagem bruta não funciona.** Em base64, os bytes `ID3` viram `SUQz`, `lEMw` ou `JRDM`, conforme o alinhamento. As letras "ID3" encontradas no texto da mensagem aparecem por acaso no alfabeto base64: aconteceu em 16 de 30 mensagens **sem** MP3. A taxa de acerto (27/30) é só reflexo do tamanho, porque mensagens maiores têm mais chance de conter a sequência.
- A codificação base64 aumenta o tamanho em cerca de 35%. Isso é esperado: 4 caracteres para cada 3 bytes, mais as quebras de linha.

## Limitações
- Só um gerador de mensagens (Python `email`) e uma codificação (base64). Não foram testados clientes de e-mail reais nem servidores que reescrevem anexos. A proposta prevê tratá-los separadamente.
- Uma mensagem por anexo. Não foram testadas mensagens com vários anexos nem anexos aninhados (`message/rfc822`).

## Softwares
Python 3.14 (`email`, `mimetypes`), GNU coreutils 9.10 (`base64`, `sha256sum`), GNU awk, `analyzer/src/analisador.py` (versão 2), `entropia.py` (professor).

## Referências
- RFC 2045 (MIME, Parte 1: base64, `Content-Transfer-Encoding`).
- RFC 2046 (MIME, Parte 2: `multipart/mixed`).
- RFC 2183 (`Content-Disposition: attachment`).
- RFC 5322 (formato da mensagem).
- RFC 2606 / RFC 6761 (domínio reservado `.invalid`).
- RFC 4648 (base64).
