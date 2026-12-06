# Diário de Laboratório — 27/11/2026

## O que foi feito

A maior parte do período foi dedicada à preparação da apresentação para a banca, que não faz parte deste repositório. Durante a conferência dos números do artigo, foram registrados os itens abaixo.

### Divergência encontrada (tempo do EXP004)
- O artigo diz "0,2 ms por PNG ou PDF". O registro `experiments/EXP004/sobre.md` mostra mediana de 0,0003 s (**0,3 ms**) no PNG e 0,0002 s (0,2 ms) no PDF. O JPEG (0,9 ms), o máximo (cerca de 3 ms) e o binwalk (0,5 a 1 s) estão corretos.
- Artigo não alterado (versão do 4º Ponto de Controle já entregue).

### Conferência do deslocamento do PNG03
- O artigo cita o deslocamento 141 e o `sobre.md` do EXP002 cita 149. Conferido no arquivo:
  - a palavra "IEND" dentro do `tEXt` começa no byte **141**;
  - o método ingênuo corta em **149** (141 + 4 bytes do tipo + 4 do CRC).
- Os dois valores estão corretos. Nenhuma alteração.

## Softwares utilizados
| Software | Versão | Uso |
|---|---|---|
| ffprobe (FFmpeg) | 9.0.2 | Conferência das propriedades dos MP3 (44,1 kHz, mono, 128 kbps) |
| Python | 3.14 | Conferência do deslocamento do PNG03 |

## Referências
- W3C PNG (3ª edição): estrutura dos *chunks* (comprimento, tipo, dados e CRC).

## Próximos passos
- Banca em 04/12/2026, às 21:00.
- Se houver versão final do artigo depois da banca: corrigir a mediana do PNG para 0,3 ms.
