from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'secret'  # для сессий

# Фейковая база корзин и пользователей
FAKE_CARTS = {
    'alice': ['Клавіатура', 'Миша'],
    'bob': []
}

# Фейковая авторизация
def current_user():
    return session.get('user')  # None если не авторизован

@app.route('/login/<username>')
def login(username):
    session['user'] = username
    return f'Ви увійшли як {username}'

@app.route('/logout')
def logout():
    session.pop('user', None)
    return 'Вихід виконано'

@app.route('/history')
def history():
    user = current_user()
    return render_template('history.html', user=user)

@app.route('/repeat_order')
def repeat_order():
    user = current_user()
    if not user:
        return render_template('confirm_repeat.html', message="Ви повинні увійти до сайту, щоб повторити замовлення")

    cart = FAKE_CARTS.get(user)
    if cart and len(cart) > 0:
        msg = "Вміст замовлення буде додано до вашого кошику (Так / Ні)"
    else:
        msg = "Замовлення буде повторене (Так / Ні)"

    return render_template('confirm_repeat.html', message=msg)

if __name__ == '__main__':
    app.run(debug=True)
