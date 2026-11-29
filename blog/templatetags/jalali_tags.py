import jdatetime
from django import template
from django.utils import timezone

register = template.Library()


@register.filter
def to_jalali(value):
    if not value:
        return ""
    local = timezone.localtime(value)
    return jdatetime.datetime.fromgregorian(datetime=local).strftime("%Y/%m/%d %H:%M")
