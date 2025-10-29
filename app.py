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