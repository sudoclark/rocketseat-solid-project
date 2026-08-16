'''
OPEN CLOSED PRINCIPLE

Imagine que uma clínica veterinária tem seu sistema próprio para aprovação de exames. No primeiro momento, ela tem um método para
verificar exame de sangue. Em outro ela adiciona exame por raio-x. Notamos no código que, conforme a clínica adiciona exames,
deverão adicionar uma validação para o exame. O que aumentaria a complexidade do código e a manutenção do mesmo.

A solução deste caso pode ser feita com o princípio aberto-fechado (Open Closed Principle). 
Utilizando do conceito do OCP, crie uma interface e classes que implementam a mesma para que, caso a clínica necessite de um novo
tipo de exame, uma nova classe seja adicionada, implementando métodos de uma interface padrão para exames.

'''

class AprovaExame:
    def verifica(self, exame):
        raise NotImplementedError

class AprovaExameSangue(AprovaExame):
    def verifica(self, exame):
        return f"O exame de {exame.tipo} foi aprovado!"

class AprovaExameRaioX(AprovaExame):
    def verifica(self, exame):
        return f"O exame de {exame.tipo} foi aprovado!"

# Exemplo de uso:
class Exame:
    def __init__(self, tipo):
        self.tipo = tipo

exame_sangue = Exame("sangue")
exame_raio_x = Exame("raio-x")

def verificar_exame(aprovador: AprovaExame, exame):
    return aprovador.verifica(exame)

print(verificar_exame(AprovaExameSangue(), exame_raio_x))


