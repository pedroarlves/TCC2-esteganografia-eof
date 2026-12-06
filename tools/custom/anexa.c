/*
 * anexa.c - versao corrigida de tools/professor/geraEsteganografiaHospdeiroImagemEscondidoAudio.c
 *
 * Mantem o metodo original: o arquivo escondido e anexado ao fim fisico do hospedeiro.
 * Correcoes em relacao ao original:
 *   - laco de leitura controlado pelo retorno de fread (o original usava while(!feof)
 *     e gravava o ultimo byte duas vezes);
 *   - nomes de arquivo por argumento;
 *   - o hospedeiro nao e alterado: o resultado e gravado em um novo arquivo;
 *   - main com tipo de retorno int e verificacao de erros de leitura/escrita.
 *
 * Uso: ./anexa hospedeiro escondido saida
 */
#include <stdio.h>
#include <stdlib.h>

#define TAM_BLOCO 4096

typedef unsigned char byte;

/* Copia todo o conteudo de origem para destino. Retorna 0 em caso de sucesso. */
static int copia(FILE *origem, FILE *destino)
{
    byte bloco[TAM_BLOCO];
    size_t lidos;

    while ((lidos = fread(bloco, sizeof(byte), TAM_BLOCO, origem)) > 0)
    {
        if (fwrite(bloco, sizeof(byte), lidos, destino) != lidos)
            return 1;
    }
    return ferror(origem) ? 1 : 0;
}

int main(int argc, char *argv[])
{
    FILE *hospedeiro, *escondido, *saida;
    int erro;

    if (argc != 4)
    {
        fprintf(stderr, "Uso: %s hospedeiro escondido saida\n", argv[0]);
        return 2;
    }

    hospedeiro = fopen(argv[1], "rb");
    escondido = fopen(argv[2], "rb");
    /* "x": nao sobrescreve um arquivo existente */
    saida = (hospedeiro && escondido) ? fopen(argv[3], "wbx") : NULL;

    if (hospedeiro == NULL || escondido == NULL || saida == NULL)
    {
        fprintf(stderr, "\nEsteganografia nao pode ser realizada!\n\n");
        if (hospedeiro) fclose(hospedeiro);
        if (escondido) fclose(escondido);
        return 1;
    }

    erro = copia(hospedeiro, saida) || copia(escondido, saida);

    fclose(hospedeiro);
    fclose(escondido);
    if (fclose(saida) != 0)
        erro = 1;

    if (erro)
    {
        fprintf(stderr, "\nErro de leitura/escrita: %s incompleto\n\n", argv[3]);
        return 1;
    }

    printf("Esteganografia realizada com sucesso...\n\n");
    return 0;
}
