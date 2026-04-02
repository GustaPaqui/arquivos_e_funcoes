import os 

os.makedirs('/tmp/exercicios', mode=0o744, exist_ok=True)
os.chmod('/tmp/exercicios', 0o744)
valor:int = 0
dir: str = '/tmp/exercicios'
arq:str = 'ex34.txt'

def mult (valor, contador):
    res = valor * contador
    return res
def grava (contador, result):
    global dir, arq
    file = ''
    tipo = 'w'
    enc = 'utf-8'
    linha = str(result) + '\n'
    if os.path.exists(dir) and os.path.isdir(dir):
        caminho = os.path.join(dir, arq)
        if os.path.exists(caminho) and contador > 0:
            tipo = 'a'
        with open(caminho, tipo, encoding=enc) as f:
            f.write(linha)
def main ():
    global valor
    contador: int = 0
    result = 0
    valor = int(input("Digite um numero inteiro(1 a 10): "))
    while valor < 1 or valor > 10:
        valor = int(input("Valor inválido. Digite um numero inteiro(1 a 10): "))
    for contador in range (1, 11):
        result = mult(valor, contador)
        grava(contador, result)
if __name__ == "__main__":
    main()

