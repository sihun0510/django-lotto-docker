from django.contrib import admin
from .models import Draw, Ticket

@admin.register(Draw)
class DrawAdmin(admin.ModelAdmin):
    list_display = ('round', 'n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'draw_date')
    ordering = ('-round',)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'draw', 'is_auto', 'buy_time', 'match_count')
    list_filter = ('draw', 'is_auto')
