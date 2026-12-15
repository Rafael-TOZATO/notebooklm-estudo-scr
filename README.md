<p align="center">
  <img src="1795844960776.gif" alt="SCR Financial Intelligence — análise documental e governança financeira" title="SCR Financial Intelligence" width="100%">
</p>

<h1 align="center">SCR Financial Intelligence</h1>

<p align="center">
  <img src="https://img.shields.io/badge/SCR-Banco_Central-1D4ED8?style=for-the-badge" alt="SCR Banco Central">
  <img src="https://img.shields.io/badge/Skill-Universal_SKILL.md-0F766E?style=for-the-badge" alt="Universal SKILL.md">
  <img src="https://img.shields.io/badge/Privacy-First-0F766E?style=for-the-badge" alt="Privacy First">
  <img src="https://img.shields.io/badge/API-Not_required-16A34A?style=for-the-badge" alt="No API required">
</p>

**Assistente de análise documental do Sistema de Informações de Créditos (SCR)**, desenvolvido para organizar informações de relatórios fornecidos pelo usuário, comparar períodos e preparar sínteses rastreáveis com base no documento e em referências oficiais do Banco Central do Brasil.

## O que esta Skill faz

- Extrai operações, instituições, valores, situações e datas-base visíveis nos relatórios SCR.
- Separa saldos de dívidas, limites de crédito, coobrigações e créditos a liberar.
- Compara relatórios de períodos diferentes sem misturar datas-base.
- Identifica divergências e registros que precisam de confirmação.
- Gera relatórios estruturados, cálculos rastreáveis e listas de providências administrativas.

## Limites operacionais

A Skill analisa apenas arquivos e informações fornecidos pelo usuário. **Não acessa Registrato, Gov.br, Banco Central, bancos ou birôs de crédito; não consulta contas, não altera registros, não negocia dívidas e não prevê aprovação de crédito.** Não solicita senhas, tokens ou códigos de autenticação.

Um registro no SCR não constitui, isoladamente, pontuação de crédito nem impedimento automático à contratação de crédito. A instituição responsável pela operação é o canal primário para esclarecimentos e correções.

## Conteúdo do pacote

```text
.
├── SKILL.md
├── AGENSI_LISTING_METADATA.md
├── VALIDATION_REPORT.md
├── reports/
│   └── scr-relatorio-demonstrativo.md
├── tests/
│   ├── test_reconciliation.py
│   └── fixtures/
│       └── synthetic_scr_sample.json
└── references/
    ├── official-sources.md
    ├── scr-analysis-framework.md
    └── output-report-template.md
```

- **SKILL.md:** instruções universais da habilidade, versão 1.0.1.
- **AGENSI_LISTING_METADATA.md:** textos de anúncio, demonstração, compatibilidade, categorias e permissões.
- **references/:** referências oficiais, regras de análise e modelo de relatório.
- **tests/:** teste determinístico com dados explicitamente fictícios.
- **reports/:** relatório demonstrativo em Markdown. A versão PDF acompanha o pacote de distribuição.

## Como utilizar

1. Abra um agente compatível com o padrão SKILL.md.
2. Instale ou carregue o pacote da Skill.
3. Forneça o relatório SCR em PDF, planilha, texto ou imagem legível.
4. Solicite a extração, separação por categoria, comparação de períodos e relatório.
5. Confira os dados extraídos com o documento original antes de tomar qualquer providência.

**Prompt de exemplo**

> Analise os relatórios SCR anexados. Identifique a data de emissão e a data-base, organize as operações por instituição e situação, separe saldos de dívidas, limites, coobrigações e créditos a liberar, compare os períodos e gere um relatório com cálculos rastreáveis e itens para conferência. Oculte identificadores pessoais.

## Referencial técnico

A FAQ do Banco Central descreve dívidas no relatório em categorias como "Em dia" e "Vencida", além de outros compromissos financeiros como crédito a liberar, coobrigações e limites de crédito. A classificação deve ser preservada conforme o relatório e a versão vigente da orientação oficial.

As informações do SCR são enviadas pelas instituições mensalmente. Um pagamento não altera imediatamente o histórico do mês anterior. A FAQ do Banco Central distingue esse ciclo normal do procedimento de correção: após a instituição responsável detectar o erro e enviar a informação corrigida, a atualização no Registrato deve ocorrer em até 7 dias úteis, conforme a orientação atualizada em 28/09/2026.

Consulte as referências, datas de atualização e limites de interpretação em [references/official-sources.md](references/official-sources.md).

## Validação

O teste determinístico confirmou a separação das categorias e os cálculos para dois períodos sintéticos. Consulte o [registro de validação](VALIDATION_REPORT.md) e o [relatório demonstrativo](reports/scr-relatorio-demonstrativo.md).

Para reproduzir o teste:

```bash
python tests/test_reconciliation.py
```

**Limite de validação:** a extração de documentos SCR reais, OCR e variações de leiaute ainda não foi homologada, pois nenhum relatório autêntico foi disponibilizado para o teste. A amostra sintética não é apresentada como prova de extração real.

## Privacidade e tratamento de dados

Antes de compartilhar documentos, o usuário deve ocultar CPF, números de conta, endereços, códigos de barras, QR codes e outros identificadores desnecessários. A Skill não deve reproduzir dados pessoais completos no relatório final.

## Criador

**Rafael Ornelas Tozato**  
Engenharia Química | Garantia da Qualidade | Governança 4.0

<p align="center">
  <a href="https://github.com/Rafael-TOZATO">GitHub</a>
</p>
