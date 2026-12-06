# Métricas — analisador_v1

Variantes: clean, mp3_intercalado_short, mp3_intercalado_long, non_mp3_intercalado. Portadores: JPEG01, PDF01, PDF02, PDF03, PDF04, PDF05.
Analisador estrutural: versão 1 (`experiments/EXP002/analisador_v1.py`).
Amostras: 24 (18 com anexo: 12 MP3 + 6 não-MP3; 6 sem anexo).

### 1. Detecção de dado oculto (positivo = condição mp3_anexado ou excedente_nao_mp3)

| Método | VP | FP | FN | VN | Precisão | Revocação (sensibilidade) | Taxa de FP | Acurácia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| entropia | 18 | 6 | 0 | 0 | 75.0% | 100.0% | 100.0% | 75.0% |
| ingenuo | 18 | 2 | 0 | 4 | 90.0% | 100.0% | 33.3% | 91.7% |
| estrutural | 0 | 0 | 18 | 6 | n/a | 0.0% | 0.0% | 25.0% |

### 2. Identificação de MP3 (positivo = condição mp3_anexado)

| Método | VP | FP | FN | VN | Precisão | Revocação (sensibilidade) | Taxa de FP | Acurácia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| file | 0 | 0 | 12 | 12 | n/a | 0.0% | 0.0% | 50.0% |
| entropia | 12 | 0 | 0 | 12 | 100.0% | 100.0% | 0.0% | 100.0% |
| binwalk | 12 | 0 | 0 | 12 | 100.0% | 100.0% | 0.0% | 100.0% |
| ingenuo | 12 | 0 | 0 | 12 | 100.0% | 100.0% | 0.0% | 100.0% |
| estrutural | 0 | 0 | 12 | 12 | n/a | 0.0% | 0.0% | 50.0% |

### 3. Recuperação íntegra do MP3 (SHA-256 igual à referência)

| Método | Íntegros / amostras MP3 | Taxa |
|---|---:|---:|
| binwalk | 0 / 12 | 0.0% |
| ingenuo | 0 / 12 | 0.0% |
| estrutural | 0 / 12 | 0.0% |

### 4. Por formato e variante (MP3 identificados; para os que recuperam: identificados / íntegros)

| Formato | Variante | n | file | entropia | binwalk | ingenuo | estrutural |
|---|---|---:|---|---|---|---|---|
| JPEG | clean | 1 | 0 | 0 | 0 | 0 | 0 |
| JPEG | mp3_intercalado_short | 1 | 0 | 1 | 1 / 0 | 1 / 0 | 0 / 0 |
| JPEG | mp3_intercalado_long | 1 | 0 | 1 | 1 / 0 | 1 / 0 | 0 / 0 |
| JPEG | non_mp3_intercalado | 1 | 0 | 0 | 0 | 0 | 0 |
| PDF | clean | 5 | 0 | 0 | 0 | 0 | 0 |
| PDF | mp3_intercalado_short | 5 | 0 | 5 | 5 / 0 | 5 / 0 | 0 / 0 |
| PDF | mp3_intercalado_long | 5 | 0 | 5 | 5 / 0 | 5 / 0 | 0 / 0 |
| PDF | non_mp3_intercalado | 5 | 0 | 0 | 0 | 0 | 0 |

### 5. Casos em que os métodos divergem do esperado

- **JPEG01_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **PDF01_clean**: entropia (dado oculto=True)
- **PDF02_clean**: entropia (dado oculto=True)
- **PDF03_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **PDF04_clean**: entropia (dado oculto=True)
- **PDF05_clean**: entropia (dado oculto=True)
- **JPEG01_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF01_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF02_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF03_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF04_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF05_mp3_intercalado_short**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **JPEG01_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF01_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF02_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF03_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF04_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **PDF05_mp3_intercalado_long**: file (mp3=False); binwalk (recuperação não íntegra); ingenuo (recuperação não íntegra); estrutural (mp3=False); estrutural (dado oculto=False); estrutural (recuperação não íntegra)
- **JPEG01_non_mp3_intercalado**: estrutural (dado oculto=False)
- **PDF01_non_mp3_intercalado**: estrutural (dado oculto=False)
- **PDF02_non_mp3_intercalado**: estrutural (dado oculto=False)
- **PDF03_non_mp3_intercalado**: estrutural (dado oculto=False)
- **PDF04_non_mp3_intercalado**: estrutural (dado oculto=False)
- **PDF05_non_mp3_intercalado**: estrutural (dado oculto=False)
