# Question 3: By default, do Django signals run in the same database transaction as the caller?
#
# My answer: Yes. If the caller is inside a transaction, the receiver's queries are part of it.
# How the output proves it: the receiver creates a group and can see it (True). The caller
# then raises an error, which rolls back the caller's transaction. Afterwards the group is
# gone (False). If the receiver had its own transaction, the group would still exist.

from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand
from django.db import transaction
from django.dispatch import Signal, receiver

my_signal = Signal()


@receiver(my_signal)
def my_receiver(sender, **kwargs):
    Group.objects.create(name="signal-test")
    print("inside receiver, group exists:", Group.objects.filter(name="signal-test").exists())


class Command(BaseCommand):
    def handle(self, *args, **options):
        try:
            with transaction.atomic():
                my_signal.send(sender=None)
                raise ValueError("force a rollback")
        except ValueError:
            print("caller: error raised, transaction rolled back")

        print("after rollback, group exists:", Group.objects.filter(name="signal-test").exists())
