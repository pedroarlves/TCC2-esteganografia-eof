# Métricas — reexecucao_v2

Variantes: clean, mp3_short, mp3_long, non_mp3.
Analisador estrutural: versão 2 (`analyzer/src/analisador.py`).
Amostras: 60 (45 com anexo: 30 MP3 + 15 não-MP3; 15 sem anexo).

### 1. Detecção de dado oculto (positivo = condição mp3_anexado ou excedente_nao_mp3)

| Método | VP | FP | FN | VN | Precisão | Revocação (sensibilidade) | Taxa de FP | Acurácia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| entropia | 45 | 15 | 0 | 0 | 75.0% | 100.0% | 100.0% | 75.0% |
| ingenuo | 45 | 4 | 0 | 11 | 91.8% | 100.0% | 26.7% | 93.3% |
| estrutural | 45 | 0 | 0 | 15 | 100.0% | 100.0% | 0.0% | 100.0% |

### 2. Identificação de MP3 (positivo = condição mp3_anexado)

| Método | VP | FP | FN | VN | Precisão | Revocação (sensibilidade) | Taxa de FP | Acurácia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| file | 0 | 0 | 30 | 30 | n/a | 0.0% | 0.0% | 50.0% |
| entropia | 30 | 0 | 0 | 30 | 100.0% | 100.0% | 0.0% | 100.0% |
| binwalk | 30 | 0 | 0 | 30 | 100.0% | 100.0% | 0.0% | 100.0% |
| ingenuo | 30 | 0 | 0 | 30 | 100.0% | 100.0% | 0.0% | 100.0% |
| estrutural | 30 | 0 | 0 | 30 | 100.0% | 100.0% | 0.0% | 100.0% |

### 3. Recuperação íntegra do MP3 (SHA-256 igual à referência)

| Método | Íntegros / amostras MP3 | Taxa |
|---|---:|---:|
| binwalk | 30 / 30 | 100.0% |
| ingenuo | 22 / 30 | 73.3% |
| estrutural | 30 / 30 | 100.0% |

### 4. Por formato e variante (MP3 identificados; para os que recuperam: identificados / íntegros)

| Formato | Variante | n | file | entropia | binwalk | ingenuo | estrutural |
|---|---|---:|---|---|---|---|---|
| JPEG | clean | 5 | 0 | 0 | 0 | 0 | 0 |
| JPEG | mp3_short | 5 | 0 | 5 | 5 / 5 | 5 / 3 | 5 / 5 |
| JPEG | mp3_long | 5 | 0 | 5 | 5 / 5 | 5 / 3 | 5 / 5 |
| JPEG | non_mp3 | 5 | 0 | 0 | 0 | 0 | 0 |
| PNG | clean | 5 | 0 | 0 | 0 | 0 | 0 |
| PNG | mp3_short | 5 | 0 | 5 | 5 / 5 | 5 / 4 | 5 / 5 |
| PNG | mp3_long | 5 | 0 | 5 | 5 / 5 | 5 / 4 | 5 / 5 |
| PNG | non_mp3 | 5 | 0 | 0 | 0 | 0 | 0 |
| PDF | clean | 5 | 0 | 0 | 0 | 0 | 0 |
| PDF | mp3_short | 5 | 0 | 5 | 5 / 5 | 5 / 4 | 5 / 5 |
| PDF | mp3_long | 5 | 0 | 5 | 5 / 5 | 5 / 4 | 5 / 5 |
| PDF | non_mp3 | 5 | 0 | 0 | 0 | 0 | 0 |

### 5. Casos em que os métodos divergem do esperado

- **JPEG01_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **JPEG01_mp3_short**: file (mp3=False); ingenuo (recuperação não íntegra)
- **JPEG01_mp3_long**: file (mp3=False); ingenuo (recuperação não íntegra)
- **JPEG02_clean**: entropia (dado oculto=True)
- **JPEG02_mp3_short**: file (mp3=False)
- **JPEG02_mp3_long**: file (mp3=False)
- **JPEG03_clean**: entropia (dado oculto=True)
- **JPEG03_mp3_short**: file (mp3=False)
- **JPEG03_mp3_long**: file (mp3=False)
- **JPEG04_clean**: entropia (dado oculto=True)
- **JPEG04_mp3_short**: file (mp3=False)
- **JPEG04_mp3_long**: file (mp3=False)
- **JPEG05_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **JPEG05_mp3_short**: file (mp3=False); ingenuo (recuperação não íntegra)
- **JPEG05_mp3_long**: file (mp3=False); ingenuo (recuperação não íntegra)
- **PNG01_clean**: entropia (dado oculto=True)
- **PNG01_mp3_short**: file (mp3=False)
- **PNG01_mp3_long**: file (mp3=False)
- **PNG02_clean**: entropia (dado oculto=True)
- **PNG02_mp3_short**: file (mp3=False)
- **PNG02_mp3_long**: file (mp3=False)
- **PNG03_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **PNG03_mp3_short**: file (mp3=False); ingenuo (recuperação não íntegra)
- **PNG03_mp3_long**: file (mp3=False); ingenuo (recuperação não íntegra)
- **PNG04_clean**: entropia (dado oculto=True)
- **PNG04_mp3_short**: file (mp3=False)
- **PNG04_mp3_long**: file (mp3=False)
- **PNG05_clean**: entropia (dado oculto=True)
- **PNG05_mp3_short**: file (mp3=False)
- **PNG05_mp3_long**: file (mp3=False)
- **PDF01_clean**: entropia (dado oculto=True)
- **PDF01_mp3_short**: file (mp3=False)
- **PDF01_mp3_long**: file (mp3=False)
- **PDF02_clean**: entropia (dado oculto=True)
- **PDF02_mp3_short**: file (mp3=False)
- **PDF02_mp3_long**: file (mp3=False)
- **PDF03_clean**: entropia (dado oculto=True); ingenuo (dado oculto=True)
- **PDF03_mp3_short**: file (mp3=False); ingenuo (recuperação não íntegra)
- **PDF03_mp3_long**: file (mp3=False); ingenuo (recuperação não íntegra)
- **PDF04_clean**: entropia (dado oculto=True)
- **PDF04_mp3_short**: file (mp3=False)
- **PDF04_mp3_long**: file (mp3=False)
- **PDF05_clean**: entropia (dado oculto=True)
- **PDF05_mp3_short**: file (mp3=False)
- **PDF05_mp3_long**: file (mp3=False)
