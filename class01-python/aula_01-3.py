import sqlite3

conexao = sqlite3.connect('loja.db') #conecta ao banco de dados
cursor = conexao.cursor() #criando um cursor:objeto que permite executar comandos SQL

cursor.execute("""
    CREATE TABLE IF NOT EXISTS pedidos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    valor REAL NOT NULL CHECK(valor > 0),
    status TEXT NOT NULL CHECK (status IN ('pendente', 'concluido', 'cancelado'))
)
""")


def inserir_pedidos (c,v,s):
     cursor.execute("INSERT INTO pedidos(cliente_id, valor, status) VALUES(?,?,?)", (c,v,s))


inserir_pedidos(22, 400.50, 'pendente')
inserir_pedidos(22, 1000.00, 'cancelado')
inserir_pedidos(14, 240.50, 'concluido')
inserir_pedidos(65, 134.50, 'concluido')

#deleta com base no ID

cursor.execute("DELETE FROM pedidos WHERE id = 3")

conexao.commit()
conexao.close()