# EXP003 — métricas

Mensagens: 60 (uma por amostra das variantes clean, mp3_short, mp3_long, non_mp3).

| Verificação | Resultado |
|---|---:|
| Anexo extraído (parser email) com SHA-256 igual ao original | 60 / 60 |
| Anexo extraído (awk + base64 -d) com SHA-256 igual ao original | 60 / 60 |
| Análise estrutural do extraído igual à do original | 60 / 60 |
| Tamanho médio da mensagem / tamanho do anexo | 1.351 |

### Busca de assinatura na mensagem EML bruta (sem decodificar o MIME)

No base64, os bytes `ID3` viram `SUQz`, `lEMw` ou `JRDM`, conforme o alinhamento. Encontrar o texto
`ID3` na mensagem bruta é coincidência do alfabeto base64, como mostram as mensagens sem MP3.

| Grupo | `ID3` na mensagem bruta | `entropia.py` aponta MP3 |
|---|---:|---:|
| com MP3 (mp3_short, mp3_long) | 27 / 30 | 27 / 30 |
| sem MP3 (clean, non_mp3) | 16 / 30 | 16 / 30 |

Tipos MIME atribuídos: application/pdf, image/jpeg, image/png.
Codificação: base64.
