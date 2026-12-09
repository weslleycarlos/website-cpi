# 💒 Casamento Plano Infalível (CPI)

Website oficial do projeto **Casamento Plano Infalível** - Mentoria cristã para casais focada em fortalecer relacionamentos conjugais através de princípios bíblicos.

## 🚀 Tecnologias

- **Backend:** Flask 3.1.2 (Python)
- **Database:** SQLite (dev) / PostgreSQL (production)
- **ORM:** SQLAlchemy 2.0 + Flask-Migrate
- **Auth:** Flask-Login + bcrypt
- **Security:** Flask-Talisman (CSP, HTTPS)
- **Frontend:** HTML5, CSS3 (layout moderno mobile-first), Vanilla JavaScript
- **Deploy:** Google Cloud Run + Gunicorn

## 📋 Pré-requisitos

- Python 3.12 (versão do contêiner)
- pip
- Git

## ⚙️ Configuração Local

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/website-cpi.git
cd website-cpi
```

### 2. Crie e ative o ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

```bash
# Copie o arquivo de exemplo
copy .env.example .env   # Windows
# ou
cp .env.example .env     # Linux/Mac
```

**Edite o arquivo `.env`** e configure:

```dotenv
# Gere uma SECRET_KEY segura
SECRET_KEY=sua-chave-super-secreta-aqui

# Defina senha forte para o admin
ADMIN_PASSWORD=SuaSenhaForte123!

# Email do admin (opcional)
ADMIN_EMAIL=seu-email@exemplo.com

# Ambiente
FLASK_ENV=development
```

**💡 Dica:** Gere uma SECRET_KEY segura com:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Inicialize o banco de dados

```bash
# Criar banco de dados e usuário admin
flask seed-db
```

Este comando:
- ✅ Cria as tabelas do banco de dados
- ✅ Cria o usuário admin com a senha do `.env`
- ✅ Adiciona dados de exemplo (posts, depoimentos, eventos)

### 6. Execute o servidor de desenvolvimento

```bash
python run.py
```

O site estará disponível em: **http://localhost:5000**

**Admin Panel:** http://localhost:5000/admin/login

- **Usuário:** admin
- **Senha:** (a que você definiu em `ADMIN_PASSWORD`)

## 🗄️ Comandos Úteis

```bash
# Criar novas migrações (após alterar models.py)
flask db migrate -m "Descrição da mudança"

# Aplicar migrações
flask db upgrade

# Reverter última migração
flask db downgrade

# Resetar banco de dados (⚠️ APAGA TUDO)
flask seed-db

# Verificar rotas disponíveis
flask routes

# Abrir shell interativo com contexto da aplicação
flask shell
```

## Deploy no Google Cloud Run com o banco Neon

O Cloud Run executa o site Flask com Gunicorn. Posts, eventos, depoimentos e usuários continuam no PostgreSQL do Neon. Use a mesma base e branch do site na configuração de produção.

### 1. Preparar o projeto

No console do Google Cloud, crie um projeto, vincule uma conta de faturamento e copie o **ID do projeto**. O build e a hospedagem podem gerar cobranças. Os comandos abaixo são para PowerShell na raiz do repositório, com a Google Cloud CLI instalada. Escolha uma região próxima à do banco para reduzir a latência.

```powershell
gcloud auth login
$projeto = "SEU-ID-DE-PROJETO"
$regiao = "southamerica-east1"
gcloud config set project $projeto
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com iam.googleapis.com
gcloud iam service-accounts create cpi-web --display-name="Site CPI"
$conta = "cpi-web@$projeto.iam.gserviceaccount.com"
```

O primeiro build precisa da permissão de compilação. Identifique a conta padrão do Cloud Build e atribua o papel de builder. A pessoa que publica precisa poder fazer deploy a partir do código-fonte, usar a conta do serviço e liberar acesso público. [Permissões para deploy](https://cloud.google.com/run/docs/deploying-source-code)

```powershell
$builder = gcloud builds get-default-service-account --region=$regiao
$builderEmail = ($builder.Trim() -split '/')[-1]
gcloud projects add-iam-policy-binding $projeto --member="serviceAccount:$builderEmail" --role="roles/run.builder"
```

### 2. Configurar os dois segredos

No **Secret Manager** do projeto, crie os segredos abaixo. Cole somente o valor de cada variável. O arquivo local fica no seu computador.

| Nome do segredo | Valor da primeira versão |
| --- | --- |
| `cpi-database-url` | Valor de `DATABASE_URL` do Neon usado pelo site, incluindo os parâmetros de TLS como `sslmode=require` |
| `cpi-secret-key` | Chave Flask de produção. Reutilize a atual ou gere uma com `python -c "import secrets; print(secrets.token_hex(32))"`. A troca encerra sessões existentes. |

Dê à conta do site acesso aos dois segredos. [Secret Manager no Cloud Run](https://cloud.google.com/run/docs/configuring/services/secrets)

```powershell
foreach ($segredo in "cpi-database-url", "cpi-secret-key") {
    gcloud secrets add-iam-policy-binding $segredo --member="serviceAccount:$conta" --role="roles/secretmanager.secretAccessor"
}
```

### 3. Banco existente ou instalação nova

Se o site já usava essa base Neon com suas tabelas e usuários, siga direto para a publicação. Para uma base nova, configure `DATABASE_URL`, `SECRET_KEY` e `ADMIN_PASSWORD` em `.env.local` e execute o comando abaixo com o ambiente virtual ativo. Ele cria as tabelas ausentes e o primeiro administrador quando a tabela de usuários está vazia. Alterações em colunas existentes exigem uma migração própria.

```powershell
$env:FLASK_ENV = "production"
python -m flask --env-file .env.local --app run init-db
Remove-Item Env:FLASK_ENV
```

### 4. Publicar e conferir

```powershell
gcloud run deploy website-cpi --source=. --region=$regiao --service-account=$conta --allow-unauthenticated --set-env-vars="FLASK_ENV=production" --set-secrets="DATABASE_URL=cpi-database-url:1,SECRET_KEY=cpi-secret-key:1" --max-instances=3 --concurrency=4
```

Autorize a criação do repositório de imagens no primeiro build. Abra a URL HTTPS indicada pelo comando. Confira um post conhecido em `/blog`, a lista em `/eventos` e o login existente em `/admin/login` antes de apontar o domínio. Para publicar mudanças, repita o comando a partir da versão desejada do código. Ao trocar um segredo, ajuste o número da versão no comando.

## 🏗️ Estrutura do Projeto

```
website-cpi/
├── app/
│   ├── __init__.py          # Factory pattern + config
│   ├── models.py            # Models SQLAlchemy
│   ├── routes.py            # Rotas públicas
│   ├── admin_routes.py      # Rotas admin (autenticadas)
│   ├── static/
│   │   ├── css/style.css
│   │   ├── css/public.css      # Novo design público (home/blog/eventos/crise)
│   │   ├── js/script.js
│   │   └── images/
│   └── templates/
│       ├── base.html        # Template base público
│       ├── index.html
│       ├── blog_list.html
│       └── admin/           # Templates admin
├── migrations/              # Versionamento de DB
├── .env.example            # Template de variáveis
├── requirements.txt        # Dependências Python
├── run.py                  # Entry point
└── Dockerfile              # Contêiner do Cloud Run

