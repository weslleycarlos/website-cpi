# Três publicações para o blog CPI

Documento editorial preparado em 07/10/2026, com base no cadastro e nos templates atuais do projeto. Os textos são propostas para revisão editorial da equipe CPI antes da publicação. Os temas e termos de busca foram escolhidos pela aderência ao público e à proposta do site; não houve medição de volume de buscas, concorrência ou desempenho no Search Console.

## Arquivos

- `publicacoes-blog-seo.docx`: documento Word com análise do cadastro, estratégia, campos de publicação e os três artigos completos.
- `publicacoes.json`: títulos, slugs, resumos e termos de busca sugeridos.
- `01-comunicacao-no-casamento.html`: conteúdo da primeira publicação.
- `02-reconstruir-confianca-no-casamento.html`: conteúdo da segunda publicação.
- `03-devocional-para-casal.html`: conteúdo da terceira publicação.

## Como cadastrar

1. Entre em `/admin/posts/new` com o usuário responsável pelo conteúdo.
2. Copie **Slug**, **Título** e **Resumo** do documento. Confira se o slug ainda não está em uso.
3. Abra o HTML correspondente em um editor de texto e copie todo o código para o campo **Conteúdo**. Esse campo é uma área de texto comum, não um editor visual; colar apenas o texto formatado do Word perde as marcações.
4. Salve inicialmente sem marcar **Publicar post**, para preservar o rascunho.
5. Revise os textos e as referências bíblicas com a equipe. O autor exibido será o nome de usuário da conta que criou o post; o cadastro não permite escolher outro autor.
6. Publique os três artigos após a revisão e confira os links entre eles. Esses links só funcionarão quando os respectivos posts estiverem publicados.
7. Confira o título, resumo, listas, links e leitura no celular em cada URL pública. Posts não publicados retornam 404 no acesso público; não há prévia pública de rascunho no fluxo atual.
8. Confira `/sitemap.xml` e acompanhe a descoberta e o desempenho pelo Search Console, se houver acesso à propriedade do site.

## Estrutura conferida no código

| Campo ou comportamento | Uso no projeto |
| --- | --- |
| Título | Até 200 caracteres; aparece como H1, título da página e headline de BlogPosting. |
| Slug | Único, até 100 caracteres no modelo; o formulário aceita letras minúsculas, números e hífens. URL: `/blog/<slug>`. |
| Resumo | Aparece na listagem e no início do artigo; também alimenta meta description e descrições sociais, com truncamento em 160 caracteres. Os resumos propostos ficam abaixo desse limite. |
| Conteúdo | HTML sanitizado. Os arquivos usam somente p, h2, h3, ul, ol, li e a, aceitos pela aplicação. |
| Publicar post | Controla a listagem, a página do artigo e a inclusão no sitemap. |
| Autor e data | Definidos automaticamente na criação; o autor é a conta autenticada e a data vem do modelo. |
| SEO já implementado | Canonical, Open Graph, Twitter Card, BlogPosting, breadcrumbs e sitemap dinâmico. |

Não repita o título como H1 no conteúdo: o template já cria esse cabeçalho. Não cole tags meta, scripts, tabelas ou imagens nos textos: não há campos para esses recursos no cadastro atual, e parte dessas marcações é removida pela sanitização. Os artigos usam H2 para seções e H3 para perguntas.

## Critérios editoriais e SEO

Os três artigos atendem a dúvidas distintas: conversar melhor, reconstruir acordos e organizar uma prática de fé a dois. Cada um contém uma resposta inicial, orientações concretas, perguntas frequentes e links internos com texto descritivo. A chamada final apresenta a mentoria sem prometer restauração garantida, prazo de resultado ou substituir atendimento profissional.

A escolha dos temas é uma hipótese editorial. Antes de publicar, confira se o blog já possui conteúdo que responde às mesmas dúvidas. A seleção complementa a página `/casamento-em-crise`, em vez de criar outra página com o mesmo título e abordagem. O tamanho dos artigos foi definido pelo conteúdo necessário, não por uma suposta contagem de palavras exigida pelo Google.

As perguntas frequentes são conteúdo de leitura; não há promessa de exibição de resultados especiais na busca. Os termos secundários servem à redação natural, sem repetição forçada ou necessidade de preencher uma meta keywords.

## Pontos técnicos para uma evolução futura

- O nome de usuário é utilizado como autoria pública. É recomendável identificar corretamente quem assina e revisa o conteúdo, sem atribuir experiência, formação ou relatos que não foram verificados.
- `dateModified` em BlogPosting e `lastmod` no sitemap usam a data original do post. O modelo não possui campo de última atualização; uma futura melhoria poderia representar revisões reais.
- O cadastro não possui imagem individual, texto alternativo ou descrição SEO separada do resumo. O compartilhamento utiliza a imagem padrão do site.

Esses pontos foram apenas registrados; este material não modifica a aplicação nem publica posts no banco.

## Referências para os critérios de SEO

- [Google Search Central: conteúdo útil, confiável e voltado às pessoas](https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=pt-br).
- [Google Search Central: links rastreáveis e textos de link descritivos](https://developers.google.com/search/docs/crawling-indexing/links-crawlable?hl=pt-br).
- [Google Search Central: snippets e metadescrições](https://developers.google.com/search/docs/appearance/snippet?hl=pt-br).
- [Google Search Central: títulos nos resultados de pesquisa](https://developers.google.com/search/docs/appearance/title-link?hl=pt-br).

Referências bíblicas usadas como propostas de reflexão: Tiago 1:19; Efésios 4:29 e 4:32; 1 Coríntios 13:4–7; Mateus 7:3–5; Eclesiastes 4:9–10; 1 Tessalonicenses 5:18. Os artigos não reproduzem uma tradução bíblica; a equipe deve conferir o contexto e a tradução utilizada antes de publicar.
