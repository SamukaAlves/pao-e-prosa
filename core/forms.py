from django import forms

from .models import MensagemContato


class ContatoForm(forms.ModelForm):
    class Meta:
        model = MensagemContato
        fields = ['nome', 'email', 'telefone', 'assunto', 'mensagem']
        widgets = {
            'nome': forms.TextInput(attrs={'placeholder': 'Seu nome completo'}),
            'email': forms.EmailInput(attrs={'placeholder': 'voce@email.com'}),
            'telefone': forms.TextInput(attrs={'placeholder': '(61) 99999-9999'}),
            'assunto': forms.TextInput(attrs={'placeholder': 'Sobre o que deseja falar?'}),
            'mensagem': forms.Textarea(attrs={'placeholder': 'Escreva sua mensagem', 'rows': 5}),
        }

    def clean_mensagem(self):
        mensagem = self.cleaned_data['mensagem'].strip()
        if len(mensagem) < 10:
            raise forms.ValidationError('A mensagem deve ter pelo menos 10 caracteres.')
        return mensagem
