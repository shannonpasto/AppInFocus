# AppInFocus

Lately my Mac (Macbook Pro M4/Tahoe) has been experiencing an issue where the front most app has lost focus. Very frustrating espcially if you're typing, look up only to find out the last 20 words aren't on the screen. It's pretty hard to find out what the app is so a bit of digging and I found [Mac Window Focus Bug](https://medium.com/macoclock/mac-window-focus-bug-dc5211ce570c). Out of the box it didn't work so with some tweaks I have it working.

## Setup
The best way is to use a python virtual environment...
1. clone/download the repo
2. change to the repo directory `cd <repo dir>`
3. setup the virtual environment `python3 -m venv .venv`
4. start the virtual environment `source .venv/bin/activate`
5. install the requirements `pip3 install -r requirements.txt`
6. start the script `python3 ./appinfocus.py`

Every 3 seconds the front most active app with be recorded. To stop, press CTRL + C on your keyboard

## Sample output
```App In Focus: Safari
App In Focus: Terminal
App In Focus: Terminal
App In Focus: Google Chrome
App In Focus: Terminal
App In Focus: Terminal
```
