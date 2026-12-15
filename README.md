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
└── references/
    ├── official-sources.md
    ├── scr-analysis-framework.md
    └── output-report-template.md
```

- **SKILL.md:** instruções universais da habilidade.
- **AGENSI_LISTING_METADATA.md:** textos de anúncio, demonstração, compatibilidade, categorias e permissões.
- **references/official-sources.md:** referências públicas do Banco Central.
- **references/scr-analysis-framework.md:** regras de extração, classificação e conciliação.
- **references/output-report-template.md:** modelo de relatório final.

## Como utilizar

1. Abra um agente compatível com o padrão SKILL.md.
2. Instale ou carregue o pacote da Skill.
3. Forneça o relatório SCR em PDF, planilha, texto ou imagem legível.
4. Solicite a extração, separação por categoria, comparação de períodos e relatório.
5. Confira os dados extraídos com o documento original antes de tomar qualquer providência.

**Prompt de exemplo**

> Analise os relatórios SCR anexados. Identifique a data de emissão e a data-base, organize as operações por instituição e situação, separe saldos de dívidas, limites, coobrigações e créditos a liberar, compare os períodos e gere um relatório com cálculos rastreáveis e itens para conferência. Oculte identificadores pessoais.

## Referencial técnico

O SCR é um sistema gerido pelo Banco Central e alimentado periodicamente pelas instituições participantes. O relatório pode apresentar dívidas, limites e outros compromissos. A consulta do titular ocorre pelo Registrato, com os requisitos de acesso definidos pelo Banco Central.

A classificação apresentada no relatório deve ser preservada. Em regra, a documentação oficial descreve como "Em dia" parcelas não vencidas ou vencidas há até 14 dias e como "Vencida" aquelas com atraso superior a 14 dias. O relatório não é atualizado instantaneamente após pagamento: as instituições enviam informações mensalmente, e a data-base precisa ser considerada na leitura.

Consulte as fontes oficiais e suas datas de atualização em [references/official-sources.md](references/official-sources.md).

## Privacidade e tratamento de dados

Antes de compartilhar documentos, o usuário deve ocultar CPF, números de conta, endereços, códigos de barras, QR codes e outros identificadores desnecessários. A Skill não deve reproduzir dados pessoais completos no relatório final.

## Origem do estudo

Este repositório começou como documentação técnica e analítica sobre o SCR e sua relação com governança financeira. A Skill transforma esse conteúdo em um fluxo reutilizável de análise documental, sem apresentar o estudo original como integração bancária ou serviço oficial do Banco Central.

## Criador

**Rafael Ornelas Tozato**  
Engenharia Química | Garantia da Qualidade | Governança 4.0

<p align="center">
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato">Agensi Creator</a> ·
  <a href="https://github.com/Rafael-TOZATO">GitHub</a> ·
  <a href="https://www.linkedin.com/in/rafaeltozato81">LinkedIn</a>
</p>
