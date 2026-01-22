import os

def main():
    os.system('cls')
    mostrar()

def validar_cpf(cpf):
    if not cpf.isdigit():
        return "Erro: O CPF deve conter apenas números."
    if len(cpf) != 11:
        return "Erro: O CPF deve conter 11 caracteres."
    return "CPF válido."

def mostrar():
    cpf = input("Digite o seu CPF: ")
    print(validar_cpf(cpf))

if __name__ == '__main__':
    main()



'''             CONTEXTO:
        Crie um programa que peça ao usuário um número de CPF e verifique se ele tem 11 dígitos e contém apenas números.
'''
'''             COMENTÁRIOS:
        ".isdigit", é um método de strings em Python que serve para verificar se um texto contém somente números.

'''