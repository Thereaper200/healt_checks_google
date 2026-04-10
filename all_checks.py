#!/usr/bin/env python3

import os

def check_reboot():
	# Return True if the computer has a pendig reboot.
	return os.path.exist("/run/reboot-required")

def main():
	pass

main()
