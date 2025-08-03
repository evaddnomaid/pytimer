#!/home/burchell/sw/python/Python-3.13.5/python
import time
import signal
import os
import keyboard

refresh_time = 2

class Timer:
	"""
	   Heya look at this it is a timer
	   what about comments like this?
	"""

	def __init__(self, name):
		self.running = False
		self.accumulated_time = 0
		self.name = name
		self.start_time = 0

	def start(self, start_time):
		self.running = True
		self.start_time = start_time

	def stop(self, stop_time):
		self.running = False
		self.accumulated_time = self.accumulated_time + stop_time - self.start_time

def signal_handler_sigalrm(sig, frame):
	timer_report(timer_list)
	signal.alarm(refresh_time)

def signal_handler_sigint(sig, frame):
	exit("""
===========
===== We conclude the timer program with panache and aplomb
===========
"""
	)

def timer_report(list_of_timers):
	os.system('clear')
	print("-=-=-= TIMER REPORT =-=-=-")
	print("-=-=-=  " + str(int(time.time())) + "  =-=-=-")
	for x in list_of_timers:
		print(" - " + x.name + ": " + str(x.start_time))

timer_list = []
for x in range(1,7):
	timer_list.append(Timer('Timer ' + str(x)))

timer_report(timer_list)

signal.signal(signal.SIGALRM, signal_handler_sigalrm)
signal.signal(signal.SIGINT, signal_handler_sigint)

signal.alarm(refresh_time)
while True:
	command = input()
	signal.alarm(0)
	command = input("What is your command?")
	signal.alarm(refresh_time)
