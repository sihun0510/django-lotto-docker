from django import forms
from .models import Ticket

class ManualTicketForm(forms.Form):
    n1 = forms.IntegerField(min_value=1, max_value=45)
    n2 = forms.IntegerField(min_value=1, max_value=45)
    n3 = forms.IntegerField(min_value=1, max_value=45)
    n4 = forms.IntegerField(min_value=1, max_value=45)
    n5 = forms.IntegerField(min_value=1, max_value=45)
    n6 = forms.IntegerField(min_value=1, max_value=45)

    def clean(self):
        cleaned_data = super().clean()
        nums = [
            cleaned_data.get('n1'),
            cleaned_data.get('n2'),
            cleaned_data.get('n3'),
            cleaned_data.get('n4'),
            cleaned_data.get('n5'),
            cleaned_data.get('n6'),
        ]
        # 중복 방지
        if len(set(nums)) != 6:
            raise forms.ValidationError("번호는 중복 없이 6개를 선택해야 합니다.")
        return cleaned_data
