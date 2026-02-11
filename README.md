# You Are An Idiot – Modern Python Prank

A Python-based Windows prank inspired by the legendary 2002–2004 **YouAreAnIdiot.org** / **Trojan.JS.YouAreAnIdiot** (aka "Offiz").

This version spams your screen with unstoppable bouncing video windows playing the infamous "You are an idiot!" animation + looping manic laughter audio — getting faster and faster until your victim begs for mercy (or opens Task Manager).

**DISCLAIMER**  
This is a **prank / annoyance tool** — **not real malware**.  
It does **not** damage files, steal data, or spread.  
Use **only** on your own machine or **with explicit consent**.  
Never send it disguised or use it to harass/bully people. That can be illegal in many places.

## What it does

- Plays the classic "You are an idiot!" audio in endless loop
- Spawns small (300×200) windows showing a looping video (the famous dancing smileys + voice)
- Windows bounce around the screen at high speed
- **Clicking** a window **doubles its speed**
- New windows appear every ~0.4 seconds → exponential chaos
- Global speed increases every 2 seconds
- Windows stay **always on top**, can't be closed normally
- Tries to block Alt+F4 (works partially)
- Sets process to **high priority** so it fights back against closing

Classic early-2000s internet trauma, now in Python + video form.

## Requirements

- Windows (best experience — priority & window behavior tuned for Win)
- Python 3.8+
- Libraries:
  ```bash
  pip install pillow opencv-python pygame psutil