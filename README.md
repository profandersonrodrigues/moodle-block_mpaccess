# Meu acesso ao curso

[![Moodle block](https://github.com/profandersonrodrigues/moodle-block_mpaccess/actions/workflows/block.yml/badge.svg)](https://github.com/profandersonrodrigues/moodle-block_mpaccess/actions/workflows/block.yml)

O bloco `block_mpaccess` mostra ao estudante as datas de acesso ao curso, avisa quantos dias faltam e organiza solicitações de estorno com protocolo, histórico, fila de atendimento e notificações.

**1.0.0 · Estável** — Moodle 5.2.2 e 5.3.2, build do bloco `2027010100`. Em 31/12/2026, a devolução pelo painel do vendedor de teste gerou suspensão automática no método de matrícula RC4. O bloco não movimenta dinheiro. O encerramento do atendimento não confirma uma devolução.

## Instalação

1. Instale primeiro [Mercado Pago Checkout Pro](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro). A dependência mínima é `enrol_mercadopagocpro` build `2026091801`. Para esta edição, use a matrícula 1.2.0.
2. Obtenha o ZIP instalável e a soma SHA-256 da [distribuição do bloco](https://github.com/profandersonrodrigues/moodle-block_mpaccess/releases) ou gere o pacote pelo procedimento abaixo. O ZIP automático do código-fonte tem outra estrutura.
3. Carregue `block_mpaccess-1.0.0.zip` no instalador do Moodle ou extraia em `public/blocks/`. Confirme o arquivo `public/blocks/mpaccess/version.php` e conclua em Administração do site → Notificações.
4. Ative o cron, configure o e-mail de saída e adicione **Meu acesso ao curso** na gaveta de blocos da página do curso. Use uma conta com matrícula paga ativa para conferir as datas.
5. Delegue o atendimento a uma conta do curso com `block/mpaccess:managerefunds`. O endereço opcional de suporte apenas abre o aplicativo de e-mail. A fila e os avisos usam as permissões do Moodle.

Atualize a versão anterior sem desinstalar o bloco. Faça backup antes da atualização.

No detalhe do protocolo, a equipe pode usar **Abrir pagamento no Mercado Pago** para localizar a venda em reais. Consulte o [manual de estornos](docs/estornos.md).

## Pausa de vendas

**Permitir novas vendas** começa desmarcada em instalações novas. Atualizações preservam o valor configurado. A opção é global e vale para teste e produção. Com o método habilitado e a opção desmarcada, o Moodle oculta a oferta, bloqueia a criação e a retomada de checkouts e mantém o processamento de pagamentos anteriores, matrículas e avisos. A pausa não revoga links já emitidos nem interrompe operações em andamento no Mercado Pago.

Para reabrir vendas, revise todas as instâncias e credenciais antes de marcar a opção. Para testar compras, use um site isolado. Desabilitar o método inteiro pode interromper o acesso, os webhooks e a conciliação. Nesse caso, o bloco preserva a fila da equipe e o atalho de compradores com pagamento aprovado ou histórico, sem afirmar que a matrícula dá acesso. O usuário precisa conseguir entrar no curso para ver o bloco.

## Documentação em português

- [Instalação e atualização](docs/instalacao.md)
- [Configuração e avisos](docs/configuracao.md)
- [Administração](docs/administracao.md)
- [Atendimento de estornos](docs/estornos.md)
- [Guia do estudante](docs/estudante.md)

## Gerar e conferir o ZIP

Na raiz deste repositório, com Git e Python 3 disponíveis, execute os comandos abaixo. A geração usa o commit atual e inclui somente os arquivos instaláveis e a licença.

```sh
python3 .github/package.py dist
cd dist
shasum -a 256 -c SHA256SUMS
```

No Linux, use também `sha256sum -c SHA256SUMS`. A rotina do GitHub Actions verifica sintaxe PHP, traduções e pacote. A matriz PHPUnit usa PHP 8.3, PostgreSQL 17, duas versões do Moodle e o código de matrícula fixado na revisão de matrícula 1.2.0. Para testar localmente, use uma instalação isolada de PHPUnit com os dois componentes incluindo suas pastas de testes e execute `vendor/bin/phpunit --testsuite block_mpaccess_testsuite` na raiz do Moodle.

## Manutenção

Registre problemas do bloco [neste repositório](https://github.com/profandersonrodrigues/moodle-block_mpaccess/issues). Para checkout, webhooks ou conciliação, use o [projeto de matrícula](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/issues). Informe as versões e passos com dados fictícios. Remova nomes, e-mails, credenciais, assinaturas e identificadores reais.

O histórico foi extraído de [companion/mpaccess](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/tree/ca3796c7f2dd5aa32018f4ad73a74c1255f58819/companion/mpaccess). A distribuição do bloco tem versões próprias. Consulte também a [documentação conjunta estável](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/tree/v1.2.0/docs/manuais).

Licença [GNU GPL v3 ou posterior](LICENSE).
