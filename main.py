import conexao

try:
    banco = conexao.conectar()
    cursor = banco.cursor()
    print("Conectado ao banco usando módulos!")
    banco.close()
except Exception as e:
    print(f"Erro na conexão: {e}")