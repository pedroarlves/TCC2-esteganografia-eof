# JPEG04_mp3_short

| Campo | Valor |
|---|---|
| Arquivo | `corpus/generated/mp3_short/JPEG04_mp3_short.jpg` |
| Variante | mp3_short |
| Portador | JPEG04 (`corpus/original/jpeg/JPEG04.jpg`, 120474 bytes, SHA-256 `e1c5917ed36ff1416f7a244d4f5a678cfafe3f12b82c7f2e10c5fa8165cd75d5`) |
| Payload | `corpus/audio/MP3_SHORT.mp3` (81127 bytes, SHA-256 `3ac3266f07d83f38bab243cefe6fde44dc17cc737351bb4209bbec99b24ec23f`) |
| Comando | `tools/custom/anexa corpus/original/jpeg/JPEG04.jpg corpus/audio/MP3_SHORT.mp3 corpus/generated/mp3_short/JPEG04_mp3_short.jpg` |
| Tamanho final | 201601 bytes |
| SHA-256 final | `95d4c8567c79a530932567da32ed78a215bab0136418ddb6d941bb50dd6f7c08` |
| Fim lógico do portador | 120474 |
| Excedente legítimo do portador | 0 bytes |
| Início do anexo | offset 120474 |
| Excedente total esperado | 81127 bytes |
| Condição esperada | mp3_anexado |
| Verificação | anexo extraido a partir do offset 120474 identico a MP3_SHORT.mp3 (SHA-256) |
| Data | 2026-10-21 |
