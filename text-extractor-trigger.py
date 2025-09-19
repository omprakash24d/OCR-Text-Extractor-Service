#!/usr/bin/env python3
import socket
sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
sock.connect("/tmp/text-extractor.sock")
sock.sendall(b"capture")
sock.close()
