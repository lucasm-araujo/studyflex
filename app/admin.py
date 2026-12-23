from django.contrib import admin

from django.contrib import admin
from .models import Usuario, Area, Disciplina, Topico, Flashcard, Questionario, Questao, Resposta, Resposta_Usuario, FileUpload

class TopicoInline(admin.TabularInline):
    model = Topico
    extra = 1

class DisciplinaAdmin(admin.ModelAdmin):
    list_display = ["id_disciplina", "nome", "area"]
    search_fields = ["nome"]
    inlines = [TopicoInline]

class FlashcardInline(admin.TabularInline):
    model = Flashcard
    extra = 1

class TopicoAdmin(admin.ModelAdmin):
    list_display = ["id_topico", "nome", "disciplina"]
    search_fields = ["nome"]
    inlines = [FlashcardInline]

class QuestaoInline(admin.TabularInline):
    model = Questao
    extra = 1

class QuestionarioAdmin(admin.ModelAdmin):
    list_display = ["id_questionario", "titulo", "data", "topico"]
    search_fields = ["titulo"]
    inlines = [QuestaoInline]

class RespostaInline(admin.TabularInline):
    model = Resposta
    extra = 1

class QuestaoAdmin(admin.ModelAdmin):
    list_display = ["id_questao", "pergunta", "questionario"]
    search_fields = ["pergunta"]
    inlines = [RespostaInline]

class UsuarioAdmin(admin.ModelAdmin):
    list_display = ["id_usuario", "nome", "cpf"]
    search_fields = ["nome", "cpf"]

class FileUploadAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'legenda', 'data_upload']
    search_fields = ['legenda', 'usuario__username']


admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Area)
admin.site.register(Disciplina, DisciplinaAdmin)
admin.site.register(Topico, TopicoAdmin)
admin.site.register(Flashcard)
admin.site.register(Questionario, QuestionarioAdmin)
admin.site.register(Questao, QuestaoAdmin)
admin.site.register(Resposta)
admin.site.register(Resposta_Usuario)
admin.site.register(FileUpload, FileUploadAdmin)
