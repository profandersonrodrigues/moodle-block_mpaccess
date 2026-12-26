# Meu acesso ao curso

[![Moodle block](https://github.com/profandersonrodrigues/moodle-block_mpaccess/actions/workflows/block.yml/badge.svg)](https://github.com/profandersonrodrigues/moodle-block_mpaccess/actions/workflows/block.yml)

O bloco `block_mpaccess` mostra ao estudante as datas de acesso ao curso, avisa quantos dias faltam e organiza solicitações de estorno com protocolo, histórico, fila de atendimento e notificações.

**0.3.1-rc.2 · Homologação** — Moodle 5.2.2 e 5.3.2, build do bloco `2026122601`. A devolução no provedor e a suspensão automática por webhook ainda aguardam validação externa. O bloco não movimenta dinheiro. O encerramento do atendimento não confirma uma devolução.

## Instalação

1. Instale primeiro [Mercado Pago Checkout Pro](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro). A dependência mínima é `enrol_mercadopagocpro` build `2026091801`. Para a RC2, use a matrícula 1.1.2-rc.2.
2. Obtenha o ZIP instalável e a soma SHA-256 da [distribuição do bloco](https://github.com/profandersonrodrigues/moodle-block_mpaccess/releases) quando publicada, ou gere o pacote pelo procedimento abaixo. O ZIP automático do código-fonte tem outra estrutura.
3. Carregue `block_mpaccess-0.3.1-rc.2.zip` no instalador do Moodle ou extraia em `public/blocks/`. Confirme o arquivo `public/blocks/mpaccess/version.php` e conclua em Administração do site → Notificações.
4. Ative o cron, configure o e-mail de saída e adicione **Meu acesso ao curso** na gaveta de blocos da página do curso. Use uma conta com matrícula paga ativa para conferir as datas.
5. Delegue o atendimento a uma conta do curso com `block/mpaccess:managerefunds`. O endereço opcional de suporte apenas abre o aplicativo de e-mail. A fila e os avisos usam as permissões do Moodle.

Se o bloco RC2 anterior já estiver instalado, não é necessária reinstalação. O componente, as tabelas, o build e o ZIP continuam iguais. Não desinstale o bloco para mudar de repositório. Faça backup antes de uma atualização futura.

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

No Linux, use também `sha256sum -c SHA256SUMS`. A rotina do GitHub Actions verifica sintaxe PHP, traduções e pacote. A matriz PHPUnit usa PHP 8.3, PostgreSQL 17, duas versões do Moodle e o código de matrícula fixado no commit RC2. Para testar localmente, use uma instalação isolada de PHPUnit com os dois componentes incluindo suas pastas de testes e execute `vendor/bin/phpunit --testsuite block_mpaccess_testsuite` na raiz do Moodle.

## Manutenção

Registre problemas do bloco [neste repositório](https://github.com/profandersonrodrigues/moodle-block_mpaccess/issues). Para checkout, webhooks ou conciliação, use o [projeto de matrícula](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/issues). Informe as versões e passos com dados fictícios. Remova nomes, e-mails, credenciais, assinaturas e identificadores reais.

O histórico foi extraído de [companion/mpaccess](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/tree/ca3796c7f2dd5aa32018f4ad73a74c1255f58819/companion/mpaccess). A distribuição do bloco tem versões próprias. Os manuais desta edição correspondem à [documentação conjunta da RC2](https://github.com/profandersonrodrigues/moodle-enrol_mercadopagocpro/tree/fc982392aa26251b6f65a93a27dea007c96133e2/docs/manuais).

Licença [GNU GPL v3 ou posterior](LICENSE).
