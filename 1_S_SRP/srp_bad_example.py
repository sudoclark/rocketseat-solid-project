'''
SINGLE RESPONSABILITY PRINCIPLE

Note que nessa classe, temos várias ações e responsabilidades. O que torna a manutenção, usabilidade e até a performance ruins.

Seguindo o conceito do Princípio da Responsabilidade única, organize essa classe e, se necessário, crie outras 
classes com suas devidas responsabilidades.

'''


class TaskHandler:
    def create_task():
        pass

    def update_task():
        pass

    def remove_task():
        pass


class ApiHandler:
    def conect_api():
        pass


class NotificationSender:
    def send_notification():
        pass


class ReportHandler:
    def generate_report():
        pass

    def send_report():
        pass

"""
    Decidi dividir em 4 classes principais, cada uma com uma repsonsabilidade diferente e única:
        1. TaskHandler lida só com ações nas tasks. Ela é responsável por criar, editar e remover as tarefas. Ela só sabe isso, lidar com tarefas.
        2. ApiHandler faz a conexão com a API. 
        3. NotificationSender lida com o envio de notificações.
        4. ReportHandler só sabe lidar com os reports. É ele quem os cria e os envia.
"""