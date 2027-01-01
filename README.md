## Fontes de Dados
- **ANP (Série Histórica de Preços de Combustíveis):** Arquivos semestrais do período `2023.2` a `2026.1`, filtrados para o estado do Ceará (`CE`).
  - Formato: CSV separado por `;`, decimal `,`, data `DD/MM/YYYY`.
- **Banco Central do Brasil (API SGS):** Série `1` (Dólar PTAX - venda diário) para cruzamento com a variação dos combustíveis.

## Etapa 2: Ingestão e Auditoria da ANP (CE)
- **Script:** `src/ingest_anp.py`
- **Volume consolidado (`2023.2` a `2026.1`):** `76.089` registros × `16` colunas (`9.3+ MB` em memória).
- **Principais achados:**
  - `Valor de Compra`: 100% nula (`76.089` registros) → será descartada.
  - `Complemento`: ~81% nula (`61.506` registros) → será descartada.
  - `Bairro` (`107` nulos) e `Numero Rua` (`70` nulos) → serão tratados com `fillna`.
  - `Data da Coleta`: lida como `str` → converter para `datetime`.
  - `Valor de Venda`: lida corretamente como `float64` (sem nulos).
