# Aula Flask: 🎮 Cartão do Gamer

Site feito na aula **HTML + Python com Flask**: você digita seu nome, seu jogo favorito e seu nível, e o servidor devolve um cartão personalizado.

Repositório: https://github.com/RuanLouremberg/aula-flask

## Como rodar

```powershell
git clone https://github.com/RuanLouremberg/aula-flask.git
cd aula-flask
pip install flask
python app.py
```

Depois abra http://127.0.0.1:5000 no navegador.

## Rotas

| Rota | Método | O que faz |
|---|---|---|
| `/` | GET | Mostra o formulário |
| `/` | POST | Recebe os dados e mostra o cartão |
| `/api/ola?nome=Ana` | GET | Mini API: devolve `{"mensagem": "Ola, Ana!"}` |
| `/api/cartoes` | GET | Lista em JSON todos os cartões criados |

Os cartões ficam numa lista na memória: somem quando o servidor reinicia (não tem banco de dados).

## Estrutura

```
aula-flask/
├── app.py
├── static/
│   └── style.css
└── templates/
    ├── formulario.html
    └── resultado.html
```

Teste de push com a conta RuanLouremberg.
