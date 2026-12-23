from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Usuario, Questionario, Resposta_Usuario, Resposta, Questao, Flashcard, Topico, FileUpload

class FlashcardForm(forms.ModelForm):
    class Meta:
        model = Flashcard
        fields = ['texto_frente', 'texto_verso', 'topico']  

class CustomAuthenticationForm(AuthenticationForm):
    class Meta:
        fields = ['username', 'password']

class CustomUserCreationForm(UserCreationForm):
    nome = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    cpf = forms.CharField(max_length=11, required=True)  
    datanasc = forms.DateField(required=True)  

    class Meta:
        model = User
        fields = ("nome","email","cpf","datanasc", "username", "password1", "password2" )

    def save(self, commit=True):
        user = super().save(commit)
        usuario = Usuario(
            user=user,
            nome=self.cleaned_data['nome'],
            datanasc=self.cleaned_data['datanasc'],
            cpf=self.cleaned_data['cpf']
        )
        if commit:
            usuario.save()
        return user
    
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome', 'datanasc', 'cpf']
        
class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nome', 'datanasc', 'cpf'] 

class RespostaUsuarioForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        self.questao = kwargs.pop('questao')
        super(RespostaUsuarioForm, self).__init__(*args, **kwargs)
        self.fields['resposta'].queryset = Resposta.objects.filter(questao=self.questao)

    class Meta:
        model = Resposta_Usuario
        fields = ['resposta']

class QuestionarioForm(forms.ModelForm):
    class Meta:
        model = Questionario
        fields = ['titulo', 'descricao', 'topico']

class QuestaoForm(forms.ModelForm):
    class Meta:
        model = Questao
        fields = ['pergunta']

class RespostaForm(forms.ModelForm):
    class Meta:
        model = Resposta
        fields = ['texto', 'certa_errada']

class TopicoForm(forms.ModelForm):
    class Meta:
        model = Topico
        fields = ['nome', 'disciplina']  

class FileUploadForm(forms.ModelForm):
    class Meta:
        model = FileUpload
        fields = ['arquivo', 'legenda']