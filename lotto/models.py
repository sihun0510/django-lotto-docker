from django.db import models
from django.contrib.auth.models import User

class Draw(models.Model):
    # 회차
    round = models.AutoField(primary_key=True)
    # 당첨 번호 6개
    n1 = models.IntegerField()
    n2 = models.IntegerField()
    n3 = models.IntegerField()
    n4 = models.IntegerField()
    n5 = models.IntegerField()
    n6 = models.IntegerField()
    draw_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.round}회차"

    def winning_numbers(self):
        return [self.n1, self.n2, self.n3, self.n4, self.n5, self.n6]


class Ticket(models.Model):
    # 누가 샀는지: User와 연결 (익명 사용자 허용할거면 null=True, blank=True)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    # 회차 (당첨 전이면 null)
    draw = models.ForeignKey(Draw, null=True, blank=True, on_delete=models.SET_NULL)

    # 선택 번호 6개
    n1 = models.IntegerField()
    n2 = models.IntegerField()
    n3 = models.IntegerField()
    n4 = models.IntegerField()
    n5 = models.IntegerField()
    n6 = models.IntegerField()

    # 자동/수동
    is_auto = models.BooleanField(default=True)
    buy_time = models.DateTimeField(auto_now_add=True)

    # 당첨 결과 (일치 개수)
    match_count = models.IntegerField(default=0)

    def __str__(self):
        return f"Ticket #{self.id}"

    def numbers(self):
        return [self.n1, self.n2, self.n3, self.n4, self.n5, self.n6]
