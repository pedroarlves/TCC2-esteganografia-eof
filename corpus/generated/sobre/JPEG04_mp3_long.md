# JPEG04_mp3_long

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_long/JPEG04_mp3_long.jpg` |
| Variante | mp3_long |
| Portador | JPEG04 (`corpus/original/jpeg/JPEG04.jpg`, 120474 bytes, SHA-256 `e1c5917ed36ff1416f7a244d4f5a678cfafe3f12b82c7f2e10c5fa8165cd75d5`) |
| Payload | `corpus/audio/MP3_LONG.mp3` (481114 bytes, SHA-256 `ba7250c660f68e5f0ec4bb0c920180b7ec434e2050523e8a1aaafa7b0fbdd670`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG04.jpg corpus/audio/MP3_LONG.mp3 corpus/generated/mp3_long/JPEG04_mp3_long.jpg` |
| Tamanho final | 601588 bytes |
| SHA-256 final | `3092d0a3bee9a213e903b8adba98d2ec5f58074f27471fae8b27a2f01bb5c153` |
| Fim lógico do portador | 120474 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 120474 |
| Excedente total esperado | 481114 bytes |
| Condição esperada | mp3_anexado |
| Verificação | anexo extraido a partir do offset 120474 identico a MP3_LONG.mp3 (SHA-256) |
| Data | 2026-10-21 |
