from django.db import models
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User

class Usuario(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=45)
    user = models.OneToOneField(User, on_delete=models.CASCADE, default=1)
    datanasc = models.DateField(null=True, blank=True)
    cpf = models.CharField(max_length=11)  

    def __str__(self):
        return self.nome
    
class Area(models.Model):
    id_area = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=45)
    def __str__(self):
        return self.nome

class Disciplina(models.Model):
    id_disciplina = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=45)
    area = models.ForeignKey(Area, on_delete=models.CASCADE)
    def __str__(self):
        return self.nome

class Topico(models.Model):
    id_topico = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=45)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    owner = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)  
    def __str__(self):
        return self.nome

class Flashcard(models.Model):
    id_flashcard = models.AutoField(primary_key=True)
    texto_frente = models.TextField(max_length=60)
    texto_verso = models.TextField(max_length=60)
    topico = models.ForeignKey(Topico, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    def __str__(self):
        return self.texto_frente

class Questionario(models.Model):
    id_questionario = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=45)
    descricao = models.TextField(blank=True, null=True)
    data = models.DateTimeField(auto_now_add=True)
    topico = models.ForeignKey(Topico, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, default=1)


class Questao(models.Model):
    id_questao = models.AutoField(primary_key=True)
    pergunta = models.CharField(max_length=45)
    questionario = models.ForeignKey(Questionario, on_delete=models.CASCADE)

class Resposta(models.Model):
    id_resposta = models.AutoField(primary_key=True)
    texto = models.CharField(max_length=45)
    certa_errada = models.BooleanField()
    questao = models.ForeignKey('Questao', on_delete=models.CASCADE)
    def __str__(self):
        return self.texto[:50] 

class Resposta_Usuario(models.Model):
    id_resposta_usuario = models.AutoField(primary_key=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    resposta = models.ForeignKey(Resposta, on_delete=models.CASCADE)
    data_resposta = models.DateTimeField(auto_now_add=True)  # Adiciona a data e hora da resposta

    def __str__(self):
        return f"Resposta de {self.usuario} para {self.resposta}"  

class FileUpload(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Quem fez o upload
    arquivo = models.FileField(upload_to='uploads/')  # O arquivo ou imagem
    legenda = models.CharField(max_length=255, blank=True)  # Legenda do arquivo
    data_upload = models.DateTimeField(auto_now_add=True)  # Data de upload

    def __str__(self):
        return f"{self.usuario.username} - {self.legenda}"
