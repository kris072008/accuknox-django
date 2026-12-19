# Question 2: Do Django signals run in the same thread as the caller?
#
# My answer: Yes, by default the receiver runs in the caller's thread.
# How the output proves it: threading.get_ident() returns the ID of the current thread.
# The caller and the receiver print the same ID, and both are alive at the same time,
# so they must be the same thread.

import threading

from django.core.management.base import BaseCommand
from django.dispatch import Signal, receiver

my_signal = Signal()


@receiver(my_signal)
def my_receiver(sender, **kwargs):
    print("receiver thread:", threading.get_ident())


class Command(BaseCommand):
    def handle(self, *args, **options):
        print("caller thread:", threading.get_ident())

        my_signal.send(sender=None)
