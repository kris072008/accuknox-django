# Question 1: By default, are Django signals executed synchronously or asynchronously?
#
# My answer: Synchronously. send() runs every receiver and only returns when they finish.
# How the output proves it: the receiver sleeps for 3 seconds, and "caller: after signal"
# prints only after "receiver: done". If signals were asynchronous, the caller would
# carry on during the sleep and "caller: after signal" would print before "receiver: done".

import time

from django.core.management.base import BaseCommand
from django.dispatch import Signal, receiver

my_signal = Signal()


@receiver(my_signal)
def my_receiver(sender, **kwargs):
    print("receiver: start")
    time.sleep(3)
    print("receiver: done")


class Command(BaseCommand):
    def handle(self, *args, **options):
        print("caller: before signal")

        my_signal.send(sender=None)

        print("caller: after signal")
