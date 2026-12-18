import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha123')")
conn.commit()

usuario = input("Usuario: ")
senha = input("Senha: ")

# CONSULTA PARAMETRIZADA: o que a pessoa digita entra como VALOR, nunca como parte do SQL
consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(consulta, (usuario, senha))
resultado = cursor.fetchone()

if resultado:
    print("Login realizado com sucesso! Bem-vindo,", resultado[0])
else:
    print("Usuario ou senha invalidos.")
