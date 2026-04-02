import os

os.makedirs('/tmp/exercicios', mode=0o744, exist_ok=True)
os.chmod('/tmp/exercicios', 0o744)
nome: str = ''
nota1: float = 0.0
nota2: float = 0.0
nota3: float = 0.0
nota4: float = 0.0
vmedia: float = 0.0
dir: str = '/tmp/exercicios'
arq: str = 'ex21.txt'
def med(n1, n2, n3, n4):
    media = (n1 + n2 + n3 + n4) / 4
    return media
def escreveArq(caminho,arquivo, linh_arq):
    file = ''
    tipo = 'w'
    enc = 'utf-8'
    if os.path.exists(caminho) and os.path.isdir(caminho):
        caminho_completo = os.path.join(caminho, arquivo)
        if os.path.exists(caminho_completo):
            tipo = 'a'
        with open(caminho_completo, tipo, encoding=enc) as f:
            f.write(linh_arq)
def cadastro(nm, nt1, nt2, nt3, nt4, vlr_med):
    global dir, arq
    linha = (
        nm + ';' +
        str(nt1) + ';' +
        str(nt2) + ';' +
        str(nt3) + ';' +
        str(nt4) + ';' +
        str(vlr_med) + '\n'
    )
    escreveArq(dir, arq, linha)
def entrada():
    global nome, nota1, nota2, nota3, nota4, vmedia
    nome = input("Digite o nome do aluno: ")
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    nota4 = float(input("Digite a quarta nota: "))
    vmedia = med(nota1, nota2, nota3, nota4)
    print(f"Média de {nome}: {vmedia}")
    cadastro(nome, nota1, nota2, nota3, nota4, vmedia)
def main():
    if not os.path.exists(dir):
        os.makedirs(dir)
        os.chmod(dir, 0o744)
    contador = 0
    for contador in range(5):
        entrada()
if __name__ == "__main__":
    main()


    