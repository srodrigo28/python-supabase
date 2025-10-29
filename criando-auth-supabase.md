Perfeito 😎 — aqui vai o fluxo completo:
✅ Cadastro (register)
✅ Login
✅ Logout
✅ Home protegida
usando Flask + Supabase, tudo simples e sem Tailwind.

🧩 Estrutura do projeto
flask_supabase_full/
├── app.py
└── templates/
    ├── login.html
    ├── register.html
    └── home.html

#### 1. ⚙️  Instalar dependências
pip install flask supabase


(ou pip install supabase-py, dependendo da versão)

🧠 2. Código principal (app.py)
from flask import Flask, render_template, request, redirect, session, url_for
from supabase import create_client, Client

app = Flask(__name__)
app.secret_key = "chave_super_secreta"  # troque por algo seguro!

# 🔑 Configuração do Supabase
SUPABASE_URL = "https://SEU_PROJETO.supabase.co"
SUPABASE_KEY = "SUA_CHAVE_API"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))


# 🔐 LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        try:
            response = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            user = response.user
            if user:
                session['user'] = user.email
                return redirect(url_for('home'))
        except Exception:
            return render_template('login.html', error="Email ou senha incorretos.")

    return render_template('login.html')


# 🧾 CADASTRO
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        try:
            response = supabase.auth.sign_up({
                "email": email,
                "password": password
            })
            user = response.user
            if user:
                # usuário criado com sucesso
                return redirect(url_for('login'))
        except Exception:
            return render_template('register.html', error="Erro ao criar conta. Tente outro email.")

    return render_template('register.html')


# 🏠 HOME (protegida)
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', user=session['user'])


# 🚪 LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == "__main__":
    app.run(debug=True)

📄 3. Template de login (templates/login.html)
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Login</title>
</head>
<body>
  <h2>Login</h2>

  {% if error %}
    <p style="color: red;">{{ error }}</p>
  {% endif %}

  <form method="POST">
    <label>Email:</label><br>
    <input type="email" name="email" required><br><br>

    <label>Senha:</label><br>
    <input type="password" name="password" required><br><br>

    <button type="submit">Entrar</button>
  </form>

  <p>Não tem conta? <a href="{{ url_for('register') }}">Cadastrar-se</a></p>
</body>
</html>

📄 4. Template de cadastro (templates/register.html)
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Cadastro</title>
</head>
<body>
  <h2>Criar Conta</h2>

  {% if error %}
    <p style="color: red;">{{ error }}</p>
  {% endif %}

  <form method="POST">
    <label>Email:</label><br>
    <input type="email" name="email" required><br><br>

    <label>Senha:</label><br>
    <input type="password" name="password" required><br><br>

    <button type="submit">Cadastrar</button>
  </form>

  <p>Já tem conta? <a href="{{ url_for('login') }}">Fazer login</a></p>
</body>
</html>

📄 5. Template da home (templates/home.html)
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Bem-vindo</title>
</head>
<body>
  <h2>Bem-vindo, {{ user }}!</h2>
  <p>Você está logado com sucesso 🎉</p>
  <a href="{{ url_for('logout') }}">Sair</a>
</body>
</html>

🚀 6. Executar
python app.py


Depois, acesse:
👉 http://localhost:5000/register
 para criar um usuário
👉 http://localhost:5000/login
 para fazer login

✅ Dica extra

Crie seu projeto no Supabase

Vá em Project Settings → API para copiar a URL e a anon key

Substitua no código:

SUPABASE_URL = "https://seu_projeto.supabase.co"
SUPABASE_KEY = "sua_anon_key_aqui"