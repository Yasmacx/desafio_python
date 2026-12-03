from medicos.gerenciamento_medico import cadastrar_medico
from medicos.gerenciamento_medico import validar_crm

if __name__ == '__main__':
    cadastrar_medico(
        nome= "Pedro Carlos",
        especialidade= "Cardiologista",
        crm= "123"
    )
