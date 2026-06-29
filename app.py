from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    tema = request.args.get('tema', 'escuro') # Pega o tema da URL. Padrão: escuro
    
    nome = "MUSSAGY ALAFO"
    profissao = "Desenvolvedor Web | Pemba - MZ"
    sobre = "Apaixonado por tecnologia e criando soluções com Python e Flask. Baseado em Pemba, Cabo Delgado."
    whatsapp = "258856270960"  # TROCA PELO TEU NÚMERO COM CÓDIGO 258
    
    projetos = [
        {"titulo": "Site Portfólio", "desc": "Meu primeiro site feito com Flask e HTML/CSS.", "link": "https://github.com/mussagyalafo1-bot/portfolio-flask"},
        {"titulo": "App de Tarefas", "desc": "Aplicativo Python pra organizar o dia a dia.", "link": "https://github.com/mussagyalafo1-bot/portfolio-flask"},
        {"titulo": "Calculadora", "desc": "Projeto iniciante em Python puro.", "link": "https://github.com/mussagyalafo1-bot/portfolio-flask"}
    ]
    
    return render_template('index.html', nome=nome, profissao=profissao, sobre=sobre, whatsapp=whatsapp, projetos=projetos, tema=tema)

if __name__ == '__main__':
    app.run(debug=True)