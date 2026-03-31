import sqlite3

def conectar():
    conexao = sqlite3.connect('meubanco.sqlite')
    return conexao