```

## 🔐 Segurança

### Recursos Implementados

- ✅ **CSP (Content Security Policy)** via Flask-Talisman
- ✅ **HTTPS** forçado em produção
- ✅ **CSRF Protection** com Flask-WTF
- ✅ **Password Hashing** com bcrypt
- ✅ **SQL Injection Protection** via SQLAlchemy ORM
- ✅ **XSS Protection** com HTML sanitization (Bleach)
- ✅ **Secure Cookies** em produção
- ✅ **Environment-based secrets** (sem hardcode)

### Boas Práticas

1. **Nunca commite o arquivo `.env`** (já está no `.gitignore`)
2. **Use senhas fortes** (min. 8 caracteres, maiúscula, minúscula, número)
3. **SECRET_KEY diferente** para dev e production
4. **Atualize dependências** regularmente: `pip list --outdated`

## 📱 UX/UI Mobile-First

O site foi otimizado para dispositivos móveis com:

- ✅ Touch targets >= 44px (Apple HIG)
- ✅ Contraste WCAG AA
- ✅ ARIA labels e roles
- ✅ Focus states acessíveis
- ✅ Safe area insets (iPhone notch)
- ✅ Responsive design (320px+)
- ✅ Menu mobile com overlay

### Frontend público (refatorado)

- `app/templates/base.html`: header moderno fixo + navegação desktop/mobile
- `app/templates/index.html`: landing page em seções com hierarquia de conversão
- `app/templates/blog_list.html`, `blog_post.html`, `eventos.html`, `casamento_crise.html`: páginas públicas no mesmo design system
- `app/static/css/public.css`: estilos exclusivos do frontend público (sem impactar admin)
- `app/static/js/script.js`: interações leves (menu mobile, transições de seção, contadores, ajuste de âncoras)

## 🐛 Troubleshooting

### Erro: "The CSRF token is missing"

**Solução:** Todos os formulários já têm o token CSRF. Se ainda aparecer:
1. Limpe o cache do navegador (Ctrl+Shift+Del)
2. Reinicie o servidor Flask
3. Verifique se o arquivo `.env` tem `SECRET_KEY` configurado

### Erro: "SECRET_KEY must be set in production"

**Solução:** Configure a variável `SECRET_KEY` no Secret Manager ou no `.env`

### Erro: "no such table: usuario"

**Solução:** Execute `flask seed-db` (local) ou siga a etapa de inicialização do PostgreSQL acima

### Erro: "Address already in use"

**Solução:** Porta 5000 ocupada. Mate o processo ou defina outra porta antes de iniciar:
```bash
# Linux/Mac
PORT=5001 python run.py

# Windows PowerShell
$env:PORT=5001; python run.py
```

### Erro: "ModuleNotFoundError"

**Solução:** Reinstale as dependências:
```bash
pip install -r requirements.txt
```

## 📄 Licença

© 2025 Casamento Plano Infalível. Todos os direitos reservados.

## 👥 Contribuindo

1. Fork o projeto
2. Crie sua feature branch (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📞 Contato

- **Instagram:** [@cpi_casamentoplanoinfalivel](https://www.instagram.com/cpi_casamentoplanoinfalivel)
- **YouTube:** [@C.P.I.casamento](https://www.youtube.com/@C.P.I.casamento)
- **WhatsApp:** +55 61 99803-9461

---

**Feito com ❤️ para fortalecer casamentos**