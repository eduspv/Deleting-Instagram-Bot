# Instagram Cleaner Bot (Likes & Comments)

Este projeto é um **bot em Python utilizando Selenium** que automatiza a remoção em massa de:

* ❤️ Curtidas
* 💬 Comentários

na área de atividade do Instagram.

O script abre o navegador, permite que o usuário faça login manualmente e depois remove os itens em lotes de **10 por vez**.

## Aviso importante

Este projeto é apenas para **fins educacionais e automação pessoal**.

Automação pode violar os termos de uso do Instagram. Use por sua própria responsabilidade.

## Dependências

Você precisa ter instalado:

* **Python 3.8 ou superior**
* **Google Chrome**
* **ChromeDriver** compatível com a versão do seu Chrome

Biblioteca Python necessária:

```bash
pip install selenium
```

## Instalação

### 1. Baixe ou clone o projeto

```bash
git clone https://github.com/eduspv/Deleting-Instagram-Bot.git
cd Deleting-Instagram-Bot
```

Ou apenas coloque os arquivos em uma pasta local.

### 2. Instale o Selenium

```bash
pip install selenium
```

### 3. Instale o ChromeDriver

Baixe o ChromeDriver compatível com a sua versão do Google Chrome.

Depois, deixe o executável em uma destas opções:

* na mesma pasta do script
* em uma pasta já configurada no `PATH` do sistema

## Estrutura sugerida

```text
instagram-cleaner/
├── remove_likes.py
├── remove_comments.py
└── README.md
```

## Como rodar

### Remover curtidas

Salve o primeiro script como `Delete-likes.py` e execute:

```bash
python Delete-likes.py
```

Passos:

1. O navegador será aberto.
2. Faça login manualmente no Instagram.
3. Volte ao terminal.
4. Pressione **ENTER**.
5. O bot começará a remover curtidas automaticamente.

### Remover comentários

Salve o segundo script como `Delete-comments.py` e execute:

```bash
python Delete-comments.py
```

Passos:

1. O navegador será aberto.
2. Faça login manualmente no Instagram.
3. Volte ao terminal.
4. Pressione **ENTER**.
5. O bot começará a remover comentários automaticamente.

## URLs utilizadas pelo script

Para curtidas:

```text
https://www.instagram.com/your_activity/interactions/likes
```

Para comentários:

```text
https://www.instagram.com/your_activity/interactions/comments
```

## Como o bot funciona

O fluxo dos scripts é o seguinte:

1. Abre o Instagram no Chrome.
2. Aguarda o login manual do usuário.
3. Acessa a página de atividade correspondente.
4. Clica em **Selecionar**.
5. Marca até **10 itens por vez**.
6. Clica em **Descurtir** ou **Excluir**.
7. Confirma a ação.
8. Repete até não haver mais itens.

## Observações

* O script depende da estrutura visual atual do Instagram.
* Caso o Instagram altere botões, textos ou seletores, o script pode parar de funcionar.
* O ideal é executar com calma para evitar bloqueios ou verificações de segurança da plataforma.

## Possíveis melhorias

* modo headless
* logs mais detalhados
* parametrização da quantidade por lote
* suporte a tratamento de erros mais robusto
* unificação dos dois scripts em um único menu interativo

## Licença

Projeto disponibilizado para estudo e uso educacional.
